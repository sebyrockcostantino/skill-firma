# Changelog

Il formato segue [Keep a Changelog](https://keepachangelog.com/it-IT/1.1.0/) e le versioni seguono [SemVer](https://semver.org/lang/it/).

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
