# Architettura di BeeWatch AI

> **Task** M8-T2 · **Stato** l'applicazione com'è su `main` a dicembre 2026
> **Collegati** → [`README.md`](../README.md) · [`model_card.md`](model_card.md) ·
> [`prompt_engineering.md`](prompt_engineering.md) · [`etica.md`](etica.md) ·
> [`diagrams/`](diagrams/)

Questo documento spiega **come è fatta** l'applicazione: i pezzi, come passano i dati dal CSV
alla previsione e dalle note al riepilogo, lo schema del database, e le scelte che reggono il
tutto, ognuna con il motivo e le alternative scartate. I diagrammi sono scritti in Mermaid dentro
questo file: GitHub li disegna, e si correggono come testo.

## 1. I componenti

```mermaid
flowchart TB
    utente([Apicoltore nel browser])

    subgraph app["app/ · interfaccia Streamlit"]
        router["Home.py<br/>router e lucchetto"]
        pagine["8 pagine<br/>schermate/ e pages/"]
        avvio["avvio.py<br/>stato della sessione, cache, interruttore del DB"]
        grafica["ui.py · schede.py · tema.py<br/>card, temi, CSS"]
    end

    subgraph pacchetto["beewatch/ · il pacchetto (non sa che Streamlit esiste)"]
        servizi["services.py · Servizi<br/>regole, validazione, permessi"]
        repo["repositories*.py<br/>SQL parametrizzato, transazioni"]
        db["database.py<br/>una connessione per transazione"]
        ml["ml/<br/>features, train, predictor"]
        ai["ai/<br/>LLMClient, prompt, riepilogo"]
        etl["etl.py<br/>extract, transform, load"]
        base["config · exceptions · logging · sicurezza"]
    end

    mysql[("MySQL 8.4<br/>18 tabelle")]
    joblib[["models/produzione_v1.joblib<br/>+ .json"]]
    llm{{"Ollama in locale<br/>o OpenRouter"}}
    csv[/"data/honeyproduction.csv"/]

    utente --> router --> pagine
    pagine --> avvio --> servizi
    pagine --> grafica
    servizi --> repo --> db --> mysql
    servizi --> ml --> joblib
    servizi --> ai --> llm
    csv --> etl --> db
```

| Strato | Cosa fa | Cosa **non** fa |
|---|---|---|
| `app/` | disegna le pagine, tiene lo stato della sessione, chiama `Servizi` | niente SQL, niente scikit-learn, niente client HTTP del modello di linguaggio (un test lo controlla) |
| `beewatch/services.py` | ogni operazione che l'interfaccia può chiedere: valida, controlla che i dati siano dell'utente, coordina repository, modello e assistente | non conosce Streamlit |
| `beewatch/repositories*.py` | le query, una per operazione, sempre con parametri e dentro una transazione | non decide regole di dominio |
| `beewatch/ml/` | feature, addestramento, valutazione, caricamento del modello salvato | non scrive nel database (tranne la riga di `modelli`, dallo script di training) |
| `beewatch/ai/` | client astratto con due provider, prompt versionati, validazione della risposta | non salva nulla: lo fa il servizio |
| `scripts/` | ETL, addestramento, verifica del modello di linguaggio, prova del prompt, grafici | solo lettura degli argomenti: il lavoro è nel pacchetto |

## 2. Dal CSV alla previsione

```mermaid
flowchart LR
    csv[/"honeyproduction.csv<br/>626 righe, libbre"/] -->|"extract<br/>SHA-256 controllato"| grezzo["DataFrame grezzo"]
    grezzo -->|"transform<br/>regole R1–R12, libbre → kg"| puliti["righe pulite<br/>+ scartate con il motivo"]
    puliti -->|"load<br/>una transazione, upsert"| tab[("produzione_usda")]
    tab -->|"query Q8<br/>40 stati × 15 anni"| pannello["pannello di 600 righe"]
    pannello -->|"feature dell'anno prima<br/>ColumnTransformer"| pipe["Pipeline<br/>RandomForestRegressor"]
    pipe -->|"joblib + metadati<br/>sha256, metriche, intervallo"| file[["produzione_v1.joblib"]]
    file -->|"Predittore<br/>controlla impronta e feature"| stima["stima + banda p10–p90"]
    tab -->|"storia dello stato fino a t − 1"| stima
    stima -->|"se la banda non supera la stima"| prev[("previsioni<br/>con feature_json")]
```

- L'ETL si lancia a mano (`scripts/run_etl.py`), anche dentro il contenitore; si può ripetere.
- L'addestramento si lancia a mano (`scripts/train_model.py`) e **legge sempre dal database**,
  mai dal CSV. L'applicazione non addestra mai: carica il file una volta sola
  (`avvio.servizi`, in `st.cache_resource`).
- Ogni previsione salvata porta la versione del modello e le feature usate (`previsioni.feature_json`):
  si può sempre ricostruire perché il modello ha detto quel numero.

## 3. Dalle note al riepilogo

```mermaid
sequenceDiagram
    actor A as Apicoltore
    participant P as Pagina AI Assistant
    participant S as Servizi
    participant R as Repository
    participant L as LLMClient (Ollama / OpenRouter)
    A->>P: sceglie l'ispezione, «Genera il riepilogo»
    P->>S: genera_riepilogo_ispezione(utente, ispezione)
    S->>S: provider esterno e interruttore spento? rifiuta, nessuna nota esce
    S->>R: ispezione (solo se dell'utente), alveare, 3 ispezioni prima, raccolti
    R-->>S: contesto, senza coordinate né località
    S->>L: system prompt v2 + richiesta, note tra delimitatori, risposta JSON
    L-->>S: testo
    S->>S: valida lo schema, se sbagliato un solo tentativo correttivo
    S->>R: salva riepilogo + provider, modello, prompt, durata, token
    S-->>P: RiepilogoGenerato (o «non disponibile» onesto)
    P-->>A: avviso AI fisso + riepilogo strutturato
```

Un errore del provider (timeout, rete, chiave) arriva all'interfaccia come `LLMError` con un
messaggio in italiano, e **nulla viene salvato**. Le chiamate hanno tentativi con attesa crescente e
un tetto di tempo (`LLM_TIMEOUT`).

## 4. Il database

Diciotto tabelle, tutte con chiavi esterne. Le prime quindici sono anche in
[`diagrams/er_diagram.dbml`](diagrams/er_diagram.dbml) (con l'immagine `er_diagram.png`);
`report`, `preferenze_utente` e `sessioni` sono arrivate dopo e stanno qui sotto.

```mermaid
erDiagram
    utenti ||--o{ apiari : possiede
    apiari ||--o{ alveari : contiene
    stati_alveare ||--o{ alveari : "stato di"
    alveari ||--o{ ispezioni : "visitato in"
    livelli_rischio ||--o{ ispezioni : "rischio di"
    apiari ||--o{ raccolti : produce
    alveari |o--o{ raccolti : "attribuito a"
    tipi_miele ||--o{ raccolti : "tipo di"
    ispezioni ||--o{ riepiloghi_ispezione : riassunta
    utenti ||--o{ riepiloghi_ispezione : "chiesto da"
    stati_usa ||--o{ produzione_usda : "dati USDA di"
    stati_usa ||--o{ previsioni : "stato di riferimento"
    modelli ||--o{ previsioni : "prodotta da"
    utenti ||--o{ previsioni : "chiesta da"
    alveari |o--o{ previsioni : "collegata a"
    utenti ||--o{ report : archivia
    apiari |o--o{ report : "riguarda"
    utenti ||--o| preferenze_utente : sceglie
    utenti ||--o{ sessioni : "ricordato in"
    utenti ||--o{ conversazioni : apre
    conversazioni ||--o{ messaggi : contiene
```

| Gruppo | Tabelle | Note |
|---|---|---|
| Operativo | `utenti`, `apiari`, `alveari`, `ispezioni`, `raccolti` | i dati dell'apicoltore; tutto dipende da `utenti` con `ON DELETE CASCADE` (GDPR art. 17) |
| Riferimento | `stati_alveare`, `livelli_rischio`, `tipi_miele`, `stati_usa` | valori ammessi, riempiti dal seed |
| USDA e modello | `produzione_usda`, `modelli`, `previsioni` | i dati di addestramento, le versioni del modello, le stime salvate |
| AI e tracciabilità | `riepiloghi_ispezione`, `conversazioni`, `messaggi` | i riepiloghi con modello e prompt; `conversazioni` e `messaggi` sono pronti per una chat libera che l'interfaccia non ha |
| Account | `report`, `preferenze_utente`, `sessioni` | archivio dei report, scelte delle Impostazioni, accessi ricordati (solo l'impronta del token) |

Lo schema è in `sql/schema.sql` più cinque estensioni `sql/schema_0N_*.sql`, ripetibili, che MySQL
esegue da solo al primo avvio. Le query che giustificano lo schema (Q1–Q11) sono in
[`markdown/M2-dati/M2-T4_schema.md`](markdown/M2-dati/M2-T4_schema.md).

## 5. Come gira: Docker

```mermaid
flowchart LR
    browser([browser]) -->|"localhost:8501"| app
    subgraph compose["docker compose"]
        app["app<br/>python:3.11-slim, utente 1000<br/>healthcheck: config + Streamlit + SELECT 1"]
        mysql[("mysql 8.4<br/>volume dati_mysql")]
        app -->|"mysql:3306<br/>utente con 4 privilegi"| mysql
    end
    sql[/"sql/*.sql"/] -->|"al primo avvio"| mysql
    app -.->|"host.docker.internal:11434"| ollama{{"Ollama sul computer"}}
```

`docker compose up -d --build` avvia tutto; l'app parte solo quando MySQL è `healthy`. Il computer
raggiunge MySQL solo su `127.0.0.1` (opzione B del README).

## 6. Le scelte, con i motivi

### 6.1 Due cartelle: l'interfaccia chiama, il pacchetto decide

**Scelta.** Tutta la logica sta in `beewatch/`; `app/` disegna e chiama `Servizi`. Le pagine non
importano il database, scikit-learn o il client del modello di linguaggio, e non contengono SQL:
lo controllano i test di `tests/test_app_struttura.py`.

**Perché.** La logica si prova senza avviare l'interfaccia (la maggior parte dei 1866 test non apre
Streamlit), e gli errori hanno un posto solo dove nascere e uno solo dove essere mostrati
(`mostra_errore`).

**Scartato.** La logica dentro le pagine, come negli esempi di Streamlit: ogni regola andrebbe
provata cliccando, e una stessa regola finirebbe copiata in due pagine.

### 6.2 SQL scritto a mano nei repository, non un ORM

**Scelta.** `mysql-connector-python`, query parametrizzate scritte a mano nei repository, una
connessione aperta e chiusa per ogni transazione (`Database.transazione()`).

**Perché.** Lo schema è progettato a partire da undici query concrete (Q1–Q11): averle scritte così
nel codice le rende leggibili e confrontabili con il documento. Con i parametri non c'è SQL
injection; senza pool non c'è stato condiviso fra i thread di Streamlit.

**Scartato.** Un ORM come SQLAlchemy: una dipendenza e un livello in più da spiegare, per un
database di diciotto tabelle; e le query generate non sarebbero quelle documentate. Un pool di
connessioni: con un utente alla volta non serve, e andrebbe chiuso allo spegnimento.

### 6.3 MySQL come archivio principale, il CSV solo come ingresso

**Scelta.** Il CSV USDA è versionato nel repository con la sua impronta SHA-256 (DA-04) e passa
dall'ETL a MySQL; da lì in poi **tutto** legge dal database, anche l'addestramento.

**Perché.** È il requisito del docente (il database come storage primario, non file), e rende il
modello riproducibile: stessi dati nel database, stesso seme, stesse previsioni.

**Scartato.** Addestrare leggendo il CSV con pandas: più semplice, ma due fonti di verità che
possono divergere. Scaricare il CSV da Kaggle a ogni installazione: serve un account e la versione
non è garantita.

### 6.4 Il modello è un file con i suoi metadati, addestrato fuori dall'app

**Scelta.** `scripts/train_model.py` salva la Pipeline con joblib e, accanto, un JSON con versione,
dati, metriche, intervallo, librerie e impronta. `Predittore` rifiuta un file la cui impronta o le
cui feature non corrispondono; l'app lo carica una sola volta.

**Perché.** Il criterio di accettazione (battere la persistenza, DA-05) si verifica una volta,
quando si addestra, e il risultato resta scritto accanto al file. L'app parte in pochi secondi e
mostra numeri che si possono ricontrollare.

**Scartato.** Addestrare all'avvio dell'app: lento e non riproducibile fra un avvio e l'altro.
Salvare solo il `.joblib`: non si saprebbe più con quali dati e con quali metriche è nato.

### 6.5 Un client astratto per il modello di linguaggio, la risposta validata dal codice

**Scelta.** `LLMClient` con due implementazioni (`ClientOllama`, `ClientOpenRouter`) scelte dal
`.env`; prompt in file versionati (`beewatch/ai/prompts/`); risposta in JSON validata da
`riepilogo.py`, con un solo tentativo correttivo.

**Perché.** Cambiare provider è una riga del `.env`, senza toccare il codice. Ollama tiene le note
sul computer (la scelta predefinita, per la privacy). E un modello piccolo sbaglia il formato
abbastanza spesso: è il codice a garantire che all'utente arrivi un riepilogo valido o un «non
disponibile» onesto, mai un testo libero inventato.

**Scartato.** LangChain o un SDK di un provider: dipendenze grandi per due chiamate HTTP, e un
provider solo. Mostrare il testo del modello così com'è: nessuna garanzia su campi, valori e
lunghezza.

### 6.6 Docker con il minimo dei privilegi

**Scelta.** Due servizi. L'app riceve solo le variabili che le servono (non la password di root),
gira come utente non root e si connette con un utente MySQL che ha solo `SELECT`, `INSERT`,
`UPDATE` e `DELETE`; root non è raggiungibile dalla rete. Lo schema lo crea MySQL al primo avvio.

**Perché.** Un errore nell'app, o una query sbagliata, non può cancellare tabelle né cambiare lo
schema. E `docker compose up` basta, senza comandi manuali.

**Scartato.** Un solo contenitore con app e database: niente separazione e niente controllo di
salute separato. L'utente applicativo con tutti i privilegi, come nel primo compose: più comodo,
ma ogni bug diventerebbe un rischio per lo schema.

### 6.7 Streamlit con un router, lo stato in un posto solo, il tema nativo

**Scelta.** `app/Home.py` usa `st.navigation`: prima dell'accesso mostra solo Accedi e Registrati,
poi le otto pagine. Lo stato della sessione e le letture in cache stanno solo in `app/avvio.py`;
un interruttore ferma per qualche secondo le letture quando il database non risponde. Colori e
font sono il tema nativo di Streamlit (chiaro e scuro) più un solo file CSS.

**Perché.** Una pagina non si raggiunge senza accesso, e ogni pagina parte con la stessa riga
(`avvia`). Lo stato in un posto solo evita due chiavi diverse per la stessa cosa. Il tema nativo
cambia anche grafici e widget di Streamlit, che il solo CSS non raggiungerebbe.

**Scartato.** La cartella `pages/` automatica di Streamlit: mostra tutte le pagine nel menu anche
a chi non ha fatto l'accesso. Un frontend separato (React o simili): fuori dal requisito
«interfaccia interamente in Streamlit».

### 6.8 L'accesso ricordato con un token, non con l'id dell'utente

**Scelta.** «Ricordami» scrive nel browser un token casuale; nel database c'è solo la sua impronta
SHA-256 (`sessioni`), con una scadenza. Cambiare la password chiude tutte le sessioni.

**Perché.** Chi legge il database non può impersonare nessuno, e un cookie non si può falsificare
cambiando un numero.

**Scartato.** Salvare l'id dell'utente nel cookie: basterebbe cambiarlo per entrare come un altro.
Salvare il token in chiaro: chi ottiene una copia del database potrebbe usarlo.

## 7. Le regole che i test fanno rispettare

| Regola | Test |
|---|---|
| le pagine non importano database, ML o client del modello di linguaggio, e non contengono SQL | `tests/test_app_struttura.py` |
| ogni pagina parte con `avvia()` | `tests/test_app_struttura.py` |
| i paragrafi della pagina Trasparenza sono quelli di `docs/etica.md` | `tests/test_pagina_trasparenza.py` |
| il modello caricato corrisponde all'impronta e alle feature dei metadati | `tests/test_predictor.py`, `tests/test_addestramento.py` |
| coordinate e località non entrano mai nel prompt; i log non contengono le note | `tests/test_assistente.py`, `tests/test_ai_offline.py` |
| l'utente dell'applicazione ha esattamente quattro privilegi, root non è raggiungibile | `tests/test_docker_stack.py` |
| il flusso intero, dal CSV al report, funziona su MySQL vero | `tests/test_e2e.py` |
