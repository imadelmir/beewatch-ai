# M7 · Qualità, Docker, etica: verifica

> **Data** 2026-12-02, su `main` dopo il rifacimento sul mockup (PR #115–#124)
> **Issue** #41 (T1), #42 (T2), #43 (T3), #44 (T4), #45 (T5)
> **Collegati** → `Dockerfile` · `docker-compose.yml` · `tests/test_docker_stack.py` · `tests/test_e2e.py` · `docs/etica.md`

Il lavoro di M7 era in gran parte già nel progetto: l'immagine e il compose dal Blocco 2
(ottobre), la copertura dai test scritti insieme al codice, il documento etico da M6-T8. Questa
verifica lo rifà **sull'applicazione di oggi**, dopo il rifacimento grafico, e aggiunge quello
che mancava: il test del percorso completo, le misure dei tempi e i punti nuovi dell'etica.

## T1 · L'immagine dell'applicazione (#41)

| Definition of Done | Esito | Prova |
|---|---|---|
| l'immagine si costruisce senza errori | ✅ | `docker compose build` dentro `tests/test_docker_stack.py`: 29 test verdi il 2026-12-02 |
| l'app risponde su localhost:8501 | ✅ | `test_lapp_e_raggiungibile_sulla_porta_pubblicata`, più la prova a mano qui sotto |
| base python:3.11 o superiore | ✅ | `FROM python:3.11-slim` nel `Dockerfile` |

L'immagine gira come utente non root (`id -u` = 1000, `test_lapp_non_gira_come_root`), ha il
controllo di salute `python -m beewatch.healthcheck` (configurazione, Streamlit e `SELECT 1` con
le credenziali dell'app) e un `.dockerignore` che lascia fuori `.env`, test, documenti e notebook.

**Prova a mano, nel browser, sull'app nel contenitore** (stack isolato: immagine costruita da
zero, MySQL nuovo, ETL lanciato dentro il contenitore dell'app): accesso con l'utente
dimostrativo, tutte le otto pagine aperte, font Poppins e tema scuro caricati, la pagina
Previsioni piena (stima, banda di incertezza, confronto previsto/reale, affidabilità del
modello, storico), un report generato e salvato nell'archivio.

## T2 · docker compose con app e MySQL (#42)

| Definition of Done | Esito | Prova |
|---|---|---|
| `docker compose up` avvia tutto e l'app è raggiungibile | ✅ | `test_up_senza_profili_ha_avviato_mysql_e_app`; stack avviato in 65 s con la build |
| verificato su una macchina diversa da quella di sviluppo | ⬜ | **da fare**: serve un altro computer (vedi sotto) |
| funziona senza `-f` | ✅ | un solo `docker-compose.yml`, nessun file da indicare |

Al primo avvio MySQL applica da solo, in ordine alfabetico, `privilegi.sql`, `schema.sql`, i
cinque `schema_0*.sql` e `seed.sql`; l'app parte solo quando il database è `healthy`
(`depends_on: condition: service_healthy`). L'app riceve solo le variabili che le servono: la
password di root resta nel contenitore di MySQL (`test_caso4_*`).

**Cosa manca per chiudere #42.** La CI di GitHub è già una macchina diversa (il job «Test di
integrazione» costruisce l'immagine su Ubuntu), ma la DoD chiede una prova fatta da una persona
su un altro computer. La procedura è nel README, «Tutto in Docker»: clonare, copiare `.env`,
`docker compose up -d --build`, ETL, aprire <http://localhost:8501>.

## T3 · Copertura e test end-to-end (#43)

| Definition of Done | Esito | Prova |
|---|---|---|
| copertura ≥ 70% riportata nel README | ✅ | 94% delle righe di `beewatch/` con la suite rapida (CI); README, «Sviluppo» |
| test e2e verde in CI | ✅ | `tests/test_e2e.py`, nel job «Test di integrazione (MySQL in Docker)» |
| moduli etl, ml e ai sopra l'80% | ✅ | `ai/*` 100%, `ml/*` 100%, `etl.py` 88% (suite rapida; il resto lo coprono i test su MySQL) |

`tests/test_e2e.py` percorre il flusso vero in un solo test, su MySQL: ETL del CSV ufficiale →
addestramento dal database con salvataggio di `.joblib`, `.json` e riga di `modelli` → un utente
nuovo con apiario e alveare chiede una previsione al modello appena salvato → un'ispezione con
note riceve il riepilogo dell'assistente (client finto: la CI non ha rete né chiavi) e lo salva →
report di produzione generato, archiviato ed esportato in CSV, XLSX e PDF. Alla fine toglie
quello che ha scritto. Ogni passo usa l'uscita del precedente: nessuna scorciatoia fra i pezzi.

## T4 · Documento etico (#44)

| Definition of Done | Esito | Prova |
|---|---|---|
| i cinque punti con riferimenti concreti al progetto | ✅ | `docs/etica.md` §1–§5, ognuno con «Nel progetto» (file, tabelle, test) |
| nessuna affermazione generica copiata | ✅ | ogni affermazione rimanda a codice, schema o test del progetto |
| coerente con la pagina Trasparenza | ✅ | `tests/test_pagina_trasparenza.py`: ogni paragrafo della pagina è in `etica.md` parola per parola |

Aggiunto il 2026-12-02, per le funzioni arrivate dopo la prima stesura: l'interruttore
dell'assistente esterno, il cookie di «Ricordami» (solo l'impronta del token nel database), i
report salvati, la cancellazione dell'account fatta dall'utente, e due limiti dichiarati (la
password dell'utente dimostrativo, le prove del prompt fatte su note scritte da noi).

**Dopo la verifica (PR successiva, stesso giorno): l'interruttore parte spento.** Era acceso in
partenza: con un provider esterno nel `.env`, il primo riepilogo inviava le note dopo il solo
avviso della pagina. Ora `Preferenze.assistente_esterno` vale `False` finché l'utente non lo
accende (primi passi o Impostazioni), e lo schema ha `DEFAULT FALSE`. Un volume creato prima non
va aggiornato: il repository scrive sempre tutte le colonne, quindi conta il valore del codice.
Prove: `test_senza_una_scelta_salvata_le_note_non_vanno_a_un_assistente_esterno` e i test della
pagina Impostazioni.

## T5 · Tempi e bug (#45)

Misurati nel browser sull'app **nel contenitore**, con i dati demo del seed più il dataset USDA,
dal clic sul menu a pagina ferma (fine dell'esecuzione di Streamlit e nessun cambiamento della
pagina per 300 ms):

| Pagina | Prima apertura | Seconda apertura |
|---|---|---|
| Dashboard | 0,15 s | 0,18 s |
| Alveari | 0,40 s | 0,12 s |
| Ispezioni | 0,22 s | 0,16 s |
| Previsioni | 0,57 s | 0,19 s |
| AI Assistant | 0,23 s | 0,12 s |
| Trasparenza | 0,13 s | 0,11 s |
| Report | 0,11 s | 0,10 s |
| Impostazioni | 0,48 s | 0,14 s |

E le operazioni: accesso con l'utente dimostrativo 0,9 s, «Aggiorna previsione» 0,78 s,
generazione di un report 0,29 s. **Nessuna pagina supera i 3 secondi**; le query non hanno
bisogno di indici nuovi con questi volumi (626 righe USDA e i dati dimostrativi del seed).

Il riepilogo dell'assistente non è nella tabella: dipende dal modello di linguaggio (con
`llama3.1:8b` in locale, alcuni secondi), non dall'applicazione, e la pagina lo dice con lo
spinner.

**Rinviati, con motivazione** (la DoD chiede di chiudere le issue o di rinviarle dicendo perché):

| Issue | Decisione |
|---|---|
| #26 M5-T1, prova con OpenRouter | resta aperta: manca solo una chiamata vera, che richiede la chiave API dell'utente nel `.env` |
| #42 M7-T2, prova su un'altra macchina | resta aperta: serve un altro computer |
| #46, #47, #48 (MX, facoltative) | rinviate: il piano compresso dell'handoff elimina MX per dare il tempo a documentazione, demo e consegna |
| database spento | limite noto, non un bug: ogni pagina ritenta la connessione e mostra l'errore dopo circa 30 s; la demo si fa col database acceso |
