"""Génère le panneau de chantier : PDF imprimeur (vectoriel, fond perdu) + aperçus PNG.

    python docs/panneau-chantier/build.py

- panneau-chantier-vprr-impression.pdf : 1 page 802 x 602 mm (80 x 60 cm + fond perdu 1 mm), sans repère.
- panneau-chantier-vprr-guides.pdf     : idem avec coupe (rouge), zone de sécurité (bleu) et œillets.
- apercu.png / apercu-guides.png       : rendu rogné au format fini 800 x 600 mm.
"""
import pathlib
import subprocess

import fitz  # PyMuPDF

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'panneau-chantier.html'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
MM = 72 / 25.4


def print_pdf(url, out):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=4000', f'--print-to-pdf={out}', url],
                   check=True, capture_output=True)
    print('PDF :', out.name)


url = SRC.as_uri()
for suffix, name in (('', 'impression'), ('?guides', 'guides')):
    pdf = HERE / f'panneau-chantier-vprr-{name}.pdf'
    print_pdf(url + suffix, pdf)
    doc = fitz.open(pdf)
    assert doc.page_count == 1, f'{doc.page_count} pages au lieu de 1'
    page = doc[0]
    w, h = page.rect.width / MM, page.rect.height / MM
    assert abs(w - 802) < 1 and abs(h - 602) < 1, f'format inattendu {w:.1f} x {h:.1f} mm'
    png = 'apercu.png' if name == 'impression' else 'apercu-guides.png'
    page.get_pixmap(dpi=60, clip=fitz.Rect(MM, MM, 801 * MM, 601 * MM)).save(HERE / png)
    print(f'Aperçu : {png} ({w:.1f} x {h:.1f} mm)')
