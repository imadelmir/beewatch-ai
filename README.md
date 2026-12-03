<div align="center">

# 🐝 BeeWatch AI

**Monitoraggio intelligente dell'apiario per apicoltori amatoriali**

Registra apiari, alveari, ispezioni e raccolti. Stima la resa attesa con un
modello di regressione. Riassume le note di campo con un assistente
conversazionale che può girare interamente sul tuo computer.

[![CI](https://github.com/imadelmir/beewatch-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/imadelmir/beewatch-ai/actions/workflows/ci.yml)
[![Copertura 94%](https://img.shields.io/badge/copertura-94%25-brightgreen.svg)](#sviluppo)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![Code style: Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

[Manuale utente](docs/manuale_utente.md) ·
[Architettura](docs/architettura.md) ·
[Slide](docs/slide.pdf) ·
[Documentazione](docs/README.md) ·
[Backlog](../../issues)

</div>

---

## In breve

> **L'applicazione è completa** e si avvia con un solo comando Docker: dati ed ETL, modello di
> previsione, assistente AI, interfaccia Streamlit, documento etico. Resta la preparazione della
> consegna (M8): la [tabella di marcia](#stato-e-roadmap) dice a che punto è.

| | |
|---|---|
| **Problema** | Un apicoltore amatoriale annota apiari, ispezioni e raccolti su carta o su un foglio: i dati esistono, ma non dicono niente sulla resa attesa |
| **Autore** | Imad El Mir, progetto individuale: configurazione e segreti, logging, CI, schema del database ed ETL del dataset USDA, modello di regressione, assistente AI con Ollama/OpenRouter, interfaccia Streamlit, Docker |
| **Risultato** | 8 pagine Streamlit, un modello che batte la baseline più forte, un assistente AI verificato su dieci note di prova; 1866 test automatici (1705 rapidi + 161 con MySQL in Docker), copertura del 94%, CI verde |
| **Stack** | Python · MySQL · Docker · scikit-learn · Streamlit · pandas |
| **Demo** | `docker compose up -d --build`, poi <http://localhost:8501> e «Entra con l'utente dimostrativo». [Case study](https://portfolio-imad-el-mir.vercel.app/it/projects/beewatch-ai) |
| **Avvio** | solo Docker, oppure Python 3.11 con MySQL in Docker — [istruzioni](#avvio-rapido) |
| **Stato** | applicazione completa; in preparazione la consegna — [roadmap](#stato-e-roadmap) · [backlog](../../issues) |

---

## Indice

- [Cosa fa](#cosa-fa)
- [Screenshot](#screenshot)
- [Tecnologie](#tecnologie)
- [Avvio rapido](#avvio-rapido)
- [Struttura del progetto](#struttura-del-progetto)
- [Sviluppo](#sviluppo)
- [Documentazione](#documentazione)
- [Stato e roadmap](#stato-e-roadmap)
- [Limiti dichiarati](#limiti-dichiarati)
- [Licenza](#licenza)

## Cosa fa

| | Funzionalità | Consegnata in |
|---|---|---|
| 📋 | **Gestione dell'apiario** — apiari, alveari e ispezioni, con storico, ricerca, filtri ed esportazione; i raccolti registrati alimentano Dashboard e report | M6 |
| 📊 | **Dashboard** — alveari attivi, ispezioni recenti, produzione della stagione, avvisi sugli alveari trascurati | M6 |
| 📈 | **Stima della resa** — previsione con banda di incertezza, basata su quindici anni di rilevazioni USDA | M4 · M6 |
| 🤖 | **Assistente AI** — riassume le note di un'ispezione in un riepilogo strutturato con suggerimenti, in locale con Ollama o via OpenRouter | M5 · M6 |
| 📄 | **Report** — mensile, produzione e stato sanitario, salvati in un archivio e scaricabili in CSV, Excel o PDF | M6 |
| ⚙️ | **Impostazioni** — profilo, password, promemoria nella Home, consenso all'assistente esterno, cancellazione dell'account | M6 |
| 🔍 | **Trasparenza** — una pagina che dichiara da dove vengono i dati, cosa il modello non può sapere, e come vengono trattati i dati personali | M6 · M7 |

Come si usa, pagina per pagina e senza termini tecnici: il [manuale utente](docs/manuale_utente.md).

## Screenshot

| | |
|---|---|
| ![Dashboard: alveari attivi, ispezioni recenti, produzione della stagione, stato generale, grafico per anno e stato degli alveari](docs/images/app/dashboard.png) | ![Alveari: tabella con stato, forza, scorte e ultima ispezione di ogni alveare](docs/images/app/alveari.png) |
| **Dashboard** | **Alveari** |
| ![Nuova ispezione: alveare, data, rischio rilevato, telaini, regina, sciamatura, peso e note](docs/images/app/nuova-ispezione.png) | ![Previsioni: avviso sui limiti, stima di 25 kg per colonia con banda da 18 a 32 kg e fattori usati dal modello](docs/images/app/previsioni.png) |
| **Nuova ispezione** | **Previsioni** |
| ![AI Assistant: riepilogo di un'ispezione con stato, confidenza, elementi rilevati, criticità, azioni e ciò che non si può dedurre](docs/images/app/assistente.png) | ![Trasparenza: sei card con cosa fa il sistema, dati trattati, AI generativa, limiti del modello, veterinario e regole](docs/images/app/trasparenza.png) |
| **AI Assistant** | **Trasparenza** |

Tema chiaro; c'è anche quello scuro, con l'interruttore in Accedi e nelle Impostazioni.

## Tecnologie

| Ambito | Scelta | Perché |
|---|---|---|
| Linguaggio | **Python 3.11+** | requisito di progetto |
| Interfaccia | **Streamlit** | interfaccia dati in Python puro, senza frontend separato |
| Database | **MySQL 8** in Docker | nessuna installazione locale, stesso ambiente per tutto il gruppo |
| Machine Learning | **scikit-learn** + joblib | pipeline, metriche e serializzazione del modello |
| Assistente | **Ollama** (locale) o **OpenRouter** (remoto) | in locale le note non lasciano il computer |
| Qualità | **pytest** · **ruff** · **GitHub Actions** | test e lint automatici a ogni pull request |

## Avvio rapido

### Requisiti

| | |
|---|---|
| **Docker Desktop** | basta questo per l'opzione A; MySQL gira sempre in un contenitore |
| **Python 3.11+** | solo per l'opzione B (sviluppo, test) — [python.org](https://www.python.org/downloads/) |
| **Ollama** *(facoltativo)* | per l'assistente in locale: [ollama.com](https://ollama.com), poi `ollama pull llama3.1:8b` |

### 1. Scaricare e configurare

```bash
git clone https://github.com/imadelmir/beewatch-ai.git
cd beewatch-ai

copy .env.example .env          # Windows
cp .env.example .env            # macOS e Linux
```

Apri `.env` e scegli **due password vere**, `DB_PASSWORD` e `DB_ROOT_PASSWORD`: il resto può
restare com'è. Tutte le variabili sono spiegate in [Configurazione](#configurazione-env).

### 2a. Opzione A — tutto in Docker (consigliata)

```bash
docker compose up -d --build
docker compose run --rm app python scripts/run_etl.py
```

Il primo comando costruisce l'immagine dell'app (`python:3.11-slim`, utente non root) e avvia
MySQL e l'interfaccia; al primo avvio MySQL crea da solo schema, privilegi e dati dimostrativi
(gli script di `sql/`). L'app aspetta che il database sia pronto ed è su
<http://localhost:8501>. Il secondo comando carica il dataset USDA, che serve alla pagina
Previsioni. `docker compose ps` mostra lo stato (`healthy` quando l'app risponde e raggiunge il
database); `docker compose down` spegne tutto e conserva i dati, `down -v` cancella anche quelli.

Con l'assistente in locale e l'app nel contenitore, in `.env` metti
`OLLAMA_BASE_URL=http://host.docker.internal:11434`: dentro il contenitore `localhost` è il
contenitore stesso.

### 2b. Opzione B — Python sul computer, MySQL in Docker

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS e Linux
pip install -e ".[dev]"

docker compose up -d mysql      # solo il database
python scripts/run_etl.py       # carica il dataset USDA
streamlit run app/Home.py       # dalla radice del progetto
```

`streamlit run` va lanciato **dalla radice del progetto**: Streamlit legge da lì il tema di
`.streamlit/config.toml`.

### 3. Entrare

Si apre su <http://localhost:8501>, sulla pagina **Accedi**. Per provare subito c'è il bottone
**Entra con l'utente dimostrativo** (o le sue credenziali del seed: `demo@beewatch.local`,
password `beewatch-demo`; in un'installazione vera vanno cambiate). Con **Registrati** si crea un
account e si parte dai primi passi guidati. Le password si salvano solo come hash bcrypt. Senza
database, o senza `.env`, l'app parte e lo dice in chiaro invece di rompersi. Cosa fare in ogni
pagina: il [manuale utente](docs/manuale_utente.md).

### Configurazione (`.env`)

L'applicazione **valida la configurazione all'avvio** e, se qualcosa non va, elenca tutti i
problemi insieme invece di farteli scoprire uno alla volta. Ogni variabile è spiegata anche dentro
`.env.example`.

| Variabile | Obbligatoria | Cosa fa |
|---|---|---|
| `DB_NAME`, `DB_USER`, `DB_PASSWORD` | sì | database e utente dell'applicazione; MySQL li crea al primo avvio. L'utente può solo leggere e scrivere i dati |
| `DB_ROOT_PASSWORD` | sì, per Docker | la password di root, usata **solo** dal contenitore di MySQL: l'app non la riceve |
| `DB_HOST`, `DB_PORT` | no (`localhost`, `3306`) | dove trovare MySQL per chi sta fuori da Docker (opzione B); l'app nel contenitore usa sempre `mysql:3306` |
| `LLM_PROVIDER` | no (`ollama`) | `ollama` in locale (le note non escono dal computer) oppure `openrouter` nel cloud |
| `LLM_MODEL` | no (`llama3.1:8b`) | il modello di linguaggio; con OpenRouter, il suo nome su OpenRouter |
| `LLM_API_KEY` | solo con OpenRouter | la chiave del servizio; con Ollama resta vuota |
| `LLM_TIMEOUT` | no (`60`) | secondi di attesa massima per una risposta (5–600) |
| `OLLAMA_BASE_URL` | no | dove risponde Ollama; dal contenitore `http://host.docker.internal:11434` |
| `MODEL_PATH` | no | il file del modello di previsione (`models/produzione_v1.joblib`) |
| `LOG_LEVEL` | no (`INFO`) | quanto scrivere nel log `logs/beewatch.log` |

### Il dataset

Il dataset USDA è **già nel repository**, in `data/honeyproduction.csv`: la
licenza (CC0, pubblico dominio) lo permette. Provenienza, versione e checksum
sono in [`data/README.md`](data/README.md).

Si carica nel database con `python scripts/run_etl.py`, oppure dentro il contenitore con
`docker compose run --rm app python scripts/run_etl.py` (passo 2a o 2b). Si può rilanciare: non
duplica nulla, e scrive un report in `reports/`.

Come è fatto, cosa dice e cosa non può dire: [`docs/markdown/M2-dati/dati.md`](docs/markdown/M2-dati/dati.md).

### Il modello

Il modello di previsione è già nel repository, addestrato e documentato:
`models/produzione_v1.joblib` e, accanto, `models/produzione_v1.json` (versione, dati usati,
metriche, intervallo, versioni delle librerie). L'applicazione lo carica, **non lo addestra mai**
da sola. Per rifarlo da zero, dopo aver caricato il dataset (si usa sempre il database, mai il CSV):

```bash
python scripts/train_model.py
```

Stessi dati, stesso seme e stesse librerie danno le stesse previsioni. Cosa sa fare, quanto
sbaglia e quando non usarlo: [`docs/model_card.md`](docs/model_card.md).

### Il modello di linguaggio

L'assistente AI usa Ollama in locale (predefinito: gratis, le note non escono dal computer) oppure
OpenRouter nel cloud. Si sceglie con una variabile in `.env` (`LLM_PROVIDER`, più `LLM_API_KEY` per
OpenRouter e `OLLAMA_BASE_URL` se Ollama non è su `localhost`; dal contenitore usa
`http://host.docker.internal:11434`). Per provare che il provider risponde davvero:

```bash
python scripts/verifica_llm.py
```

### Aggiornare un database che esiste già

Gli script di `sql/` girano da soli solo alla creazione del database (volume vuoto). Chi ha già
un volume e riceve una modifica dello schema la applica a mano, **come root** (l'utente
dell'applicazione non può modificare lo schema, ed è voluto). Ogni file `sql/schema_*.sql` è
ripetibile e non tocca i dati; il comando è scritto in testa a ciascuno. Per esempio, per la
colonna `previsioni.feature_json` (M4-T8):

```bash
docker compose exec -T mysql sh -c \
  'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" --database="$MYSQL_DATABASE"' \
  < sql/schema_02_previsioni_feature_json.sql
```

e lo stesso comando, nell'ordine, con `sql/schema_03_riepiloghi_ispezione.sql` (riepiloghi AI,
M5-T5), `sql/schema_04_report.sql` (archivio dei report, M6-T12), `sql/schema_05_preferenze.sql`
(Impostazioni, M6-T13) e `sql/schema_06_sessioni.sql` («Ricordami»).

Se manca una modifica, l'applicazione lo dice con un messaggio che rimanda a questo comando.

## Struttura del progetto

```
beewatch-ai/
├── app/           interfaccia Streamlit — nessuna logica applicativa
├── beewatch/      il pacchetto: configurazione, database, ML, AI
├── data/          il dataset USDA (CC0); altri file locali sono ignorati da git
├── docs/          documentazione: markdown/, diagrams/, images/
├── models/        modelli addestrati (.joblib)
├── notebooks/     analisi esplorativa (M2) e confronto fra modelli (M4)
├── scripts/       utilità eseguibili
├── sql/           schema e seed del database
└── tests/         test automatici
```

**La separazione fra `app/` e `beewatch/` è deliberata.** L'interfaccia chiama
il pacchetto; il pacchetto non sa che Streamlit esiste. I test girano senza
avviare l'interfaccia, e se un giorno l'interfaccia cambiasse tecnologia la
logica resterebbe intatta.

## Sviluppo

```bash
pytest -m "not integration"   # suite rapida, senza Docker (è quella del controllo obbligatorio)
pytest -m integration         # test con MySQL vero: richiede Docker in esecuzione
ruff check .                  # lint e ordine degli import
ruff check . --fix            # correzione automatica di ciò che è correggibile
```

I test `integration` avviano da soli uno stack Docker temporaneo e lo smontano
alla fine: il database di sviluppo non viene mai toccato. `pytest` senza
opzioni li esegue tutti, quindi senza Docker va in errore. Fra questi,
`tests/test_e2e.py` percorre l'intero flusso su MySQL vero: ETL del CSV, addestramento del
modello, previsione, riepilogo dell'assistente e report esportato in CSV, Excel e PDF.

**Copertura:** 94% delle righe del pacchetto `beewatch/` con la sola suite rapida
(`pytest -m "not integration" --cov=beewatch`, la misura della CI); i moduli `etl`, `ml` e `ai`
sono fra l'88% (`etl.py`: le righe che scrivono su MySQL, coperte dai test `integration`) e il
100%.

Ogni pull request installa il progetto **su una macchina pulita** ed esegue lint
e test rapidi: se il controllo `Lint e test` è rosso, il merge è bloccato. Un
secondo job esegue i test `integration` con MySQL in Docker. È anche la
sola prova che il progetto si installa davvero da zero — sul computer di chi
sviluppa funziona sempre.

Convenzioni di ramo, messaggi di commit e flusso di lavoro:
[`CONTRIBUTING.md`](CONTRIBUTING.md).

## Documentazione

Ogni task completata ha il proprio documento, nella cartella della sua
milestone. L'indice è in [`docs/README.md`](docs/README.md).

| Documento | Perché leggerlo |
|---|---|
| [Manuale utente](docs/manuale_utente.md) | come si usa l'applicazione, pagina per pagina, con le immagini |
| [Architettura](docs/architettura.md) | componenti, flusso dei dati dal CSV alla previsione, schema del database, le scelte e le alternative scartate |
| [I dati](docs/markdown/M2-dati/dati.md) | da dove vengono, cosa dicono, cosa **non** possono dire |
| [Model card](docs/model_card.md) | il modello di previsione: validazione, baseline, risultati, incertezza, limiti |
| [Prompt engineering](docs/prompt_engineering.md) | le tre tecniche, le regole, le prove da `v1` a `v2` |
| [Documento etico](docs/etica.md) | bias, privacy e GDPR, trasparenza, EU AI Act, limiti e usi impropri |
| [Schema del database](docs/markdown/M2-dati/M2-T4_schema.md) | le prime quattordici tabelle, con le undici query che le giustificano |
| [Specifica dell'interfaccia](docs/markdown/M6-interfaccia/ui_spec.md) | palette, layout, comportamento di ogni schermata |
| [Verifica di M7](docs/markdown/M7-qualita-etica/M7_verifica.md) | Docker, test end-to-end, copertura, tempi delle pagine misurati |

## Stato e roadmap

| Milestone | Contenuto | Stato |
|---|---|---|
| **M1** | Fondamenta e setup | ✅ completata |
| **M2** | Dati e database | ✅ completata |
| **M3** | Accesso ai dati ed ETL | ✅ completata |
| **M4** | Machine Learning | ✅ completata |
| **M5** | Componente AI generativa | 🟡 manca la prova con OpenRouter (#26) |
| **M6** | Interfaccia Streamlit | ✅ completata, poi rifatta sul mockup |
| **M7** | Qualità, Docker, etica | 🟡 manca la prova di Docker su un'altra macchina (#42) |
| **M8** | Documentazione, demo e consegna | 🟡 README, architettura e manuale fatti; [slide](docs/slide.pdf) nel repository; restano la prova della demo e la verifica finale |

Il backlog completo — **55 task su 9 milestone**, ciascuna con la propria
Definition of Done — è nelle [issue](../../issues) e nella board *Projects*.

## Limiti dichiarati

Le stime prodotte da questo sistema sono **indicative** e si basano su
rilevazioni di apicoltura **commerciale statunitense** del periodo **1998-2012**,
aggregate per stato.

Non descrivono un apiario amatoriale italiano: vanno lette come ordine di
grandezza, mai come previsione puntuale. Per questo ogni stima è mostrata come
**intervallo** e mai come numero singolo.

> **Questo software non è uno strumento diagnostico.** Non sostituisce un
> veterinario né un tecnico apistico.

I cinque punti etici — bias dei dati, privacy e GDPR, trasparenza, EU AI Act,
limiti e usi impropri — sono in [`docs/etica.md`](docs/etica.md), con le stesse
parole della pagina **Trasparenza** dell'applicazione. L'analisi dei limiti dei
dati è in [`docs/markdown/M2-dati/dati.md`](docs/markdown/M2-dati/dati.md).

## Licenza

[MIT](LICENSE) — Imad El Mir, progetto finale ITS, unità formativa «Strumenti AI e Machine Learning – Python».
