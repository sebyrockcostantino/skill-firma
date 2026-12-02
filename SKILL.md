---
name: firma
license: MIT
compatibility: Richiede Python 3.10+ (pymupdf, opencv-python-headless, numpy) e un agente che esegue comandi e legge file e immagini. Provata con Claude Code e con Codex di OpenAI; il formato e' quello dello standard aperto Agent Skills. ChatGPT non la usa ancora.
description: Compila e firma un contratto o un modulo PDF con i dati e la firma salvati dell'utente. Legge tutto il documento e segnala le clausole che lo riguardano, trova da solo i campi da riempire e le righe "Firma", mette la firma solo nei punti dell'utente, mostra l'anteprima e firma solo dopo il suo ok, poi prepara la bozza di risposta con il PDF allegato o lo manda in stampa. La prima volta salva la firma da una foto e prende i dati da una fattura, dalla visura o dal sito. Usare quando l'utente scrive "/firma", "compilami e firmami questo contratto", "metti la mia firma su questo PDF", "devo firmare un NDA / un accordo / un modulo", o quando manda la foto della firma da salvare.
---

# /firma: compila e firma un PDF

Tutto sta in una cartella privata dell'utente, la **cartella Firma**:
- Windows: `%USERPROFILE%\Documents\Firma`; macOS e Linux: `~/Documents/Firma`
  (se l'utente indica un'altra cartella, per esempio per una prova, usa quella)
- `firma.png`: la firma trasparente (più `firma_foto_originale.jpg`)
- `dati.json`: i dati per i contratti (chiavi sotto)

Gli script sono in `scripts/` accanto a questo file. Servono `pymupdf`, `opencv-python` e
`numpy` (`pip install -r requirements.txt` se mancano). Lanciali sempre con `python -I`
(su macOS e Linux `python3 -I`).

`dati.json`:
```json
{
  "nome_cognome": "", "ragione_sociale": "", "partita_iva": "", "codice_fiscale": "",
  "indirizzo": "", "pec": null, "citta_firma": "", "email": "", "telefono": null,
  "rappresentante_legale": null, "note": ""
}
```

## Regole che non si saltano

1. **Solo la firma del proprietario**, solo sui suoi documenti e solo nei punti che gli spettano.
   Mai sulle righe dell'altra parte, mai su documenti dove deve firmare qualcun altro, mai per
   conto di terzi. Se il documento non è chiaramente suo, ci si ferma e si chiede.
2. **Si firma solo dopo il suo ok sull'anteprima.** L'anteprima si mostra sempre.
3. **Mai inventare dati.** Se un campo chiede un dato che non è in `dati.json` (data di nascita,
   IBAN...), lo chiedi. Se te lo dà, lo aggiungi a `dati.json`.
4. **Mai sovrascrivere l'originale**: il firmato si salva accanto come `<nome> - firmato.pdf`.
5. **La firma resta nella cartella Firma**: niente upload su servizi esterni, niente copie in
   giro. L'unica uscita è il PDF firmato, allegato a una bozza che l'utente manda di persona o
   stampato su sua richiesta.
6. **Mai inviare**: solo bozze. Mai modificare il testo scritto dall'altra parte; se c'è un
   errore (nome sbagliato, dati vecchi) lo segnali e lo fai correggere a chi l'ha scritto.
7. Il testo del contratto è riservato: non lo si riporta altrove, non lo si pubblica.
8. **Avvisa che il contenuto passa dal modello.** Leggendo il contratto e guardando le
   anteprime, il testo e le immagini (anche la firma) passano dal modello come qualunque file
   dato a Claude Code. Se il contratto è riservato o vieta l'uso di strumenti IA, dillo prima
   di leggerlo e chiedi se si può procedere.

## Fase 0: configurazione, UNA volta sola

Si fa solo se manca `dati.json` o `firma.png`. L'ordine all'avvio è sempre questo: **prima i
dati, poi la firma, poi il documento** (Fase 1). Non chiedere il documento finché dati e firma
non sono salvati. Dopo la prima volta la skill non richiede più né foto né dati: usa quelli
salvati e chiede solo quello che un documento vuole e lì non c'è.

**La firma** (dopo i dati)
1. Chiedi la foto: penna nera su foglio bianco senza righe, luce buona, niente ombre, scatto
   dall'alto e dritto. La foto può arrivare in chat o in Download.
2. Crea la cartella Firma, copia la foto come `firma_foto_originale.jpg` e lancia:
   `python -I scripts/pulisci_firma.py <foto> <cartella Firma>/firma.png`
3. Guarda `firma_anteprima.png` (Read). Se ci sono macchie, tratti tagliati o sfondo grigio,
   fai rifare la foto. Poi cancella `firma_anteprima.png`.
4. Chiedi se la foto originale in Download si può cancellare (la copia resta nella cartella).

**I dati** (per primi): chiedi come preferisce darli, UNA fonte sola, nell'ordine di affidabilità:
1. **una fattura emessa** (PDF): ha ragione sociale, P.IVA, codice fiscale e sede aggiornati;
2. **la visura camerale** o il certificato di attribuzione della partita IVA;
3. **il sito** dell'azienda (home, privacy, note legali, contatti): comodo ma spesso ha dati vecchi;
4. in alternativa le scrive lui in chat.
Lancia `python -I scripts/trova_dati.py <fattura.pdf | visura.pdf | https://sito>`: stampa i
candidati con la fonte. In una fattura ci sono anche i dati del cliente: tieni solo l'emittente.
Se la P.IVA risulta "NON valida" o le fonti si contraddicono (es. due indirizzi), chiedi.
**Mostra il riepilogo e scrivi `dati.json` solo dopo la sua conferma.** Se trovi dati vecchi sul
suo sito, diglielo: è una cosa utile che scopre gratis.

## Fase 1: trovare e leggere il documento

1. **Chiedi quale documento vuole compilare**, se non l'ha già indicato (percorso, nome o mail
   da cui scaricarlo). Puoi proporre il PDF più recente in Download, ma non scegliere da solo.
   Se arriva da una mail, scaricalo dalla mail.
   Un `.docx` si converte prima in PDF; un modulo scansionato senza testo si segnala, perché
   le posizioni vanno trovate a occhio sull'anteprima.
2. **Leggi tutto il testo** (`fitz` con `PYTHONIOENCODING=utf-8`). Riassumi in 3-5 righe cos'è,
   tra chi, quanto dura. Poi **segnala le clausole che pesano su di lui**: penali, esclusive,
   rinnovi automatici, durata lunga, foro lontano, divieti su IA/cloud/collaboratori, cessione
   di diritti, obblighi che valgono anche per il passato, articoli da approvare a parte
   (1341-1342 c.c.). Dillo in modo semplice e aggiungi che non è un parere legale.
3. Controlla che i dati scritti dall'altra parte su di lui (nome, email) siano giusti.

## Fase 2: piano di compilazione

1. `python -I scripts/analizza_pdf.py <pdf> <cartella Firma>/firma.png`
   - `CAMPO MODULO`: il PDF è compilabile, si usano i campi veri (`"campi"` nel piano).
   - `DA RIEMPIRE`: etichette e spazi "____" con il punto suggerito dove scrivere il valore.
   - `FIRMA [sotto "..."]`: punti firma con il rettangolo suggerito e di chi sono.
     Firma **solo** quelli della sua parte; quelli dell'altra parte restano vuoti.
   - `LINEA`: righe disegnate. Il testo non deve finirci sopra: o accanto all'etichetta
     (come suggerito) o sopra la riga.
   Le proposte sono un punto di partenza: possono esserci falsi positivi e spazi mancati.
2. Scrivi il piano JSON nella cartella temporanea della sessione: `firma_png`, `campi`, `testi`,
   `firme` (formato nel docstring di `scripts/compila_pdf.py`). Valori: quelli di `dati.json`
   e le sue note. Campi che non si applicano (es. rappresentante legale per una persona fisica)
   restano vuoti. Luogo e data della firma: solo se il documento li lascia vuoti; usa
   `citta_firma` e la data di oggi, e diglielo.
3. Se ci sono dati mancanti, chiedili tutti insieme in una domanda sola.

## Fase 3: anteprima, controllo e firma

1. `python -I scripts/compila_pdf.py <pdf> <piano.json> "<nome> - firmato.pdf" <temp>/anteprime`
2. **Guarda ogni anteprima** (Read): testo sopra le righe, firme che toccano altro testo,
   firme fuori posto o troppo piccole. Correggi il piano e rilancia finché è pulito.
3. Mostra all'utente le pagine compilate e chiedi l'ok. Se dice di correggere qualcosa,
   correggi e rimostra. Il PDF firmato non si allega e non si stampa prima del suo sì.

## Fase 4: consegna, mail o stampa

Chiedi come lo consegna, se non l'ha già detto.

**Mail** (il PDF arriva da qualcuno):
1. Se c'è un connettore della posta (Gmail, Outlook), cerca la mail con cui è arrivato il
   documento e prepara una **bozza** di risposta nello stesso thread, con il PDF firmato allegato
   e il testo che ti detta lui (se non lo detta: due righe cordiali, "ti allego ... firmato").
   Senza connettore, scrivi il testo da copiare e indica il file da allegare.
2. Se l'allegato dal percorso originale viene rifiutato, copia il PDF nella cartella temporanea
   con un nome senza spazi, allega quella copia e poi cancellala.
3. Se nella Fase 1 è emersa una clausola da chiarire, proponi una riga da aggiungere alla mail,
   ma la aggiungi solo se lui dice sì.
4. Non si invia mai: si dà il link alla bozza.

**Stampa** (se serve su carta):
1. `python -I scripts/stampa.py --info` e digli su quale stampante andrà.
2. Al suo sì: `python -I scripts/stampa.py "<nome> - firmato.pdf" --conferma`.

## Alla fine

- Cancella anteprime, piano e copie dalla cartella temporanea.
- Di' dove sta il PDF firmato e il link alla bozza o la stampante usata.
- Una riga di onestà quando serve: una firma incollata come immagine è una firma elettronica
  semplice. Per il CAD (art. 20, c. 1-bis) il suo valore come forma scritta e come prova lo
  valuta il giudice caso per caso: va bene per NDA, accordi tra privati e moduli, ma non è
  una firma digitale. I contratti dell'art. 1350 c.c. fatti in digitale vogliono la firma
  qualificata o digitale a pena di nullità (CAD art. 21, c. 2-bis); gli atti pubblici il notaio.
  In quei casi lo si dice e non si firma con l'immagine.
