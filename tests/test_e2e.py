"""Il percorso completo di BeeWatch AI su un MySQL vero, dall'inizio alla fine (M7-T3).

Un solo test, nell'ordine in cui il progetto si usa davvero:

1. **ETL**: il CSV USDA entra nel database (`run_pipeline`, come `scripts/run_etl.py`);
2. **training**: il modello si addestra leggendo dal database e si salva (`addestra_e_salva`,
   come `scripts/train_model.py`);
3. **previsione**: un utente nuovo, col suo apiario e il suo alveare, chiede una stima al
   servizio, che usa il modello appena salvato e la registra;
4. **AI**: un'ispezione con note riceve il riepilogo dell'assistente (un client finto al posto
   del provider: la CI non ha rete né chiavi) e il riepilogo viene salvato;
5. **report**: il report di produzione si genera, si archivia e si esporta in CSV, XLSX e PDF.

Le prove dei singoli pezzi stanno nei rispettivi file; qui si controlla che i pezzi si
passino i dati l'uno con l'altro senza scorciatoie. Alla fine il database torna com'era.
"""

from __future__ import annotations

import uuid
from datetime import date, timedelta
from pathlib import Path

import pytest
from dati_finti import RISPOSTA
from llm_fake import LLMFinto

from beewatch.database import Database
from beewatch.etl import STATI_AMMESSI, run_pipeline
from beewatch.ml.addestramento import addestra_e_salva
from beewatch.ml.predictor import Predittore
from beewatch.repositories_riferimento import ModelliRepository, UtentiRepository
from beewatch.services import Servizi

pytestmark = pytest.mark.integration

DATASET = Path(__file__).resolve().parents[1] / "data" / "honeyproduction.csv"
VERSIONE = "v-e2e"


def _conta(database: Database, sql: str, parametri: tuple) -> int:
    with database.transazione() as cursore:
        cursore.execute(sql, parametri)
        return cursore.fetchone()["n"]


def _pulisci(database: Database, utente_id: int | None) -> None:
    """Toglie quello che il test ha scritto: utente (a cascata), modello, dati USDA."""
    if utente_id is not None:
        UtentiRepository(database).elimina(utente_id)
    segnaposto = ", ".join(["%s"] * len(STATI_AMMESSI))
    with database.transazione() as cursore:
        cursore.execute("DELETE FROM modelli WHERE versione = %s", (VERSIONE,))
        cursore.execute(
            f"DELETE FROM produzione_usda WHERE codice_stato IN ({segnaposto})",
            tuple(sorted(STATI_AMMESSI)),
        )


def test_dal_csv_al_report_passando_per_modello_previsione_e_assistente(
    database_test: Database, tmp_path: Path
) -> None:
    utente_id = None
    try:
        # 1. ETL: il CSV vero entra nel database, con il suo report.
        report_etl = run_pipeline(DATASET, database_test, tmp_path / "report_etl")
        caricate = report_etl.caricamento
        assert report_etl.versione_ufficiale
        assert caricate.inserite + caricate.aggiornate + caricate.invariate >= 600
        assert "ETL produzione USDA" in report_etl.testo()
        assert list((tmp_path / "report_etl").iterdir())  # il report è anche su file
        righe_usda = _conta(database_test, "SELECT COUNT(*) AS n FROM produzione_usda", ())
        assert righe_usda >= 600  # il pannello di addestramento: 40 stati × 15 anni

        # 2. Training: legge dal database, scrive .joblib + .json e la riga di `modelli`.
        percorso = tmp_path / "modello" / "e2e.joblib"
        metadati = addestra_e_salva(database_test, percorso, versione=VERSIONE)
        assert percorso.exists() and percorso.with_suffix(".json").exists()
        assert metadati["addestramento"]["righe"] == 600
        assert metadati["metriche"]["criterio_da05"]["soddisfatto"] is True
        assert ModelliRepository(database_test).attivo()["versione"] == VERSIONE

        # 3. Previsione: un utente nuovo con apiario e alveare, il modello appena salvato.
        llm = LLMFinto([RISPOSTA], modello="m-e2e")
        s = Servizi(database_test, lambda: Predittore(percorso), crea_llm=lambda: llm)
        password = "Prova-e2e-" + uuid.uuid4().hex[:8]
        utente = s.registra_utente(
            nome="Utente e2e",
            email=f"e2e-{uuid.uuid4().hex}@beewatch.test",
            password=password,
            conferma=password,
        )
        utente_id = utente.id
        apiario = s.crea_apiario(utente_id, nome="Apiario e2e")
        alveare = s.crea_alveare(
            utente_id, apiario_id=apiario.id, codice="E2E-01", stato="in_salute"
        )
        stato = s.stati_prevedibili()[0]
        previsione = s.prevedi_produzione(utente_id, alveare.id, stato.codice, stato.ultimo_anno)
        assert previsione.versione_modello == VERSIONE
        assert previsione.limite_inferiore_kg <= previsione.stima_kg
        assert previsione.stima_kg <= previsione.limite_superiore_kg
        if previsione.mostra_stima:  # salvata solo se l'intervallo non è più largo della stima
            [salvata] = s.storico_previsioni(utente_id, alveare_id=alveare.id)
            assert salvata["id"] == previsione.id

        # 4. AI: un'ispezione con note, il riepilogo dell'assistente, salvato.
        ispezione = s.registra_ispezione(
            utente_id,
            alveare_id=alveare.id,
            data_ispezione=date.today() - timedelta(days=1),
            livello_rischio="medio",
            telaini_covata=5,
            telaini_scorte=3,
            note="Covata a macchie su due telaini, regina non vista, scorte discrete.",
        )
        riepilogo = s.genera_riepilogo_ispezione(utente_id, ispezione.id)
        assert riepilogo.valido and riepilogo.salvato
        assert riepilogo.riepilogo.stato_salute == "attenzione"
        assert len(llm.chiamate) == 1 and "Covata a macchie" in llm.chiamate[0].utente
        [archiviato] = s.riepiloghi_ispezione(utente_id, ispezione.id)
        assert archiviato.id == riepilogo.id and archiviato.modello == "m-e2e"

        # 5. Report: generato, nell'archivio, esportato nei tre formati.
        report = s.crea_report(utente_id, apiario.id, "produzione")
        assert [voce.id for voce in s.archivio_report(utente_id)] == [report.id]
        assert s.report_salvato(utente_id, report.id).a_dict() == report.a_dict()
        assert s.esporta_report(report, "csv")
        assert s.esporta_report(report, "xlsx")[:2] == b"PK"  # un file Office è uno zip
        assert s.esporta_report(report, "pdf")[:5] == b"%PDF-"
    finally:
        _pulisci(database_test, utente_id)

    # Il database torna com'era: niente utente, niente modello di prova.
    assert _conta(database_test, "SELECT COUNT(*) AS n FROM modelli WHERE versione = %s",
                  (VERSIONE,)) == 0  # fmt: skip
