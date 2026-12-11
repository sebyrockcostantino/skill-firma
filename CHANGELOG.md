# Changelog

Il formato segue [Keep a Changelog](https://keepachangelog.com/it-IT/1.1.0/) e le versioni seguono [SemVer](https://semver.org/lang/it/).

## [1.2.0] - 2026-12-11

La firma non passa più dal modello.

### Cambiato
- `compila_pdf.py`: le anteprime si fanno da una copia senza firma. Al posto della firma c'è un riquadro `[FIRMA]` della stessa misura, così il modello controlla posizione e misura senza vedere il tratto. Il PDF firmato resta completo.
- `compila_pdf.py`: avvisa da solo (`ATTENZIONE pagina N: la firma copre ...`) se la firma finisce sopra del testo; conta solo le parole, le righe `____` no.
- `pulisci_firma.py --apri`: la firma pulita la controlla l'utente nel suo visualizzatore. Lo script segnala in locale firma tagliata dal bordo, sfondo sporco e firma troppo piccola.
- `guardia.py`: blocca anche Read, Grep, Edit e Write su `firma.png`, `firma_anteprima.png` e `firma_foto_originale.jpg`.
- README: la skill riduce i dati che escono, non isola il PC. Nuova sezione "Quando non usarla" e avviso sulle istruzioni nascoste nel testo del contratto.

## [1.1.0] - 2026-12-03

I dati dell'altra parte non passano più dal modello.

### Aggiunto
- `maschera.py`: copre in locale nomi, aziende, indirizzi, luogo e data di nascita, codici fiscali, partite IVA, IBAN, email e telefoni prima che il modello legga il contratto. Pagina locale per controllare l'elenco, togliere i falsi positivi e aggiungere quello che manca. Avvisa se nel contratto c'è un dato simile a uno dell'utente ma diverso.
- `guardia.py`: hook di Claude Code che blocca le letture del PDF originale, del firmato e della tabella dei dati veri.
- `compila_pdf.py --mappa`: rimette i dati veri in locale e copre i dati di terzi nelle anteprime. `--apri` apre il PDF firmato nel lettore dell'utente.

### Cambiato
- Il modello legge solo `testo_mascherato.txt` e `analisi_mascherata.txt`, mai l'originale.
- Per i dati dell'utente si propone prima la visura: una fattura contiene anche i dati di un cliente.
- La bozza della mail si prepara solo dopo aver avvisato che il modello vede il mittente.

## [1.0.0] - 2026-12-02

Prima versione pubblica.

### Aggiunto
- Lettura completa del contratto con segnalazione delle clausole da guardare.
- Compilazione dei campi: spazi `____` nel testo, etichette con i due punti, campi modulo veri (AcroForm).
- Firma solo nei punti dell'utente, distinguendo le due parti dall'intestazione sopra la riga.
- Anteprima delle pagine e firma solo dopo l'ok dell'utente.
- Bozza della mail di risposta con il PDF firmato allegato, oppure stampa sulla stampante predefinita.
- Configurazione iniziale una sola volta: firma da foto (`pulisci_firma.py`) e dati da fattura, visura o sito (`trova_dati.py`).
- Esempi con dati inventati e test automatici.
