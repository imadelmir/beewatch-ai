# Manuale utente di BeeWatch AI

> **Per chi** tiene qualche alveare e vuole tenere in ordine apiari, visite e raccolti.
> **Serve** un computer con l'applicazione già avviata (chi la installa segue il
> [README](../README.md)) e un browser.

BeeWatch AI è un quaderno digitale dell'apiario. Ci scrivi gli alveari e le visite; in cambio ti
mostra a colpo d'occhio cosa va controllato, ti dà una stima di quanto miele può produrre una
colonia, e trasforma le note di una visita in un riepilogo ordinato.

**Una cosa da sapere subito:** BeeWatch AI non è un veterinario e non fa diagnosi. Se sospetti una
malattia, rivolgiti al servizio veterinario della tua ASL o a un tecnico apistico.

## Indice

1. [Entrare nell'applicazione](#1-entrare-nellapplicazione)
2. [La Dashboard](#2-la-dashboard)
3. [Apiari e alveari](#3-apiari-e-alveari)
4. [Le ispezioni](#4-le-ispezioni)
5. [Le previsioni di produzione](#5-le-previsioni-di-produzione)
6. [L'assistente AI](#6-lassistente-ai)
7. [I report](#7-i-report)
8. [Le impostazioni](#8-le-impostazioni)
9. [La pagina Trasparenza](#9-la-pagina-trasparenza)
10. [Se qualcosa non va](#10-se-qualcosa-non-va)

## 1. Entrare nell'applicazione

Apri il browser all'indirizzo che ti ha dato chi ha installato l'applicazione (di solito
<http://localhost:8501>).

![La pagina Accedi: a sinistra la presentazione, a destra email, password, «Ricordami», il bottone Accedi e «Entra con l'utente dimostrativo»](images/app/accedi.png)

- **Hai già un account?** Scrivi email e password e premi **Accedi**. Spunta **Ricordami** se
  vuoi restare dentro anche dopo aver chiuso il browser (per 30 giorni).
- **Vuoi solo provare?** Premi **Entra con l'utente dimostrativo**: trovi un apiario già pieno di
  alveari, visite e raccolti di esempio.
- **Prima volta?** Premi **Registrati**. Servono nome, email e una password (un indicatore ti dice
  se è abbastanza robusta); puoi già scrivere il nome del tuo apiario (o della tua azienda). Spunta il consenso al
  trattamento dei dati e conferma.

Dopo la registrazione ci sono due **primi passi**, che puoi anche saltare:

1. **Il primo alveare**, nell'apiario che hai appena creato;
2. **Le tue preferenze**: dopo quanti giorni un alveare va ricontrollato, se vuoi gli avvisi sulle
   visite a rischio, e se l'assistente può mandare le note a un servizio esterno (vedi il
   [capitolo 6](#6-lassistente-ai)).

In alto a destra della pagina Accedi c'è l'interruttore **Scuro · Chiaro** per il tema; lo stesso
interruttore è nelle Impostazioni.

Per uscire: in basso a sinistra, sul tuo nome, **Esci**.

## 2. La Dashboard

È la prima pagina dopo l'accesso: il riassunto del tuo apiario.

![La Dashboard: quattro riquadri con alveari attivi, ispezioni degli ultimi 30 giorni, miele raccolto e stato generale; sotto il grafico della produzione per anno, la ciambella con lo stato degli alveari, le notifiche e le prossime scadenze](images/app/dashboard.png)

- **I quattro riquadri in alto:** quanti alveari hai, quante visite hai fatto negli ultimi 30
  giorni, quanto miele hai raccolto quest'anno, e lo **stato generale** («Buono», «Attenzione»…).
- **Produzione registrata:** il miele raccolto, anno per anno.
- **Stato alveari:** quanti alveari sono in salute, da tenere d'occhio o critici, secondo l'ultima
  visita di ciascuno.
- **Ultime notifiche e Prossime scadenze:** gli alveari che non visiti da troppo tempo e le visite
  da fare. Quanti giorni sono «troppi» lo decidi tu nelle Impostazioni.
- **Nuova ispezione**, in alto a destra, porta dritto al modulo della visita.

Se hai più apiari, scegli quale guardare nel menu **Apiario attivo**, a sinistra: tutte le pagine
mostrano quello.

## 3. Apiari e alveari

Un **apiario** è il posto dove stanno le arnie; un **alveare** è una singola colonia.

### Aggiungere un apiario

Nella pagina **Alveari** premi **Apiari**: si apre la finestra con i tuoi apiari. Apri **Aggiungi
un apiario**, scrivi il nome (obbligatorio) e, se vuoi, località, coordinate e note. Da qui puoi
anche modificare o eliminare un apiario.

![La finestra «I tuoi apiari» con l'apiario del Noce e le voci «Aggiungi un apiario» e «Modifica o elimina un apiario»](images/app/apiari.png)

Le coordinate sono facoltative e non vengono mai mandate all'assistente AI.

### Aggiungere un alveare

Premi **Nuovo alveare**. Scrivi un **codice** (per esempio «A5»: deve essere unico nell'apiario),
scegli l'apiario e lo stato; data di installazione, anno della regina e note sono facoltativi.
Premi **Salva alveare**.

![La finestra «Nuovo alveare» con codice, apiario, stato, data di installazione, anno della regina e note](images/app/nuovo-alveare.png)

### La tabella degli alveari

![La pagina Alveari: la tabella con codice, apiario, stato, forza, scorte e ultima ispezione di ogni alveare](images/app/alveari.png)

Per ogni alveare vedi stato, **forza** e **scorte** (calcolate dai telaini contati nell'ultima
visita che li ha contati) e la data dell'ultima ispezione. Puoi **cercare**, **esportare** la
tabella in un file per Excel e, con le icone a destra di ogni riga, aprire il dettaglio, modificare
o eliminare l'alveare. Un alveare eliminato sparisce dagli elenchi ma le sue visite restano nello
storico.

## 4. Le ispezioni

### Registrare una visita

Premi **Nuova ispezione** (dalla Dashboard o dalla pagina Ispezioni).

![Il modulo «Nuova ispezione» con alveare, data, rischio rilevato, telaini di covata e di scorte, presenza della regina, sciamatura, peso e note](images/app/nuova-ispezione.png)

- **Obbligatori:** l'alveare e la data (non nel futuro).
- **Il resto** è quello che hai visto: il rischio che hai notato, quanti telaini di covata e di
  scorte, se hai visto la regina, se c'è una sciamatura in corso, il peso dell'arnia.
- **Le note:** scrivi pure come sul quaderno, anche lunghe. Sono quello che l'assistente AI leggerà
  per fare il riepilogo.

Premi **Salva ispezione**.

### Lo storico

![La pagina Ispezioni: lo storico delle visite con ricerca, filtro per periodo, esportazione e paginazione](images/app/ispezioni.png)

La pagina **Ispezioni** mostra tutte le visite, dalla più recente. Puoi cercare, scegliere un
periodo, esportare l'elenco, aprire una visita per leggerla intera o eliminarla.

## 5. Le previsioni di produzione

La pagina **Previsioni** stima quanti chili di miele produce **in media una colonia** in uno stato
degli Stati Uniti in un certo anno.

![La pagina Previsioni: l'avviso sui limiti, la scelta di stato e anno, la stima di 25 kg per colonia per l'Alabama nel 2013 con la banda da 18 a 32 kg, e i fattori principali](images/app/previsioni.png)

**Come si usa.** Scegli lo stato e l'anno, se vuoi collega la stima a un tuo alveare (serve solo a
ritrovarla nello storico), e premi **Aggiorna previsione**. Con «Con parametri scritti a mano» puoi
invece provare dei valori tuoi: è una simulazione e non si salva.

**Come si legge.**

- Il numero grande è la stima, in chili per colonia.
- La **banda di incertezza** (nel grafico e nella frase sotto) dice dove cade il valore vero circa
  8 volte su 10. È larga circa 12 kg: una stima è un ordine di grandezza, non una promessa.
- **Fattori principali** mostra i valori da cui il modello è partito (la resa degli anni prima,
  quante colonie c'erano).
- Più sotto: il confronto fra quanto il modello avrebbe previsto e quanto è stato davvero prodotto
  negli anni passati, e quanto il modello sbaglia in media.

**Il limite più importante** è scritto in cima alla pagina: il modello ha imparato da dati
americani dal 1998 al 2012. Non conosce il tuo alveare, il clima o le fioriture italiane.

## 6. L'assistente AI

La pagina **AI Assistant** trasforma le note di una visita in un riepilogo ordinato.

![La pagina AI Assistant con il riepilogo di una visita: stato «Attenzione», confidenza bassa, elementi rilevati, criticità, un'azione con priorità alta, ciò che non si è potuto dedurre, e il modello che l'ha scritto](images/app/assistente.png)

1. A sinistra scegli la visita (compaiono solo quelle con delle note).
2. Al centro vedi le note esattamente come le leggerà l'assistente.
3. Premi **Genera il riepilogo** e aspetta: di solito servono da pochi secondi a un minuto; con un
   computer lento anche diversi minuti.

**Cosa trovi nel riepilogo.**

| Parte | Cosa vuol dire |
|---|---|
| Stato di salute | il giudizio dell'assistente sulle note: buono, attenzione, critico o non determinabile |
| Confidenza | quanto si fida di quello che ha capito: «bassa» se le note sono scarse o confuse |
| Elementi rilevati | i fatti che ha trovato nelle note |
| Criticità | i problemi, con la loro gravità |
| Azioni suggerite | cosa fare, dalla più urgente |
| Cosa non ha potuto dedurre | quello che le note non dicono: non va preso per «tutto a posto» |

Sopra c'è sempre l'avviso che il testo è **generato da un'intelligenza artificiale**: può
sbagliare, controlla con quello che hai visto tu. Ogni riepilogo resta salvato insieme al nome del
modello che l'ha scritto; puoi generarne altri, i vecchi restano.

**Dove vanno le note.** Di solito l'assistente gira sul tuo computer e le note non escono da lì: lo
dice l'etichetta accanto a «Assistente BeeWatch» (per esempio «Ollama · llama3.1:8b sul PC»). Se chi ha
installato l'applicazione ha scelto un servizio esterno, le note verrebbero inviate a quel
servizio: in quel caso l'assistente funziona solo se tu lo permetti in **Impostazioni → AI e
Modelli**. All'inizio è spento.

## 7. I report

La pagina **Report** prepara un documento sul tuo apiario, da tenere o da stampare.

![La pagina Report: tre modelli (Report mensile, Analisi della produzione, Stato sanitario) con il bottone Genera, e sotto l'archivio dei report generati](images/app/report.png)

- **Report mensile:** le visite e i raccolti di un mese, con una sintesi.
- **Analisi della produzione:** tutti i raccolti, per anno, per tipo di miele e per alveare.
- **Stato sanitario:** per ogni alveare lo stato, l'ultima visita, il rischio e chi va rivisto.

Premi **Genera** sul modello che vuoi (per il mensile scegli anno e mese). Il report finisce
nell'**archivio** qui sotto: puoi riaprirlo, scaricarlo in **CSV** (si apre con Excel),
**Excel** o **PDF**, oppure eliminarlo. Un report è una fotografia: riaprirlo dopo mostra gli
stessi numeri di quando l'hai generato.

## 8. Le impostazioni

![La pagina Impostazioni, scheda Profilo: dati del profilo, sicurezza con il cambio della password, aspetto con l'interruttore del tema e il riquadro rosso per cancellare l'account](images/app/impostazioni.png)

| Scheda | Cosa puoi fare |
|---|---|
| **Profilo** | cambiare nome ed email; cambiare la password (serve quella attuale); scegliere il tema chiaro o scuro; **cancellare l'account** |
| **Notifiche** | dopo quanti giorni un alveare va ricontrollato (da 7 a 90); se vuoi gli avvisi sulle visite a rischio |
| **AI e Modelli** | vedere quale assistente è in uso e dove gira; permettere o no l'invio delle note a un servizio esterno; vedere il modello di previsione e quanto sbaglia |
| **Database** | vedere come è configurata l'installazione (senza password) |

**Cancellare l'account** cancella per sempre tutto: apiari, alveari, visite, raccolti, stime,
riepiloghi, report. Ti chiede la password e una conferma, e non si torna indietro.

Cambiando la password, tutti gli accessi «ricordati» sugli altri browser si chiudono.

## 9. La pagina Trasparenza

![La pagina Trasparenza: l'avvertenza sul veterinario in cima e sei riquadri su cosa fa il sistema, i dati trattati, l'AI generativa, i limiti del modello, il veterinario e le regole](images/app/trasparenza.png)

Qui l'applicazione dice, con parole semplici, cosa fa, quali dati tratta e dove li conserva,
quando c'è di mezzo un'intelligenza artificiale, quali sono i limiti delle previsioni, e quali
regole valgono per i tuoi dati. Sotto trovi anche dove gira l'assistente di questa installazione e
quanto sbaglia il modello di previsione.

## 10. Se qualcosa non va

| Cosa vedi | Cosa fare |
|---|---|
| «Non riesco a raggiungere il database» | il database è spento: chi ha installato l'applicazione deve riavviarlo (`docker compose up -d`). La pagina riprova da sola |
| Previsioni dice di caricare i dati | i dati USDA non sono ancora nel database: chi ha installato l'applicazione lancia il caricamento (README, passo 2) |
| L'assistente «non ha risposto come doveva» | il modello è lento o spento. Riprova; se succede sempre, chi ha installato l'applicazione può aumentare il tempo d'attesa (`LLM_TIMEOUT`) o controllare Ollama |
| L'assistente dice che l'invio delle note è spento | l'assistente è un servizio esterno: se vuoi usarlo, accendi l'interruttore in Impostazioni → AI e Modelli |
| «Nuovo alveare» non si può premere | prima serve un apiario: premi **Apiari** e aggiungine uno |
| «Nuova ispezione» non si può premere | prima serve almeno un alveare |
| Ho dimenticato la password | l'applicazione non ha il recupero della password: chiedi a chi l'ha installata |
