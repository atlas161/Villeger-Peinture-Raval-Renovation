# Panneau de chantier VPRR (80 × 60 cm, paysage et portrait)

À poser sur les chantiers terminés : « Chantier réalisé par VPRR », téléphone en très gros, QR code devis.

Deux versions, au choix (easyflyer, « Panneau immobilier simple ») — **fichier à envoyer à l'imprimeur** :

- paysage 80 × 60 cm : `panneau-chantier-vprr-paysage-impression.pdf` (fichier 802 × 602 mm) ;
- portrait 60 × 80 cm : `panneau-chantier-vprr-portrait-impression.pdf` (fichier 602 × 802 mm).

| | |
|---|---|
| Format fini | 800 × 600 mm (paysage) ou 600 × 800 mm (portrait) |
| Fond perdu | 1 mm de chaque côté (gabarit easyflyer : `gabarit-easyflyer-80x60.pdf`) |
| Zone de sécurité | 5 mm dans la coupe ; coins (œillets Ø 22 mm centrés à 30 mm du bord) laissés vides |
| Qualité | 100 % vectoriel (logo, textes, icône, QR), polices incorporées |
| Couleurs | RVB (l'imprimeur convertit en CMJN) |

- Haut (pierre) : « Chantier réalisé par », logo, « Rénovation extérieure & intérieure », liste des services.
- Bas (bande encre) : « Devis gratuit · réponse sous 48 h », **05 45 91 22 70** (chiffres de 7 à 8 cm, lisibles de loin),
  vprr.fr et la zone.
- QR code « Scannez-moi » vers `https://vprr.fr/contact.html`, encadré par une arche de pierres (écho à la porte du logo).

Les fichiers `…-guides.pdf` / `apercu-*-guides.png` montrent coupe (rouge), sécurité (bleu) et œillets : **ne pas les imprimer**.
`apercu-paysage.png` / `apercu-portrait.png` : aperçus au format fini.

## Modifier le panneau

1. Éditer `panneau-chantier-paysage.html` et/ou `panneau-chantier-portrait.html` (ouvrir avec `?guides` dans Chrome pour voir les repères).
2. QR code : `python docs/carte-visite/qr.py "<url>" docs/panneau-chantier/qr-contact.svg`.
3. `python docs/panneau-chantier/build.py` (Chrome + PyMuPDF) régénère les PDF et les aperçus des deux formats.
