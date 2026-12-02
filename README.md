# /firma

**La skill che compila e firma i tuoi contratti. Funziona con Claude Code e con Codex di OpenAI.**

[![Test](https://github.com/sebyrockcostantino/skill-firma/actions/workflows/test.yml/badge.svg)](https://github.com/sebyrockcostantino/skill-firma/actions/workflows/test.yml)
![Licenza MIT](https://img.shields.io/badge/licenza-MIT-green)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)

![A sinistra il contratto da compilare, a destra lo stesso contratto compilato e firmato dalla skill](esempi/prima-dopo.png)

*Contratto d'esempio, persona e aziende inventate. A sinistra il foglio da compilare, a destra il risultato: la skill ha trovato i campi, ha firmato solo la riga del Collaboratore e ha lasciato vuota quella del Committente.*

## Cosa fa

Dai a Claude Code un PDF (contratto, NDA, accordo, modulo) e la skill:

1. **legge tutto il contratto** e ti segnala le clausole da guardare: penali, esclusive, rinnovi automatici, divieti, articoli da approvare a parte;
2. **compila i campi** con i tuoi dati (nome, ragione sociale, partita IVA, indirizzo...);
3. **mette la tua firma** solo nelle righe che spettano a te, non in quelle dell'altra parte;
4. ti mostra l'**anteprima** e firma solo dopo il tuo ok;
5. prepara la **bozza della mail** di risposta con il PDF firmato allegato, oppure lo **manda in stampa**. Non invia mai niente da sola.

La prima volta fotografi la tua firma su un foglio: la skill la pulisce, toglie lo sfondo e la salva. I tuoi dati li prende da una tua fattura, dalla visura o dal tuo sito, e li conferma con te. Da lì in poi non te li chiede più.

## Installazione

### Con Claude Code (il modo più semplice)

Apri Claude Code e scrivi:

```
Installa la skill da https://github.com/sebyrockcostantino/skill-firma nella cartella delle mie skill personali (~/.claude/skills/firma) e installa le librerie Python che servono.
```

Poi chiudi e riapri Claude Code.

### A mano

1. Serve **Python 3.10 o più recente** ([python.org](https://www.python.org/downloads/)).
2. Scarica questo repository (bottone verde **Code**, poi **Download ZIP**) ed estrailo.
3. Copia la cartella così che il file `SKILL.md` si trovi qui:
   - Windows: `C:\Users\<tuo nome>\.claude\skills\firma\SKILL.md`
   - macOS e Linux: `~/.claude/skills/firma/SKILL.md`
4. Apri il terminale in quella cartella e lancia:
   ```
   pip install -r requirements.txt
   ```
5. Riapri Claude Code.

La cartella deve chiamarsi **`firma`**, come il nome scritto in `SKILL.md`: se la scarichi con un altro nome, rinominala.

### Con Codex di OpenAI

**Funziona, provata il 02/12/2026** (app Codex per Windows). Codex usa lo stesso formato delle skill (cartella con `SKILL.md`, standard aperto [Agent Skills](https://agentskills.io/specification)), ma le cerca in altre cartelle: `~/.agents/skills` per le tue, `.agents/skills` dentro un progetto. **Non legge `~/.claude/skills`.**

1. Copia la cartella `firma` in `~/.agents/skills/firma` (su Windows `C:\Users\<tuo nome>\.agents\skills\firma`) e installa le librerie con `pip install -r requirements.txt`.
2. Riavvia Codex e scrivi `$firma`, seguito dalla richiesta.
3. Codex deve poter **scrivere** nella cartella del contratto: in sola lettura si ferma prima di creare il PDF firmato ([documentazione Codex](https://developers.openai.com/codex/skills)).

Nella prova (contratto, firma e dati inventati) Codex ha eseguito `analizza_pdf.py` e `compila_pdf.py`, ha segnalato le clausole sulle penali e sul rinnovo, ha chiesto il luogo di nascita che mancava nei dati, ha compilato i campi e ha firmato solo la riga del Collaboratore.

### Con ChatGPT: non ancora

Nel mio account ChatGPT ha accettato il caricamento della skill (Skill, poi Aggiungi, poi Carica dal computer), ma in due prove **non l'ha usata**: la prima volta ha risposto che la skill non era disponibile nella sessione, la seconda ha lavorato con i suoi strumenti (Python e PyMuPDF) senza passare dagli script della skill. Il PDF compilato lo ha prodotto comunque, ma questo non è `/firma`. Per questo non scrivo che funziona. Le skill di ChatGPT esistono solo per i piani Business, Enterprise, Healthcare ed Edu, e la guida ufficiale dice che ChatGPT le usa da solo "quando servono", senza un comando per richiamarle ([guida ufficiale](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)). Se la provi e va, o non va, apri una segnalazione.

## Come si usa

- **La prima volta**: scrivi `/firma`. La skill ti chiede prima i tuoi dati (l'indirizzo del tuo sito, una tua fattura, la visura, oppure li scrivi tu: come preferisci), poi la foto della firma (penna nera su un foglio bianco, buona luce, senza ombre) e solo dopo quale documento vuoi compilare.
- **Ogni volta dopo**: scrivi `/firma`. Dati e firma sono già salvati, quindi ti chiede subito quale documento compilare. Se è in Download te lo propone, ma sei tu a scegliere.

Firma e dati stanno sul tuo computer, nella cartella `Documenti/Firma`. Un esempio dei dati è in [`esempi/dati.esempio.json`](esempi/dati.esempio.json).

## Privacy: cosa resta sul tuo computer e cosa no

- La firma (`firma.png`) e i tuoi dati (`dati.json`) sono salvati **solo nella tua cartella Firma**. La skill non li carica su nessun servizio e non li mette in questo repository (il `.gitignore` li esclude).
- **Ma il contratto passa da Claude.** Per leggerlo e per controllare le anteprime, Claude Code vede il testo e le immagini (firma compresa) come qualunque file che gli dai. Valgono le impostazioni sui dati del tuo piano Anthropic.
- **Se il contratto è riservato, controlla prima.** Molti NDA vietano di dare le informazioni a strumenti di intelligenza artificiale senza permesso scritto. La skill ti avvisa, ma la verifica del contratto è tua.
- Lo script `trova_dati.py` apre solo l'indirizzo che gli dai tu, per leggere i dati aziendali.

## Valore legale

Una firma messa come immagine su un PDF è una *firma elettronica semplice*. In Italia il suo valore come forma scritta e come prova lo valuta il giudice caso per caso (Codice dell'Amministrazione Digitale, [art. 20, c. 1-bis](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art20)). Va bene per NDA, accordi tra privati e moduli.

Non sostituisce la firma digitale: le scritture dell'art. 1350, nn. 1-12, del Codice civile fatte in digitale vogliono la firma elettronica qualificata o la firma digitale, a pena di nullità ([CAD art. 21, c. 2-bis](https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82!vig=~art21)). In quei casi la skill te lo dice e non firma.

Le clausole che segnala sono un aiuto alla lettura, non un parere legale. Per i contratti importanti senti un professionista.

**Usala solo per la tua firma e per i tuoi documenti.** Non è fatta per firmare a nome di altri.

## Compatibilità e limiti

- Testata su **Windows 10**. Su macOS e Linux dovrebbe funzionare (gli script sono multipiattaforma e la stampa usa `lp`), ma non l'ho provata: se trovi problemi, apri una segnalazione.
- Lavora su **PDF con testo**. Un PDF scansionato (solo immagine) non ha testo da leggere: le posizioni vanno trovate a occhio sull'anteprima. Un `.docx` va prima convertito in PDF.
- Non crea **firme digitali o qualificate** (con certificato, SPID, CIE): solo la tua firma come immagine.
- Le posizioni di campi e firme sono una proposta da controllare sull'anteprima: documenti con impaginazioni insolite possono richiedere una correzione.

## Cosa c'è dentro

| File | Cosa fa |
|---|---|
| `SKILL.md` | le istruzioni che Claude Code segue |
| `scripts/pulisci_firma.py` | trasforma la foto della firma in un PNG trasparente |
| `scripts/trova_dati.py` | trova i tuoi dati in una fattura, nella visura o sul sito |
| `scripts/analizza_pdf.py` | trova campi da riempire e righe da firmare, e di chi sono |
| `scripts/compila_pdf.py` | scrive i dati, mette la firma e crea le anteprime |
| `scripts/stampa.py` | manda il PDF firmato alla stampante predefinita |
| `esempi/` | contratto d'esempio, prima e dopo, con dati inventati |
| `tests/` | test automatici, con materiale finto |

## Sviluppo

```
pip install -r requirements.txt
python -m unittest discover -s tests -v
```

I test creano da soli contratto, fattura e foto della firma finti: non servono file tuoi. Se apri una segnalazione, **non allegare contratti veri o la tua firma**. Vedi [CONTRIBUTING.md](CONTRIBUTING.md).

## English summary

`/firma` is a [Claude Code](https://claude.com/claude-code) skill that fills in and signs PDF contracts with your saved signature and company details. It reads the whole contract and flags risky clauses, signs only the lines that belong to you (never the other party's), shows a preview and waits for your OK, then drafts the reply email with the signed PDF attached, or sends it to the printer. Your signature and data stay on your computer, but the contract text and previews go through the model like any file you give Claude Code. Tested with Claude Code and with OpenAI Codex (copy the folder to `~/.agents/skills/firma`, run `$firma`, give it write access); ChatGPT accepted the upload but did not use the skill in my tests, so it is not supported yet. The skill and its documentation are in Italian, and the legal notes refer to Italian law. A signature pasted as an image is a *simple electronic signature*: fine for NDAs and private agreements, not a substitute for a qualified or digital signature. MIT licence.

## Licenza

[MIT](LICENSE). Creata da [Seby Costantino](https://www.sebycostantino.it).
