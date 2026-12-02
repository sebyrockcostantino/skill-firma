"""Test della skill /firma. Si lanciano da questa cartella con:
    python -m unittest discover -s tests -v
Usano solo materiale finto creato al volo (vedi fixture.py)."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest

import cv2
import pymupdf as fitz

QUI = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(os.path.dirname(QUI), "scripts")
sys.path.insert(0, QUI)
sys.path.insert(0, SCRIPTS)
import fixture  # noqa: E402
import trova_dati  # noqa: E402

ENV = dict(os.environ, PYTHONIOENCODING="utf-8")


def lancia(script, *args):
    return subprocess.run([sys.executable, "-I", os.path.join(SCRIPTS, script), *args],
                          capture_output=True, text=True, encoding="utf-8", env=ENV, timeout=120)


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def scrivi_json(path, dati):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(dati, f)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def p(self, nome):
        return os.path.join(self.d, nome)


class PartitaIva(unittest.TestCase):
    def test_valida_e_non_valida(self):
        self.assertTrue(trova_dati.piva_valida("01234567897"))
        self.assertFalse(trova_dati.piva_valida("01234567890"))
        self.assertFalse(trova_dati.piva_valida("123"))


class TrovaDati(Base):
    def test_fattura_emittente_e_cliente(self):
        fixture.crea_fattura(self.p("fattura.pdf"))
        r = lancia("trova_dati.py", self.p("fattura.pdf"))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("01234567897", r.stdout)
        self.assertIn("FRRGLI90A41H501X", r.stdout)
        self.assertIn("giuliaferri@pec.it", r.stdout)
        self.assertIn("(NON valida)", r.stdout)          # la partita IVA del cliente


class PulisciFirma(Base):
    def test_png_trasparente_senza_segni_sul_bordo(self):
        fixture.crea_foto_firma(self.p("foto.jpg"))
        r = lancia("pulisci_firma.py", self.p("foto.jpg"), self.p("firma.png"))
        self.assertEqual(r.returncode, 0, r.stderr)
        img = cv2.imread(self.p("firma.png"), cv2.IMREAD_UNCHANGED)
        self.assertEqual(img.shape[2], 4)
        alpha = img[..., 3]
        self.assertGreater(int(alpha.max()), 200)         # c'e' inchiostro
        self.assertEqual(int(alpha[0, 0]), 0)             # lo sfondo e' trasparente
        self.assertEqual(int(alpha[-1, -1]), 0)
        self.assertLess(img.shape[0], 300)                # ritagliata, senza il segno spurio in basso


class Analizza(Base):
    def test_campi_e_punti_firma(self):
        fixture.crea_contratto(self.p("c.pdf"))
        fixture.crea_foto_firma(self.p("foto.jpg"))
        lancia("pulisci_firma.py", self.p("foto.jpg"), self.p("firma.png"))
        r = lancia("analizza_pdf.py", self.p("c.pdf"), self.p("firma.png"))
        self.assertEqual(r.returncode, 0, r.stderr)
        out = r.stdout
        self.assertIn('FIRMA [sotto "Il Committente"]', out)
        self.assertIn('FIRMA [sotto "Il Collaboratore"]', out)
        for etichetta in ("sottoscritto/a", "nato/a a", "C.F.", "P.IVA", "residente in", "Luogo e data"):
            self.assertIn(etichetta, out, f"campo non trovato: {etichetta}")
        self.assertNotIn("ATTENZIONE tocca", out)         # le firme non toccano altro testo


class Compila(Base):
    def test_compila_firma_e_non_tocca_l_originale(self):
        fixture.crea_contratto(self.p("c.pdf"))
        fixture.crea_foto_firma(self.p("foto.jpg"))
        lancia("pulisci_firma.py", self.p("foto.jpg"), self.p("firma.png"))
        prima = sha(self.p("c.pdf"))
        piano = {"firma_png": self.p("firma.png"),
                 "testi": [{"pagina": 1, "x": 160, "y": 116, "testo": "Giulia Ferri", "size": 10}],
                 "firme": [{"pagina": 1, "rect": [336, 351, 483, 374]}]}
        scrivi_json(self.p("piano.json"), piano)
        r = lancia("compila_pdf.py", self.p("c.pdf"), self.p("piano.json"),
                   self.p("c - firmato.pdf"), self.p("anteprime"))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(sha(self.p("c.pdf")), prima)     # originale intatto
        out = fitz.open(self.p("c - firmato.pdf"))
        self.assertIn("Giulia Ferri", out[0].get_text())
        self.assertEqual(len(out[0].get_images()), 1)     # la firma e' dentro
        self.assertTrue(os.path.exists(self.p(os.path.join("anteprime", "pagina_1.png"))))

    def test_rifiuta_di_sovrascrivere_l_originale(self):
        fixture.crea_contratto(self.p("c.pdf"))
        scrivi_json(self.p("piano.json"), {})
        r = lancia("compila_pdf.py", self.p("c.pdf"), self.p("piano.json"), self.p("c.pdf"), self.p("a"))
        self.assertNotEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
