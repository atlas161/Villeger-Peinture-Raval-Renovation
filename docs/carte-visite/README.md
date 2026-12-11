# Carte de visite VPRR (recto verso)

**Fichier à envoyer à l'imprimeur : `carte-visite-vprr-impression.pdf`** (page 1 = recto, page 2 = verso).

| | |
|---|---|
| Format fini | 85 × 55 mm (standard français) |
| Fond perdu | 3 mm de chaque côté → fichier de 91 × 61 mm |
| Zone de sécurité | tout le texte est à 5 mm minimum du trait de coupe |
| Qualité | 100 % vectoriel (logo, textes, icônes, QR) — net à toute résolution, polices incorporées |
| Couleurs | RVB (les imprimeurs en ligne convertissent en CMJN) |

- **Recto** : fond pierre, arche en pierres ton sur ton (écho à la porte du logo), logo, « Rénovation extérieure & intérieure — Angoulême · Charente (16) ».
- **Verso** : fond encre, Stéphane Villéger — Gérant, téléphone, site, email, adresse, QR code « Devis gratuit » vers
  `https://vprr.fr/contact.html`, liste des services.

Commande conseillée : papier 350 g ou plus, pelliculage mat (soft touch si possible), sans coins arrondis.
Si l'imprimeur demande des traits de coupe : cocher l'option chez lui, ne pas les ajouter au fichier.

`carte-visite-vprr-guides.pdf` montre le trait de coupe (rouge) et la zone de sécurité (bleu) : **ne pas l'imprimer**.
`apercu-recto.png` et `apercu-verso.png` : aperçus au format fini (600 dpi), pour montrer la carte.

## Modifier la carte

1. Éditer `carte-visite.html` (ouvrir avec `?guides` dans Chrome pour voir les repères).
2. QR code : `python docs/carte-visite/qr.py "<url>" docs/carte-visite/qr-contact.svg` (encodeur sans dépendance, 42 caractères max).
3. `python docs/carte-visite/build.py` (Chrome + PyMuPDF) régénère les PDF et les aperçus.
