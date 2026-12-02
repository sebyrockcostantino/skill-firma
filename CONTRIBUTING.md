# Contribuire

Grazie dell'interesse. La skill è piccola e vuole restare semplice.

## Segnalare un problema

Apri una *issue* e racconta cosa è successo: sistema operativo, versione di Python, e come è fatto il documento (campi `____`, campi modulo, tabelle, firme affiancate).

**Non allegare contratti veri, la tua firma o i tuoi dati.** Se serve un documento per riprodurre il problema, crea un PDF d'esempio con dati inventati.

## Proporre una modifica

1. Fai un fork e un ramo per la modifica.
2. Se cambi come vengono trovati campi o firme (`scripts/analizza_pdf.py`), aggiungi un test in `tests/test_firma.py` con un documento finto creato in `tests/fixture.py`.
3. Prima di aprire la pull request lancia i test:
   ```
   pip install -r requirements.txt
   python -m unittest discover -s tests -v
   ```
4. Descrivi nella pull request cosa cambia e perché.

## Regole che non cambiano

- La firma si mette solo nei punti dell'utente, e solo dopo il suo ok sull'anteprima.
- La skill non invia mai niente da sola: solo bozze o stampa su richiesta.
- Nessun dato personale, nessuna firma e nessun contratto vero nel repository.
