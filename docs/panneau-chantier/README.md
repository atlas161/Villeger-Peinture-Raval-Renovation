# Panneau de chantier VPRR (80 × 60 cm, paysage)

À poser sur les chantiers terminés : « Chantier réalisé par VPRR », téléphone en très gros, QR code devis.

**Fichier à envoyer à l'imprimeur (easyflyer, « Panneau immobilier simple » 80 × 60) : `panneau-chantier-vprr-impression.pdf`.**

| | |
|---|---|
| Format fini | 800 × 600 mm, paysage |
| Fond perdu | 1 mm de chaque côté → fichier de 802 × 602 mm (gabarit easyflyer : `gabarit-easyflyer-80x60.pdf`) |
| Zone de sécurité | 5 mm dans la coupe ; coins (œillets Ø 22 mm centrés à 30 mm du bord) laissés vides |
| Qualité | 100 % vectoriel (logo, textes, icône, QR), polices incorporées |
| Couleurs | RVB (l'imprimeur convertit en CMJN) |

- Haut (pierre) : « Chantier réalisé par », logo, « Rénovation extérieure & intérieure », liste des services.
- Bas (bande encre) : « Devis gratuit · réponse sous 48 h », **05 45 91 22 70** (chiffres de 8 cm, lisibles de loin),
  vprr.fr et la zone.
- QR code « Scannez-moi » vers `https://vprr.fr/contact.html`, encadré par une arche de pierres (écho à la porte du logo).

`panneau-chantier-vprr-guides.pdf` / `apercu-guides.png` montrent coupe (rouge), sécurité (bleu) et œillets : **ne pas les imprimer**.
`apercu.png` : aperçu au format fini.

## Modifier le panneau

1. Éditer `panneau-chantier.html` (ouvrir avec `?guides` dans Chrome pour voir les repères).
2. QR code : `python docs/carte-visite/qr.py "<url>" docs/panneau-chantier/qr-contact.svg`.
3. `python docs/panneau-chantier/build.py` (Chrome + PyMuPDF) régénère les PDF et les aperçus.
