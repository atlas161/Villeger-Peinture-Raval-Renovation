"""Génère les panneaux de chantier : PDF imprimeur (vectoriel, fond perdu) + aperçus PNG.

    python docs/panneau-chantier/build.py

Pour chaque format (paysage 80 x 60 cm, portrait 60 x 80 cm) :
- panneau-chantier-vprr-<format>-impression.pdf : 1 page, format fini + fond perdu 1 mm, sans repère.
- panneau-chantier-vprr-<format>-guides.pdf     : idem avec coupe (rouge), zone de sécurité (bleu) et œillets.
- apercu-<format>.png / apercu-<format>-guides.png : rendu rogné au format fini.
"""
import pathlib
import subprocess

import fitz  # PyMuPDF

HERE = pathlib.Path(__file__).resolve().parent
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
MM = 72 / 25.4
FORMATS = {'paysage': (802, 602), 'portrait': (602, 802)}  # taille du fichier en mm (fond perdu compris)


def print_pdf(url, out):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=4000', f'--print-to-pdf={out}', url],
                   check=True, capture_output=True)
    print('PDF :', out.name)


for fmt, (W, H) in FORMATS.items():
    url = (HERE / f'panneau-chantier-{fmt}.html').as_uri()
    for suffix, kind in (('', 'impression'), ('?guides', 'guides')):
        pdf = HERE / f'panneau-chantier-vprr-{fmt}-{kind}.pdf'
        print_pdf(url + suffix, pdf)
        doc = fitz.open(pdf)
        assert doc.page_count == 1, f'{pdf.name} : {doc.page_count} pages au lieu de 1'
        page = doc[0]
        w, h = page.rect.width / MM, page.rect.height / MM
        assert abs(w - W) < 1 and abs(h - H) < 1, f'{pdf.name} : format inattendu {w:.1f} x {h:.1f} mm'
        png = f'apercu-{fmt}.png' if kind == 'impression' else f'apercu-{fmt}-guides.png'
        page.get_pixmap(dpi=60, clip=fitz.Rect(MM, MM, (W - 1) * MM, (H - 1) * MM)).save(HERE / png)
        print(f'Aperçu : {png} ({w:.1f} x {h:.1f} mm)')
