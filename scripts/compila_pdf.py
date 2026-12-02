"""Compila un PDF secondo un piano JSON e crea le anteprime delle pagine toccate.

Uso: python -I compila_pdf.py <originale.pdf> <piano.json> <uscita.pdf> <cartella_anteprime>

Piano (tutte le chiavi facoltative tranne quelle usate):
{
  "firma_png": "C:/Users/.../Firma/firma.png",
  "campi":  {"Nome campo modulo": "valore"},
  "testi":  [{"pagina": 5, "x": 262, "y": 364, "testo": "Mario Rossi", "size": 12}],
  "firme":  [{"pagina": 5, "rect": [112, 584, 262, 614]}]
}
"pagina" parte da 1. "y" e' la linea di base del testo. "rect" e' x0, y0, x1, y1.
Non sovrascrive mai l'originale.
"""
import hashlib
import json
import os
import sys
import pymupdf as fitz


def main(src, piano_path, out, cartella_prev):
    if os.path.abspath(src).lower() == os.path.abspath(out).lower():
        sys.exit("L'uscita deve essere un file diverso dall'originale")
    with open(piano_path, encoding="utf-8") as f:
        piano = json.load(f)
    doc = fitz.open(src)
    toccate = set()

    campi = piano.get("campi") or {}
    if campi:
        for page in doc:
            for w in page.widgets() or []:
                if w.field_name in campi:
                    w.field_value = campi[w.field_name]
                    w.update()
                    toccate.add(page.number)
        mancanti = set(campi) - {w.field_name for p in doc for w in (p.widgets() or [])}
        if mancanti:
            print(f"Campi non trovati nel modulo: {sorted(mancanti)}")

    for t in piano.get("testi") or []:
        page = doc[t["pagina"] - 1]
        page.insert_text((t["x"], t["y"]), t["testo"], fontname=t.get("font", "tiro"),
                         fontsize=t.get("size", 11))
        toccate.add(page.number)

    firme = piano.get("firme") or []
    if firme:
        png = piano.get("firma_png")
        if not png or not os.path.exists(png):
            sys.exit(f"Firma non trovata: {png}")
        for fm in firme:
            page = doc[fm["pagina"] - 1]
            page.insert_image(fitz.Rect(fm["rect"]), filename=png, keep_proportion=True)
            toccate.add(page.number)

    doc.save(out, garbage=3, deflate=True)
    os.makedirs(cartella_prev, exist_ok=True)
    for n in sorted(toccate):
        p = os.path.join(cartella_prev, f"pagina_{n + 1}.png")
        doc[n].get_pixmap(dpi=110).save(p)
        print(f"Anteprima: {p}")
    h = hashlib.sha256(open(out, "rb").read()).hexdigest()
    print(f"Salvato: {out}\nsha256: {h}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
