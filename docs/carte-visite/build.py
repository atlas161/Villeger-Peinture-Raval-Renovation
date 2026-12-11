"""Génère la carte de visite : PDF imprimeur (vectoriel, fond perdu) + aperçus PNG.

    python docs/carte-visite/build.py

- carte-visite-vprr-impression.pdf : 2 pages 91 x 61 mm (recto, verso), fond perdu 3 mm, sans trait de coupe.
- carte-visite-vprr-guides.pdf     : idem avec le trait de coupe (rouge) et la zone de sécurité (bleu).
- apercu-recto.png / apercu-verso.png : rendu 600 dpi, rogné au format fini 85 x 55 mm.
"""
import pathlib
import subprocess

import fitz  # PyMuPDF

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'carte-visite.html'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
MM = 72 / 25.4


def print_pdf(url, out):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=4000', f'--print-to-pdf={out}', url],
                   check=True, capture_output=True)
    print('PDF :', out.name)


url = SRC.as_uri()
pdf = HERE / 'carte-visite-vprr-impression.pdf'
print_pdf(url, pdf)
print_pdf(url + '?guides', HERE / 'carte-visite-vprr-guides.pdf')

doc = fitz.open(pdf)
assert doc.page_count == 2, f'{doc.page_count} pages au lieu de 2'
for page, name in zip(doc, ('recto', 'verso')):
    w, h = page.rect.width / MM, page.rect.height / MM
    assert abs(w - 91) < .3 and abs(h - 61) < .3, f'format inattendu {w:.1f} x {h:.1f} mm'
    clip = fitz.Rect(3 * MM, 3 * MM, 88 * MM, 58 * MM)
    page.get_pixmap(dpi=600, clip=clip).save(HERE / f'apercu-{name}.png')
    print(f'Aperçu : apercu-{name}.png ({w:.1f} x {h:.1f} mm)')
