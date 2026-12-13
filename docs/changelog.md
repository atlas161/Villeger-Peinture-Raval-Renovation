# Journal des changements du site (changelog)

Historique **daté et par commit** de tout ce qui a été modifié sur vprr.fr, du plus récent au plus ancien.
Pour annuler une étape précise : `git revert <hash>` (chaque ligne = un commit indépendant, déployé et vérifié
sur vprr.fr avant de passer au suivant). Le détail des audits est dans les fichiers cités ; l'architecture actuelle
est décrite dans [`seo/architecture.md`](./seo/architecture.md).

## 2026-12-13 — Panneau de chantier 80 × 60 cm, paysage et portrait (print)

- [`panneau-chantier/`](./panneau-chantier/) : panneau paysage « Chantier réalisé par VPRR » sur le gabarit easyflyer « Panneau immobilier simple » (802 × 602 mm, fond perdu 1 mm, coins libres pour les œillets). Logo, services, téléphone en chiffres de 8 cm, QR code devis vers `contact.html` dans une arche de pierres. PDF vectoriel prêt pour l'imprimeur + aperçus. Rien n'est publié sur le site.
- Version **portrait** 60 × 80 cm (`panneau-chantier-portrait.html`, composition centrée, arche posée sur la bande) ; fichiers renommés `…-paysage-…` / `…-portrait-…`.

## 2026-12-11 — Carte de visite recto verso (print)

- [`carte-visite/`](./carte-visite/) : carte 85 × 55 mm + fond perdu 3 mm, zone de sécurité 5 mm, PDF vectoriel prêt pour l'imprimeur (`carte-visite-vprr-impression.pdf`), aperçus PNG et PDF avec repères. Recto pierre + arche de pierres + logo ; verso encre avec coordonnées et QR code « Devis gratuit » vers `contact.html` (encodeur `qr.py` sans dépendance, vérifié). Rien n'est publié sur le site.
- Icônes du verso : police Font Awesome remplacée par des SVG (rond + picto centré géométriquement) — les glyphes de la police étaient décalés vers le haut et le bas des ronds rogné.

## 2026-11-17 — Kit « demande d'avis » en fin de chantier (email + SMS)

- [`avis-clients/`](./avis-clients/) : email HTML mis en page (logo, boutons Google + PagesJaunes, compatible Gmail/Outlook, testé 375 / 600 px), 3 objets, relance, 3 SMS (≤ 2 SMS chacun, sans emoji ni caractère hors GSM) et mode d'emploi pour Stéphane (modèle Gmail).
- Signature email `avis-clients/signature-email.html` (direction artistique du site, lien d'avis Google discret) + mode d'emploi Gmail/Outlook.
- Signature refaite en version « carte » (icônes `media/email/icon-*.png`, bandeau marron) ; signature et email passés en **angles droits 2 px** comme le site (boutons et cadres étaient arrondis).
- Signature « aplatie » (un seul tableau, une ligne par info, sans `<div>` ni tableau imbriqué) : l'éditeur de signature de Gmail mettait chaque icône au-dessus de son texte et remplaçait « vprr.fr » par l'URL complète.
- Puis signature passée en **image** (`media/email/signature-vprr.png`, polices Barlow / Barlow Condensed du site, carte blanche + filet brun en haut, angles droits), source `avis-clients/signature-source.html` ; liens téléphone et avis Google en texte sous l'image.
- Nouveau fichier public `media/email/vprr-logo-email.png` (logo PNG 480 px : les messageries n'affichent pas le SVG) — **appelé par l'email, ne pas supprimer ni renommer**.

## 2026-11-17 — Accueil : liste des services du JSON-LD à jour

- `hasOfferCatalog` de l'accueil : les 7 services réels avec leur URL (au lieu de 4 dont « Isolation thermique », ambigu vis-à-vis de l'ITE, et « Peinture intérieure »).

## 2026-11-17 — Deux nouvelles pages de service : étanchéité balcon & terrasse, rénovation intérieure

- **`etancheite-balcon-terrasse-angouleme.html`** : vraies photos avant/après de balcons (en-tête + bloc réalisation), problèmes (infiltrations en dessous, béton qui éclate, carrelage, coulures), méthode (diagnostic, reprise du support, revêtement continu, relevés), facteurs de prix, FAQ (6) dont prix, carrelage, copropriété. Visuel de partage `og-etancheite`.
- **`renovation-interieure-angouleme.html`** : plâtrerie et cloisons, peinture intérieure, sols, lien vers l'isolation ; uniquement les métiers décrits sur le site (pas d'électricité ni de plomberie annoncées). L'article de blog « rénovation intérieure » y renvoie (`service: renovation`) et y apparaît en « Nos guides ».
- Déclarées partout : `content/shared/services.json`, `content/tarifs.json` (fourchettes ajoutées dans `seo/decisions.md`, **à faire valider**), menu (7 services), pied de page, 2 cartes sur l'accueil (grille 3 + 2 + 2), formulaire de contact (`?service=etancheite`), Pages CMS, sitemap, redirections, `scripts/lib/articles.js`. Réalisations : les chantiers de balcon renvoient vers la nouvelle page ; la page peinture extérieure y renvoie (FAQ, encadré).
- Vérifié 375 / 768 / 1440 px (pas de débordement), pré-sélection du formulaire, 64 tests.

## 2026-11-17 — Maillage interne : guides sur les pages de service, fil d'Ariane, liens de l'accueil, lastmod fiables

- **Section « Nos guides »** (`#guides`, après la FAQ) sur chaque page de service et page ville : jusqu'à 6 articles du même service (champ `service` des articles), cartes du composant « Autres services », 3 visibles sur téléphone + « Voir les autres guides ». Ravalement : 6 guides (pages Angoulême, Cognac, La Couronne, Barbezieux) ; peinture 3 ; nettoyage de façade 2 ; toiture 1 ; isolation : aucune (pas d'article).
  Lecture des articles mutualisée dans `scripts/lib/articles.js` (`parseFrontmatter`, `SERVICE_LINKS`, `listArticles`), utilisée par `build-blog.js` et `build-pages.js` ; `npm run build:blog` régénère aussi les pages de service.
- **Fil d'Ariane visible** sur les pages de service et ville (Accueil › Ravalement de façade › Cognac), même composant que le blog : CSS déplacée de `blog-article.css` vers `src/css/styles/27-fil-ariane.css`. Libellés `breadcrumbName` harmonisés (« Ravalement de façade à Angoulême »…).
- **Accueil** : ligne « Ravalement de façade : Angoulême, Cognac, La Couronne, Barbezieux » sous les communes de la section zone (visible aussi sur téléphone).
- **Sitemap** : `scripts/update-lastmod.js` (lancé par `npm run build:blog`) date chaque URL de sa dernière vraie modification (fichier modifié → aujourd'hui, sinon dernier commit git) ; inactif sans historique git complet (Netlify). Plus besoin d'annuler le « bruit » de lastmod à la main.
- Vérifié 375 / 768 / 1440 px (pas de débordement ; guides 3 / 2 / 1 colonnes), 62 tests.

## 2026-11-17 — Article « Ravalement en copropriété »

- Nouvel article `blog/ravalement-copropriete.html` : parties communes / privatives, vote à la majorité de l'article 24, mise en concurrence, recours (2 mois), répartition par tantièmes (non récupérable sur le locataire), fonds de travaux et PPPT, aides versées au syndicat (Cognac, La Couronne), déroulement du chantier, FAQ. Liens vers ravalement, nettoyage de façade et 3 articles du cluster (lien retour depuis l'article « 10 ans »). Couverture : résidence du chantier de nettoyage de façade. Vérifié 375 / 768 / 1440 px, 62 tests.
- Tous les sujets d'articles du plan SEO sont publiés (7 articles ravalement).

## 2026-11-17 — Page ville Barbezieux-Saint-Hilaire, PSMV d'Angoulême, aides complétées

- **Nouvelle page** `ravalement-facade-barbezieux.html` : Opération Façades (30 % HT, 3 000 € par façade ; menuiseries 1 000 € ; devanture 1 500 €, cumulables — source : site de la mairie), site patrimonial remarquable et ABF, permanence mensuelle du Pôle Habitat avec l'architecte conseil du CAUE, bâti local, FAQ (6 questions). Liée depuis la page ravalement (automatique), la zone, le sitemap, `llms.txt`, redirection Netlify. Test anti-duplication OK (62 tests).
- **Angoulême** : le centre-ville est couvert par un PSMV (arrêté du 3 décembre 2019, tient lieu de PLU, instruction par la Ville — source : angouleme.fr) → carte « Secteurs protégés » de la page ravalement et article « déclaration préalable ».
- **Article « aides »** : Barbezieux (tableau) et ORT de Cognac étendue à Châteauneuf, Jarnac, Segonzac (règlement d'aide de Châteauneuf, 2020).
- **Pas de page pour Ruelle-sur-Touvre ni Gond-Pontouvre** : aucune aide ni particularité locale vérifiable trouvée ; une page sans contenu propre serait une page satellite. À créer quand un chantier y sera documenté.

## 2026-11-17 — Article « Fissures de façade : lesquelles sont graves ? »

- Nouvel article `blog/fissures-facade-gravite.html` : tableau microfissure / fissure / lézarde, lecture des formes, sols argileux en Charente (Géorisques, catastrophe naturelle et délai de déclaration), méthode de surveillance, quand appeler un expert (garantie décennale), réparations lors du ravalement, FAQ. Liens vers ravalement, pages ville et enduit à la chaux (lien retour depuis l'article « 10 ans »). Couverture : gros plan du mur avant ravalement (`fissures_facade*.webp`). Vérifié 375 / 768 / 1440 px, 61 tests.
- Le cluster ravalement prévu au plan est complet (6 articles).

## 2026-11-17 — Article « Enduit à la chaux sur un mur en pierre »

- Nouvel article `blog/enduit-chaux-mur-pierre.html` : pourquoi pas de ciment sur un mur ancien, tableau des chaux (aérienne, NHL 2 / 3,5 / 5), pierre de taille apparente ou moellons enduits, enduit 3 couches, rejointoiement, prix (fourchettes de `seo/decisions.md`), FAQ. Liens vers ravalement, hydrogommage, aides et couleur (lien retour ajouté depuis l'article « couleur »). Couverture : photo d'hydrogommage existante ; aperçu de partage : `og-ravalement`. Vérifié 375 / 768 / 1440 px, 61 tests.

## 2026-11-17 — Images de partage « avant / après » (aperçu des liens)

- **Avant** : l'aperçu d'un lien partagé (SMS, WhatsApp, Messenger, Facebook) montrait `data/hero.webp` (800 × 381, recadré au hasard) ; la page nettoyage de façade pointait vers `media/og-nettoyage-facade.webp`, **qui n'existait pas** (aperçu vide).
- **Après** : 5 visuels JPEG 1200 × 630 dans `media/og/`, générés par `scripts/make-og-images.py` (Pillow, police Bahnschrift) à partir des vraies photos : moitié AVANT / moitié APRÈS, poignée comme le curseur du site, bandeau aux couleurs du logo (prestation, nom, téléphone). `og-vprr` (accueil, pages écrites à la main, blog, isolation), `og-ravalement` (ravalement + pages ville + articles ravalement), `og-nettoyage-facade`, `og-toiture`, `og-peinture` (balcon). Les articles prennent le visuel de leur service (`service` du frontmatter), sinon leur couverture.
- Balises `og:image:width/height/type/alt` ajoutées au gabarit des pages de service et aux pages écrites à la main ; le build ajoute `?v=<empreinte>`. Nouveau test : chaque `og:image` existe (61 tests).
- Les applis gardent l'ancien aperçu en cache quelque temps : pour Facebook/Messenger, « Récupérer à nouveau » dans l'outil de débogage de partage de Meta.

## 2026-11-17 — Article « Couleur de façade en Charente »

- Nouvel article `blog/couleur-facade-charente.html` (`service: peinture`) : déclaration de la teinte (références fabricant/RAL/NCS), PLU, nuancier de l'ABF en secteur protégé (Cognac, Barbezieux), palette charentaise, méthode en 6 points (échantillons de 1 m², exposition, teintes foncées), erreurs qui font refuser un dossier, FAQ. Liens vers peinture extérieure, ravalement et l'article « déclaration préalable » (lien retour ajouté). Couverture `couleur_facade*.webp`. Vérifié 375 / 768 / 1440 px, 60 tests.

## 2026-11-17 — Article « Ravalement tous les 10 ans : est-ce obligatoire ? »

- Nouvel article `blog/ravalement-obligatoire-10-ans.html` : obligation limitée aux communes où elle est applicable et à l'injonction du maire, procédure (injonction, arrêté, exécution d'office), responsabilité du propriétaire, copropriété, isolation imposée lors d'un gros ravalement (et ses exceptions), signes qu'il est temps d'agir. Lié à la page ravalement, au nettoyage de façade et aux deux autres articles du cluster (lien ajouté depuis l'article « déclaration préalable »). Couverture `ravalement_obligatoire*.webp`.
- Pas de numéro d'article de loi cité : la recodification de 2021 rend les sources en ligne contradictoires. Vérifié 375 / 768 / 1440 px, 60 tests.

## 2026-11-17 — Fiche Google dans le JSON-LD, article « Déclaration préalable de ravalement »

- **JSON-LD entreprise** (accueil, zone, 7 pages générées) : `hasMap` = fiche Google (`maps.google.com/?cid=16095221991810025878`, retrouvé depuis le lien `g.page`) ; `sameAs` = Instagram, fiche Google, PagesJaunes officielle `63546590` (le lien d'avis `g.page/…/review` retiré : ce n'est pas un profil).
- **Article** `blog/declaration-prealable-ravalement-facade.html` : quand déclarer (tableau), secteurs protégés (Atlas des patrimoines, Angoulême, Cognac), pièces du Cerfa 13703, délais 1 / 2 mois, rôle de l'ABF, affichage, échafaudage, infraction ; lié aux pages ravalement, ville et à l'article sur les aides (et réciproquement). Couverture `declaration_ravalement*.webp`. Vérifié 375 / 768 / 1440 px, 60 tests.
- **Constat (action client)** : la fiche Google s'appelle « VPRR Rénovation » alors que le site, le JSON-LD et PagesJaunes disent « Villéger Peinture Raval Rénovation » → nom à harmoniser (voir `seo/blockers.md` §7).

## 2026-11-17 — Article « Aides au ravalement de façade en Charente »

- Nouvel article `blog/aides-ravalement-facade-charente.html` (`content/blog/2026-11-17-aides-ravalement-facade-charente.md`) : MaPrimeRénov' (non), aides de Cognac et de La Couronne (tableaux tirés des règlements), Anah, label de la Fondation du patrimoine, TVA à 10 %, 5 erreurs qui font perdre une aide, FAQ. Lié aux deux pages ville et à la page ravalement (encadré `service: ravalement`) ; les pages ville y renvoient (encadré `note`).
- Couverture : `assets/img/blog/aides_ravalement*.webp` (photo du chantier de ravalement, 4 tailles). Vérifié à 375 px (tableaux défilants dans leur cadre, pas de débordement) et 1440 px. 60 tests.
- **À revoir chaque année** (janvier) : montants et dates des aides, prolongation du dispositif de La Couronne.

## 2026-11-17 — Un seul menu sur tout le site (blog compris)

- **Bug** : le blog avait son propre menu, copié à la main dans `scripts/template-article.html` et `blog/index.html` (libellé « Zone d'intervention » au lieu de « Où ? », attributs `data-nav` inutilisés) et des surcharges dans `assets/css/blog.css` (fond, logo, burger).
- **Correctif** : `scripts/sync-header.js` génère aussi le menu du blog (option `base: '../'` pour les liens) ; surcharges de `blog.css` supprimées (dont une règle `.blog-page body.nav-open` qui ne s'appliquait jamais). Le script n'accumule plus d'indentation à chaque passage.
- **Test** : le header de chaque page écrite à la main et de chaque article doit être identique au gabarit (60 tests). Vérifié à 1440 / 768 / 375 px : mêmes hauteurs, liens, logo et burger que les pages de service.
- Reste différent sur le blog : le **pied de page** (dégradé brun, `blog.css`) — choix d'origine, à aligner si souhaité.

## 2026-11-17 — Pages ville : ravalement à Cognac et à La Couronne (non commité)

- **Nouvelles pages** `ravalement-facade-cognac.html` et `ravalement-facade-la-couronne.html`, générées depuis `content/pages/<slug>/` (`kind: "ville"`). Contenu propre à chaque commune : aide municipale (Cognac : 25 % HT, plafond 5 000 €, dossier avant le 28 février, site patrimonial remarquable ; La Couronne : 30 % HT, plafond 3 000 €, jusqu'à déc. 2026, abords de l'abbaye), bâti local (« torula » des chais à Cognac, pierre et pavillons à La Couronne), facteurs de prix et FAQ locale (6 questions, JSON-LD dérivé).
- **Générateur** : sections `problem`, `solution`, `zone`, `others` devenues optionnelles ; étapes de `solution` optionnelles ; nouvelle section `note` (encadré, même composant que l'encadré ITE) ; fil d'Ariane JSON-LD à 3 niveaux (`meta.parent`) ; liens du bas personnalisables (`meta.related`). Les 5 pages de service existantes sont régénérées à l'identique (seule la page ravalement gagne la ligne « Pages par commune »).
- **Maillage** : page ravalement (section zone), `zone-desservie-charente.html` (communes + paragraphe ravalement), sitemap, `llms.txt`. Pages CMS : groupe « Pages par commune ».
- **Tests** : 59 (nouveau test anti-duplication des pages ville). Rendu vérifié à 1440 / 768 / 375 px, sans débordement. **Pas encore de photo de chantier local** : l'en-tête affiche une icône.

## 2026-11-17 — SEO : blog dé-cannibalisé, page ravalement « démarches & aides » (non commité)

- **Blog** : les 5 guides qui visaient « service + Angoulême » (ravalement, peinture, démoussage, hydrogommage, chantier type) passent en intention *information* (H1, `seoTitle`, `metaDescription` sans « à Angoulême ») ; URLs inchangées. La requête locale est laissée aux pages de service.
- **Lien vers le service** : nouveau champ frontmatter `service` (Pages CMS : « Page de service associée ») ; `scripts/build-blog.js` insère un encadré `.article-service-callout` après le chapeau et corrige le lien du bas (les articles hydrogommage pointaient vers le ravalement au lieu du nettoyage de façade). Ancre : « ravalement de façade à Angoulême », etc.
- **Page ravalement** : « Coûts de chauffage élevés » → « Salissures et mousses » ; « Peinture façade isolation active » → « Enduits à la chaux sur pierre » ; nouvelle section optionnelle `rules` (« Démarches & aides », `#demarches`, après les tarifs) : déclaration préalable, ABF/secteurs protégés, couleurs du PLU, aides de Cognac et La Couronne. Même grille que « Pourquoi nous choisir », 2 cartes + « Voir plus » sur téléphone (`data-m-limit`). Champ CMS « 10 bis ».
- Vérifié : 56/56 tests ; 1440 px (3 colonnes), 768 (2), 375 (1, 2 cartes visibles), pas de débordement ; page ravalement téléphone ≈ 13 880 px.

## 2026-11-07 — Photos du ravalement (maison) et kit réseaux sociaux

- **Site** : les photos de ravalement (stock) sont remplacées par un vrai chantier (maison, avant/après aligné, plaque floutée) : `media/services/ravalement_facade/ravalement_{avant,apres}-*w.webp` (page ravalement, accueil, Réalisations) ; second angle (côté cour) ajouté aux Réalisations (`ravalement2_*`). Textes alternatifs et « Fiche chantier » de la page ravalement mis à jour (plus « exemple »).
- **Réseaux sociaux** : carrousels Instagram ravalement (5 images) et balcon (4 images), publication Google ravalement, textes Google / Solocal / Instagram et mail à Stéphane : [`social/README.md`](./social/README.md), [`social/envoi-stephane/`](./social/envoi-stephane/).

## 2026-11-08 — Images versionnées (plus d'ancienne photo en cache)

- **Bug** : la photo de ravalement remplacée le 2026-11-07 restait l'ancienne sur l'accueil pour les visiteurs déjà venus (images de `/media/` en cache 30 jours sous le même nom). La prod servait bien la nouvelle.
- **Correctif durable** : `scripts/build-site.js` ajoute `?v=<empreinte md5>` à toute image (`media/`, `assets/img/`, `data/`) référencée dans les pages de `dist/` ; le fichier source n'est pas touché. Nouveau test dans `tests/site-invariants.test.js` (56 tests).

 (2026-09-30)

| Mesure | Valeur |
|---|---|
| Lighthouse mobile (prod, 2026-09-29) | Perf **99** · Accessibilité **100** · Bonnes pratiques **100** · SEO **100** (avant : 61 / 95 / 77 / 100) |
| Poids de la page d'accueil (mobile) | ≈ 550 Ko avant le 2026-09-30 (la vidéo du hero se lance désormais aussi sur téléphone) |
| Hauteur page ravalement, téléphone 375 px | **16 133 px** (avant : 23 851) · tablette 768 px : 12 957 (avant 17 659) · desktop : 13 934 (inchangé) |
| Hauteur accueil, téléphone | **12 176 px** (avant : 13 486) · desktop : 9 864 (inchangé) |
| Tests automatiques | 20 / 20 (`npm test`) |
| Dépendances npm | **0** |
| Pages de service | 5, générées depuis `content/pages/` |

## 2026-11-04 — Direction artistique « Chantier » sur tout le site (non commité, en attente de validation)

- **Pourquoi** : la 1re refonte (or miel étranger au logo, fonds crème sur crème) a été jugée laide. Trois propositions comparées dans
  [`design/propositions-direction-artistique.html`](./design/propositions-direction-artistique.html) ; le client a choisi **B · Chantier**. Logo inchangé.
- **Palette = logo uniquement** : encre `#261E16`, brun `#673A12`, bronze `#9F814F`, sable `#C9B99F` + pierre neutre `#ECE8E1` (fond de page) ; plus aucun jaune/orange.
- **Polices** : Barlow Condensed (titres, **majuscules** h1-h3 ; titres d'articles de blog en casse normale) + Barlow (texte), hébergées dans `assets/fonts/` (`fonts.css`) ; Inter supprimée. Repli métriques ajusté (`01-fonts-fallback.css`) contre le CLS.
- **Formes** : tous les rayons (`--radius-*`, y compris `--radius-pill`) passent à 2 px : angles droits sur tout le site. Cartes à filet brun.
- **Tokens** : `--color-bg`, `--color-surface-alt`, `--color-border*`, `--brand-accent*` recalés sur le logo ; nouveaux `--color-sand`, `--color-sand-border`, `--color-ink`, `--color-ink-soft`, `--font-head`.
- **Accueil** (`26-accueil-direction.css`, modificateurs `.section--white/sand/dark/ink`) : hero à très gros titre, barre de preuves (4,1/5 · 15 ans · 10 ans · 48 h) à cheval sur le hero, rythme pierre / brun / blanc / encre, textes d'accroche réécrits. H1 et mots-clés SEO inchangés.
- Tests 55/55, build OK. Vérifié : accueil à 375 et 1440 px, page ravalement à 1440 px. **À contrôler** : les autres pages à 375/768 px (titres en capitales plus larges), Lighthouse après déploiement.

## 2026-11-04 — Étanchéité de balcon : vraies photos de chantier

- 2 paires avant/après réelles (balcon, étanchéité) dans `media/services/etancheite_balcon/` (recadrées 4/3, sources client basse résolution).
- **Accueil** : la carte « Peinture extérieure » (photo générée par IA) devient « Étanchéité de balcon » (lien vers la page peinture extérieure).
- **Page peinture extérieure** : hero = paire 1, bloc « Réalisation » = paire 2 + fiche chantier balcon. **Réalisations** : carte peinture remplacée + 2ᵉ carte balcon.
- Restent des photos non réelles (IA/stock) : ravalement de façade et nettoyage de toiture (accueil, réalisations, pages).

## 2026-10-24 (suite 2) — Étanchéité extérieure + posts Google optimisés

- **Étanchéité extérieure** (balcons, terrasses) confirmée comme service par le client : question ajoutée à la FAQ de [peinture extérieure](../peinture-exterieure-charente.html) (`content/pages/peinture-exterieure-charente/page.json`, donc aussi dans le JSON-LD FAQ), mot-clé `étanchéité balcon Charente`, ligne dans `llms.txt`, `CLAUDE.md` mis à jour. Pas de nouvelle page dédiée pour l'instant.
- **Fiche Google (faite dans Chrome)** : post avant/après publié ; 3 anciens posts réécrits (étanchéité balcon, guide peinture extérieure, guide hydrogommage) avec lieu, mots-clés et bouton ; ils sont « en attente » de validation Google. Le post COVID de 5 ans reste à supprimer à la main.

## 2026-10-24 (suite) — Kit réseaux sociaux : Instagram + Google Business Profile

- Nouveau dossier [`social/`](./social/README.md) : visuels (post 4:5, carrousel de 4 slides, story 9:16, publication et photos Google) construits à partir des photos du nettoyage de façade, recalées sur un même cadrage avec curseur avant/après ; **plaques d'immatriculation floutées**. Légendes, hashtags, texte de la publication Google et points à confirmer (commune, méthode, accord du syndic) dans `social/README.md`.
- Les JPG d'origine (plaques lisibles) ne sont **pas** dans le dépôt. Rien de tout cela n'est publié sur le site (`docs/` n'est jamais publié).

## 2026-10-24 — Vraies photos avant/après pour le nettoyage de façade

- Photos de chantier (immeuble collectif, avant 23/09, après 28/09) converties en WebP 600/900/1200 px (4/3) : `media/services/nettoyage_facade/nettoyage_facade_{avant,apres}-*w.webp` (nouveaux noms, anciens `facade_*` supprimés).
- Utilisées dans l'en-tête et le bloc Avant/Après de la page nettoyage de façade (`page.json`), la carte de l'accueil et `content/realisations.json` ; textes alternatifs neutres (méthode non précisée).
- CSS `service-page.css` : quand la fiche chantier est à côté (conteneur ≥ 700 px), les photos avant/après s'empilent au lieu de deux bandes verticales qui rognaient les photos paysage (container query, valable pour toutes les pages de service).
- Photos redressées (rotation 5° avant, 4° après, recadrage 4/3).
- Vérifié : `npm test` 55/55, pas de débordement.

## 2026-10-02 (suite 4) — Plus aucun `!important` hors `.visually-hidden`

- **En-tête, burger, menu mobile** (`07-header`, `08-nav-bureau`, `09-burger`, `10-nav-mobile`) : les 25 `!important` sont retirés. Chacun était redondant (la règle gagne déjà par spécificité ou par ordre) ou masquait une règle morte : les tailles de logo de `responsive.css` (120×32 / 100×27 px) n'ont jamais été appliquées, écrasées par `07-header` — supprimées.
- **Partage du blog** : `.share-btn` utilisait `!important` pour écraser les couleurs par réseau de `blog-article.css`, elles-mêmes mortes (toutes `--brand-accent`) ; les variantes Facebook/X/LinkedIn au survol de `blog.css` n'ont jamais eu d'effet (le survol restait brun). Variantes mortes supprimées, rendu inchangé, tokens `--social-*` retirés.
- **`--font-weight-regular`** (jamais défini) → `--font-weight-normal`. Sans effet visible : le seul usage (`.submenu-meta`, desktop) est masqué (`display: none`) ; `zone.css` avait déjà un repli à 400.
- **Garde-fous** : 2 tests ajoutés à `design-tokens` — aucun `!important` hors `utilities.css`, et toute `var(--x)` utilisée doit être définie.
- **Vérification** : styles calculés comparés avant/après sur 6 pages × 375 / 800 / 1440 px × menu fermé / ouvert / refermé (54 cas) : identiques, sauf le poids de police du `.submenu-meta` masqué (500 → 400).

## 2026-10-02 (suite 3) — Tokens : couleurs d'état, réseaux, opacités, cible tactile (aucun changement visuel voulu)

- **Nouveaux tokens** (`src/css/styles/02-tokens.css`) : `--color-error*` (bloc d'erreur du formulaire, `contact.css`), `--social-facebook/x/linkedin` (partage du blog), `--touch-target` (44 px, remplace 25 occurrences), et une échelle d'opacités `--white-aNN`, `--black-aNN`, `--primary-aNN`, `--accent-aNN`, `--scrim-aNN` (voile du hero) qui remplace ~60 `rgba(...)` en dur. `#fff` → `var(--color-white)`.
- `scripts/tokenize-alpha.js` : remplace les `rgba()` par le cran d'opacité le plus proche (écart ≤ 0,05, invisible) ; idempotent.
- `15-reassurance.css` : −24 `!important` (rustines Font Awesome inutiles) ; rendu des icônes mesuré identique avant/après.
- Vérifié : `npm test` 53/53, `npm run build` OK, accueil et icônes contrôlés dans le navigateur.

## 2026-10-01 (suite 3) — Accueil raccourci, menu « Où ? », bannière cookies en une ligne, rayons et espacements tokenisés (non déployé)

- **Accueil plus court sur ordinateur/tablette** (`src/css/styles/25-accueil-compact.css`, ≥ 768 px) : hauteur desktop **8 665 → ≈ 7 070 px** (−18 %), tablette 768 px ≈ 8 770 px, téléphone ≈ 11 600 px (mobile inchangé, déjà condensé). Services : icône à gauche du titre, flèche en coin, 3 pastilles ; étapes, galerie et blog plus denses (pas d'extrait sur les cartes du blog) ; zone : 8 communes + bouton (la liste complète reste sur la page zone) ; FAQ de l'accueil : 4 questions (le test impose ≥ 4) ; chapôs de section raccourcis. Le contenu HTML des services/étapes est conservé.
- **Menu** : « Zone d'intervention » devient **« Où ? »** (`scripts/sync-header.js`, puis `npm run sync:header`). Le titre de la section et le pied de page gardent « Zone d'intervention ».
- **Bannière cookies** : pilule d'une seule ligne (« Cookies de mesure d'audience pour améliorer le site. En savoir plus » + 2 boutons) ; sur mobile, 2 lignes. Aucun changement de logique de consentement.
- **Blog** : 6 titres d'articles raccourcis (`content/blog/*.md`, le `seoTitle` et les URL ne changent pas) ; regénéré par `npm run build`.
- **Tokens : rayons et espacements** : nouveaux `--space-2xs` (2 px) et `--space-smd` (12 px) ; `scripts/tokenize-scale.js` remplace désormais aussi `border-radius` et `padding/margin/gap` en dur (12 rayons + 69 espacements convertis, par arrondi au pas le plus proche — écarts ≤ 4 px) ; 2 nouveaux tests dans `design-tokens` (rayons : traits fins ≤ 5 px tolérés ; espacements : 0, 1 px, `calc/env/clamp` tolérés).
- Vérifié : `npm test` 53/53, aucun débordement horizontal à 375 / 768 / 1440 px. Instagram (Elfsight) contrôlé : photos pertinentes, bouton brun.

## 2026-10-02 (suite 2) — Footer refait (clair) et menu vers les pages dédiées

- **Footer clair et compact** (`includes/footer.html`, `src/css/styles/13-footer.css`, classes `ft-*`) : 3 colonnes (marque + Instagram + badge décennale / services / contact avec horaires et bouton « Devis gratuit », masqué sur mobile car la barre collante existe), une ligne de navigation (Réalisations · À propos · Blog · Zone d'intervention · FAQ · Contact), une barre de mentions sur une ligne. Plus d'icônes devant les liens, doublons FAQ/Zone fusionnés, logo SVG réel, bouton rond « retour en haut ». `12-footer-base.css` et les règles de footer périmées de `blog-article.css` / `responsive.css` supprimés.
- **Menu principal → pages dédiées** (`scripts/sync-header.js`, `scripts/template-article.html`, `blog/index.html`) : Réalisations (ex-« Galerie »), Blog, Zone d'intervention, FAQ ouvrent leur page et non plus une section de l'accueil. Le lien de la page courante est marqué actif côté serveur. « Services » n'est plus un lien : il ouvre seulement le sous-menu des 5 pages de service (bureau et mobile, `40-nav-sous-menus-bureau.js`). Liens du corps corrigés : bouton « Voir nos réalisations » de l'accueil → `realisations.html`, CTA du header de `blog/index.html` → `contact.html`, JSON-LD de navigation de l'accueil → vraies pages.

## 2026-10-02 (suite) — Carte de zone : Google Maps

- **Carte Google Maps classique** sur l'accueil et la page zone (centrée sur la Charente), chargée d'emblée (sans clic), mêmes paramètres sur les deux pages. CSP `frame-src` et mentions légales mises à jour.
- **Supprimés** : Leaflet, OpenStreetMap, `data/charente.geojson`, générateurs de cartes SVG, CSS associé.

## 2026-10-02 — Bandeau avis Google et bande d'appel « devis » refaits

- **Bandeau « Laisser un avis Google »** (accueil, `contact.css`) : carte claire et discrète (badge Google, 5 étoiles, bouton en contour) pour ne pas concurrencer le CTA devis juste en dessous. Commit `cffd62e`.
- **Bande d'appel « devis »** (`src/css/styles/22-bande-devis.css`, même HTML sur toutes les pages) : carte brun profond avec halo doré, rouleau de peinture en filigrane, liseré doré, points forts en pastilles, bouton principal doré à flèche animée, bouton téléphone en contour blanc. Un seul changement CSS = rendu identique sur accueil, pages de service, À propos, Réalisations, FAQ, zone desservie et blog.

## 2026-10-01 (suite 2) — Section blog de l'accueil refaite

- **Constat** (prod, 3 formats) : 7 articles + une carte « Explorez » dans un carrousel maison (`blog-home.js`, 275 lignes + 107 lignes de CSS) qui construisait les cartes en JS depuis `blog/articles.json` (HTML statique : 1 seule carte périmée) ; flèches posées sur le texte en tablette/ordinateur, aucune flèche en mobile (7 cartes cachées) ; titres de 3 à 5 lignes, extraits coupés ; trois appels à l'action (carte, « Plus de guides à venir chaque semaine », bouton) ; cartes dupliquées en HTML, JS et CSS.
- **Refonte** : les **3 derniers articles**, en HTML statique pré-rendu par `scripts/build-blog.js` (`updateHomePage`, entre `<!-- home-articles:start/end -->`), avec le composant `.article-card` **commun avec /blog/** (déplacé de `blog-list.css` vers `src/css/styles/18-carte-article.css`, tokens `--radius-xl`/`--shadow-*`). Ordinateur : 3 colonnes ; tablette : une carte par ligne, image à gauche ; mobile : liste compacte (vignette + titre + durée). Un seul bouton « Voir tous les articles ».
- **Supprimé** : `assets/js/blog-home.js`, le carrousel (`18-blog-carrousel.css`), les cartes `.blog-preview-*` et les règles mortes de `responsive.css`. Test `content-pages` : l'accueil liste bien les 3 derniers articles.
- **Repéré, non traité** : le widget Instagram « Free Instagram Feed Widget » (Elfsight) de la galerie affiche un bandeau de marque et un grand bouton bleu hors charte.

## 2026-10-01 (suite) — Avis Google : widget Featurable

- Le carrousel d'avis maison (7 avis écrits dans `index.html`, module `95-carrousel-avis.js`) est remplacé par le **widget Featurable** (avis Google réels et à jour, `data-featurable-async`). Le script `featurable.com/assets/bundle.js` est chargé à l'approche de la section (`src/js/main/95-widget-avis.js`). Résumé 4,1 • 14 avis et bouton « Laisser un avis » conservés.
- **CSP** (`netlify.toml`) : `featurable.com` en script/connect/img, `*.googleusercontent.com` en img (photos de profil), `featurable.com` en police. Cité dans les **mentions légales**. Chargé sans consentement (comme Vimeo : pas de traceur publicitaire) — à revoir si le client préfère le conditionner au bouton « Tout accepter ».
- Ménage fait dans la foulée : ~210 lignes de CSS d'avis inutilisées supprimées de `contact.css` (contrôles, piste, cartes `.review-card*`) et la règle `.review-more` de `responsive.css`. Le CSS perso du widget se règle dans l'éditeur Featurable si besoin.

## 2026-10-01 — Gros fichiers découpés par fonction (`styles.css`, `zone.css`, `main.js`)

- **Sources dans `src/`** : `styles.css` (2 696 lignes) → 24 fichiers (`src/css/styles/01-fonts-fallback.css` … `24-etapes-accueil.css`), `zone.css` (1 115 lignes) → 10 fichiers (`src/css/zone/`), `main.js` (1 049 lignes, une seule fermeture) → 15 modules (`src/js/main/` : utilitaires, vidéo hero, cartes de service, état actif du menu, sous-menus bureau, menu mobile, défilement vers les ancres, scroll-spy, apparition au scroll, FAQ, carrousel d'avis, carte, barre mobile, année, démarrage).
- **Assemblage** par `scripts/build-bundles.js` (`npm run build:bundles`, lancé par `npm run build`) vers les mêmes URL : une requête par fichier, ordre de cascade inchangé, aucune modification des pages HTML. Test `tests/bundles.test.js` (bundles à jour, fichiers numérotés ≤ 480 lignes, `src/` non publié). `tokenize-css.js` et `tokenize-scale.js` travaillent sur `src/` puis régénèrent.
- **Aucun changement visuel** : CSS strictement identique à l'ancien (hors lignes vides et marqueurs) ; JS réorganisé en fonctions à paramètres explicites, comportement vérifié (menu burger + sous-menus + Échap, carrousel, FAQ recherche/filtres, survol bureau, scroll-spy) sans erreur console.

## 2026-10-03 (soir) — Gros ménage et nettoyage éditorial

- **Blog** : l'article « étude de cas » (clients nommés, citation) est réécrit en **chantier type** (même URL), sans témoignage ; affirmations absolues retirées ou nuancées (« 100 % naturel », « 0 pollution », « unanimes », « 90 % des façades », « garantit »…), durées de tenue harmonisées avec les pages de service (peinture 10-15 ans, nettoyage 5-10 ans avec hydrofuge), assurances décrites comme sur le reste du site (RC Pro + décennale pour les travaux qui en relèvent). Titre À propos : « Un artisan et son équipe… ».
- **CSS** : ≈ 50 règles inutilisées supprimées, repérées par la **couverture CSS de Chromium sur 22 pages × 10 largeurs** (états ouverts, FAQ, filtres, bannière cookies) croisée avec les classes citées dans le JS ; hack `*[style*="border-radius"]` retiré (plus aucun style inline concerné), keyframes orphelines (`logoGlow`, `fadeInUp` vide) retirées. Vérifié par **captures avant/après de 22 pages × 3 largeurs : identiques** (seule la 404 change, volontairement).
- **JS** : `performance.js` supprimé (observateurs vides, lazy-loading déjà natif, `fonts-loaded` inutilisé) ; la coupure des transitions en « mouvement réduit » passe en CSS et s'applique maintenant à **toutes** les pages ; `main.js` : bloc de debug de navigation et carrousel de navigation d'article (jamais chargé sur ces pages) retirés. Aucune erreur JS sur 16 pages à 375 et 1440 px.
- **Pages 404 et merci** : styles inline remplacés par `assets/css/status-pages.css` (variables du design system, boutons `.btn` — fin des boutons maison avec soulèvement et des couleurs en dur), police Inter chargée sur la 404.
- Décisions du client : on garde la voix « nous / notre équipe » ; pas de clic préalable pour Vimeo/Instagram ; avis Google : options et recommandation dans la roadmap (B2).

## 2026-10-03 (suite) — Pages CMS branché sur tout le contenu

- **Tout est éditable dans Pages CMS** ([`cms.md`](./cms.md)) : pages de service (texte, FAQ, photos avant/après), **tarifs** (`content/tarifs.json`, une seule saisie pour les 5 pages), **À propos** (dont portrait de Stéphane Villéger : la section s'affiche dès que photo + texte sont remplis), **Réalisations** (une carte avant/après par chantier : photos, catégorie, commune, durée, brouillon), textes communs (communes, services, « pourquoi nous choisir »), blog.
- **Données restructurées** : `content/pages/<slug>/page.json` (texte/photos, CMS) + `meta.json` (URL, JSON-LD, hors CMS) ; fragments HTML `realisation/tarifs/why/ite-iti` remplacés par des générateurs (`scripts/lib/service-sections.js`) ; « autres services » et liens associés dérivés de `content/shared/services.json` ; communes et cartes « pourquoi nous choisir » partagées (plus de copie ×5). `a-propos.html` / `realisations.html` : zone `cms:begin…cms:end` générée par `scripts/build-content-pages.js` (`npm run build:content`, intégré à `npm run build`).
- **Photos sans retouche** : toute photo importée (JPG/PNG/WebP, téléphone) est servie redimensionnée en WebP par **Netlify Image CDN** ; largeur/hauteur lues dans le fichier (orientation EXIF comprise) pour éviter les décalages. Les photos WebP historiques gardent leur `srcset`. Dossier d'import : `media/uploads/`.
- **UX de l'éditeur** : menu regroupé (Réalisations · Pages de service · Tarifs · À propos · Textes communs · Blog), blocs numérotés dans l'ordre de la page, la photo « avant » en premier champ, listes d'icônes en français, listes repliables avec titre, descriptions d'aide, limites de longueur Google.
- **Garde-fous** : `.pages.yml` est généré depuis `scripts/cms-config.js` (`npm run build:cms`) ; nouveau `tests/cms.test.js` (16 tests) — `.pages.yml` à jour, **chaque clé de chaque JSON déclarée** (sinon perdue à la sauvegarde), photos citées existantes, prix du bloc tarifs retrouvés dans la FAQ. Tests : 52/52.
- Effets de bord assumés : balises Open Graph / Twitter des pages de service dérivées du titre et de la description Google ; « autres services » en casse uniforme ; carte « Isolation » ajoutée ; aperçu des photos importées indisponible en local (`npm run dev`), seul Netlify les sert.

## 2026-10-03 — Cohérence : une seule bande d'appel par page, plus de doublons de CTA

Règle (voir [`design/direction-artistique.md`](./design/direction-artistique.md) §G) : **un appel en haut (hero ou en-tête) + une bande `.contact-cta` en bas de page, jamais d'autre bouton « devis »/téléphone entre les deux.**
- **Pages de service** : retrait des boutons « Demander un devis » + téléphone de la fiche réalisation, de l'encadré « Devis 100 % gratuit » (`.cta-glass`) des tarifs et du bouton de fin de FAQ ; la bande de contact passe en dernière section (après la FAQ) ; titre « Un projet **de/d'** … » corrigé (« d'isolation intérieure »).
- **Blog** : suppression du CTA italique en fin de chacun des 6 articles, du bloc « Contactez-nous » de la barre latérale, des liens « Demander un devis » du bloc `article-seo-links` (il ne garde que le lien vers le service associé) ; la carte de fin « Prêt à démarrer… notre équipe d'experts » est remplacée par la bande standard (`?service=` selon la catégorie) ; idem sur l'index du blog.
- **FAQ et Zone** : boutons de fin remplacés par la bande standard. **Accueil** : bouton « Un projet hors du commun ? » retiré. **merci.html** : « sous 24 h » → « sous 48 h ouvrées » (cohérent avec le reste du site).
- CSS mort retiré (`.cta-glass*`, `.faq-actions*`, `.svc-bottom-cta`, `.sidebar-cta`, `.article-cta` de l'article). Vérifié à 375 / 820 / 1440 px : 22 pages, exactement 2 appels (hero/en-tête + bande) sur chaque page de contenu, aucun débordement. Tests 35/35.
- **FAQ et tarifs (même jour)** : prix réalistes pour la Charente, identiques sur les 5 pages de service, la FAQ, l'accueil et les articles (tableau de référence dans [`seo/decisions.md`](./seo/decisions.md)) ; un bloc « Prix au m² » ajouté aux 4 pages de service qui n'en avaient pas ; FAQ des pages de service remplacée par des questions propres à chaque service (plus de « devis gratuits » / « Cognac, Jarnac… » recopiés cinq fois ; ajout durée, fréquence, échafaudage, épaisseur d'isolant, couleur/déclaration, TVA…) ; FAQ générale réorganisée (17 questions, tarifs, TVA, aides, services complets avec isolation) et 5 questions reprises à l'identique sur l'accueil ; JSON-LD des pages de service **dérivé de la FAQ affichée** (plus de double saisie) et corrigé sur les pages à la main ; affirmations non vérifiables retirées (« 10x moins cher », « +5 à 15 % », « 10-15 % d'économies », « garantie de tenue 10 ans », « artisan certifié ») ; cartes « Pourquoi nous choisir » dédoublonnées avec la barre de preuves. Nouveau test : le JSON-LD FAQPage reprend exactement les questions affichées (36/36).

## 2026-10-02 (nuit) — Design system : échelles typographique, d'ombres, de couches et de points de rupture

- **Tokens** (`:root` de `styles.css`, détail dans [`design/tokens.md`](./design/tokens.md)) : 13 tailles de texte `--text-2xs…7xl` (avant : 38), ombres neutres ramenées à `--shadow-sm/md/lg/xl` (avant : 45 variantes), 10 couches `--z-*` (avant : 12 valeurs jusqu'à 9999), points de rupture alignés par paires (767/768, 639/640, 991/992, 1023/1024 ; avant : 14 valeurs dont 767/768/769 et 859/860/900/800/420/380). 309 `font-size`, 35 `box-shadow`, 14 `z-index` et 26 `@media` remplacés par `scripts/tokenize-scale.js` (idempotent).
- **Garde-fou** : nouveau test `design-tokens` (5) — une taille, une ombre neutre, un `z-index` ou un `@media` hors échelle fait échouer `npm test`. Tests : 35/35.
- **Bug corrigé au passage** : sur les articles de blog, la colonne de texte débordait du conteneur entre 1025 et ≈ 1250 px (un tableau large élargissait la grille) → `minmax(0, 1fr)`. Aucun débordement horizontal sur 17 pages × 10 largeurs (375 → 1440) après correction.
- **Points de rupture** : « mobile » = ≤ 767 px et « tablette » = à partir de 768 px (avant : ≤ 768 *et* ≥ 768 s'appliquaient ensemble à 768 px exactement). `main.js`, `mobile-condense.js` et la précharge du hero alignés. Tablette (2 colonnes étroites) : cartes « problème » plus compactes.
- **Mesure avant/après** (17 pages, captures pleine page, comparaison pixel par pixel) : 375 px → écart moyen 2,7 % (médiane 0,6 %), hauteurs ±0,2 % ; 820 px → 2,6 % (médiane 1,5 %), hauteurs identiques ; 1440 px → 2,1 % (médiane 1,0 %), hauteurs ±0,2 %. Les largeurs exactement égales à un point de rupture (768 et 1024 px) changent volontairement de gabarit (tablette / bureau) : voir `design/direction-artistique.md` §F.

## 2026-10-02 (soir) — Blog, FAQ, mentions légales, accueil + pages « À propos » et « Réalisations »

- **Blog, liste** : article « à la une » (grande carte horizontale) + grille de 3 colonnes (7 articles = 1 + 3 + 3, plus de carte orpheline ; la classe `has-featured` est calculée par `build-blog.js` et par `blog-list.js` : seulement si n − 1 est multiple de 3). Titres de cartes **affichés en entier** (plus de « … », y compris carrousel de l'accueil). Cartes sans soulèvement au survol.
- **Blog, article** : image d'en-tête 16:7 (460 px max) au lieu de pleine hauteur ; nouveau bloc **« À lire aussi »** (3 articles, même catégorie d'abord) ; CTA de fin « Demander mon devis » + téléphone ; étiquette de catégorie plus contrastée ; tableau Markdown à en-tête vide → première ligne promue en `<th>` (accessibilité).
- **FAQ** : recherche instantanée (insensible aux accents) combinée aux filtres, compteur, message « aucun résultat », puces de filtre qui passent à la ligne (la rangée n'est plus coupée), « Tout déplier / replier » en liens.
- **Mentions légales** : mise en page de document (titres à l'échelle, sommaire en puces, espacements), mention OpenStreetMap mise à jour (carte à la demande).
- **Accueil** : section « Comment ça se passe » (4 étapes) ; lien « Voir toutes nos réalisations ».
- **Nouvelles pages** : `a-propos.html` (faits vérifiables seulement : dirigeant, siège, zone, horaires, métier, engagements) et `realisations.html` (4 avant / après filtrables). Ajoutées au sitemap, au footer, à `llms.txt`, au menu injecté (`sync-header.js`). CSS : `assets/css/content-pages.css`.
- Accessibilité Lighthouse (local) : 100 sur accueil, liste du blog, articles, FAQ, mentions, À propos, Réalisations. Tests : 30/30 (nouveau `content-pages`).

## 2026-10-02 — Page de contact dédiée + refonte de la zone d'intervention

- **`contact.html`** : le formulaire de devis vit sur une page à part (accueil et 5 pages de service : simple bande d'appel). Service pré-sélectionné via `?service=…`, champs cachés `service` et `source`. Nom Netlify conservé (`contact`). Tous les liens `#contact` (menu, hero, tarifs, barre mobile, footer, blog, JSON-LD, llms.txt, security.txt) migrés. Ajoutée au sitemap. Nouveau test `contact-page` (6).
- **Accueil, zone** : schéma SVG de la Charente (rayon ≈ 50 km, communes) + communes principales à la place de la carte Leaflet → plus aucune tuile OpenStreetMap ni Leaflet sur l'accueil.
- **Page zone** : « Ma commune est-elle desservie ? » (recherche instantanée), communes par secteur en puces, carte interactive chargée **au clic** seulement.
- **Accessibilité** (Lighthouse local, 5 pages) : Netlify avait relevé 99 ; corrigé → 100 partout (hiérarchie des titres : « Suivez-nous » du footer en `h3`, secteurs de la page zone en `h2` ; libellé du lien d'itinéraire ; liens soulignés dans les textes).
- Mesures (375 / 1440 px) : accueil 12 551 → 11 320 / 9 722 → 8 178 px ; ravalement 16 257 → 15 029 / 13 769 → 12 294 px ; aucun débordement horizontal ; `npm test` 26/26.

## 2026-10-01 (nuit 4) — Retour client sur l'aperçu : zone et services de l'accueil

- **Régression corrigée** : ma mise en page de la zone (passe 2) s'appliquait aussi à la section « Nous intervenons en Charente » de l'accueil (2 cartes dans une grille à 3 colonnes, adresse étirée). Accueil : carte pleine largeur (conservée), puis adresse (1/3) + villes desservies (2/3, liste sur 3 colonnes). Page zone : modificateur `.zone-content--lists` (3 listes côte à côte), cartes à la hauteur de leur contenu.
- **« Ce que nous faisons » plus compact** (`styles.css`) : grille 3 + 2 (≥ 1024 px), padding réduit, plus de grand vide entre texte et tags, pied de carte aligné en bas, hover sans soulèvement ni rotation.
- « Un truc qui suit en bas » sur l'accueil : seuls éléments fixes dans le code = en-tête, bannière cookies (tant que le choix n'est pas fait) et barre « Devis gratuit » (mobile). Le bandeau de la preview Netlify s'y ajoute et n'existe pas en production.

## 2026-10-01 (nuit 3) — Redesign pages de service et zone (propositions 1 à 6) + défauts restants

- **Pages de service** (5, régénérées) : « Le problème » en grille 2 × 2 à largeur de conteneur, « Notre solution » en grille 2 colonnes, tarifs avec montant en grand et trait or, **bande de preuves** (note Google, décennale, délai de devis) sous le hero. Hover sans déplacement sur les cartes. Ravalement : −4,5 % de hauteur desktop.
- **Page zone** : carte pleine largeur, puis adresse + note, 3 listes de communes côte à côte (≥ 992 px).
- **Défauts corrigés** : textes de réassurance alignés, listes de communes en colonnes, bannière cookies ne touche plus la barre « Devis gratuit » (mobile), couleurs en dur remplacées par des tokens.
- Logo B2 : **non déployé** (attente du client). Mesures avant/après : [`design/direction-artistique.md`](./design/direction-artistique.md).

## 2026-10-01 (nuit 2) — Menu burger, cohérence des cartes, guide de direction artistique

- **Menu burger** (`assets/js/main.js`) : « Services » ne s'ouvre plus au survol en mode mobile/tablette (la largeur est testée à chaque événement, plus seulement au chargement).
- **Pages de service** (`service-page.css`, `content/pages/ravalement-facade-angouleme/tarifs.html`) : carte « mise en avant » unifiée en or, orange hors palette supprimé, cartes « problème » sans déplacement au survol. Pages régénérées par `npm run build:pages`.
- **Nouveau** : [`design/guide-direction-artistique.html`](./design/guide-direction-artistique.html) (référence visuelle avec les vraies classes) et [`design/direction-artistique.md`](./design/direction-artistique.md) (audit pages service/zone, corrigé / restant / propositions à valider).

## 2026-10-01 (nuit) — Avis Google : carrousel remplacé par les vrais avis

- `index.html` : 7 avis réels lus sur Google Maps (4-5★ avec texte), notes fidèles (Florence Pluvieux 4★). Retrait de 3 avis absents de la fiche (Gregory Themot, Sylvie B., Marc Deschamps). Note 4,1 · 14 avis inchangée. Vérifié à 375 / 768 / 1280 px : pas de débordement, flèches et « Lire la suite » OK.

## 2026-10-01 (soir) — Logo : retour à l'ancien logo, B2 retenue et documentée

Le client a comparé 4 variantes (A à D) puis la variante B avec deux portes (B1 agrandie, B2 allongée) : **B2 est choisie**,
mais **l'ancien logo d'origine reste en production** en attendant. Tout B2 est documenté pour être appliqué plus tard.

| Changement |
|---|
| **Production** : `media/VPRR-LOGO.svg` de nouveau affiché par `<img class="logo-img">` (`scripts/sync-header.js`, `scripts/template-article.html`, `404.html`, règles `.logo-img` de `styles.css` et `responsive.css`, `preload` du logo remis dans `index.html` et `scripts/templates/service-page.html`). Les pages ont été régénérées. |
| **Conservé** (inchangé) : palette, boutons pilule, menu burger en liste, barre mobile flottante, footer lisible, correctif des avis. Le panneau du menu mobile garde `.logo { position: relative; z-index: 1100 }` : le logo reste visible au-dessus du menu ouvert. |
| **Documentation** : [`design/logo-b2.md`](./design/logo-b2.md) (décision, spécification, balisage et CSS prêts à coller, mesures d'alignement, historique des variantes), [`design/logo-b2-door.svg`](./design/logo-b2-door.svg) (la porte B2), [`design/logo-b2-preview.html`](./design/logo-b2-preview.html) (maquette locale). |

## 2026-10-01 — Refonte design : palette, boutons, logo, menu mobile, footer

Validée par le client après maquettes (page de propositions). Thème **clair** conservé.

| Changement |
|---|
| **Palette unique** : variables `--brand-accent-text` (#7A5A2B, or pour du texte, 6:1), `--brand-accent-on-dark` (#D9C4A1), `--footer-text`, `--color-star`, `--color-primary-active` ; textes plus contrastés (`--color-text-light` #5C4D41, `--color-text-muted` #6A5C50) ; fonds crème unifiés (`--color-bg` #FAF8F5). L'or `--brand-accent` (#A88B5E, 3:1) ne sert plus qu'au décor. Suppression de #8B5A2B, #5A3210, #5A2F0F, #8B4513, #D9742B, #F59E0B, des 6 crèmes en double et de tous les dégradés de boutons. |
| **Boutons** : pilule, aplat, hover = assombrissement seul (plus de soulèvement, d'ombre qui grandit, de reflet ni de dégradé) ; 2 tailles (48 px, `btn--sm` 40 px) ; filtres en pilule, boutons ronds (burger, flèches) en cercle. |
| **Logo** : une version « A » (porte redessinée + texte en vraie police) a été en ligne quelques heures (commit `a261fe1`), puis **retirée** le même jour (voir l'entrée « Logo » ci-dessous). |
| **Menu burger** : panneau plein écran en liste alignée à gauche (séparateurs, page courante marquée, sous-menu Services qui glisse), bloc du bas avec téléphone, horaires et bouton devis (`<li class="menu-tel">`). |
| **Barre du bas mobile** : pilule flottante (bouton téléphone rond + « Devis gratuit »), masquée par `main.js` quand `#contact` ou le footer est à l'écran. |
| **Footer** : SIRET / TVA en liste étiquette / valeur en texte clair (`--footer-text`), « Garantie décennale & RC Pro » en pastille. |
| **Correctif avis Google (mobile)** : le carrousel débordait de l'écran (régression de la veille : `min-width: 0` manquant sur la grille). |

## 2026-09-30 (nuit) — Audit design : incohérences desktop / tablette / mobile

Méthode : captures Chromium à 375 / 768 / 1440 px + calcul automatique des contrastes (WCAG) et des cibles tactiles.

| Changement |
|---|
| **Eyebrows « Zone d'intervention » et « Contact »** (accueil) : une règle `.zone-header p` / `.contact-header p` écrasait leur style (gris, plus gros) → alignés sur les autres sections. |
| **Label « Type de projet »** : `<span>` non stylé → même style que les autres labels du formulaire. |
| **Footer** : labels « SUIVEZ-NOUS », « TÉLÉPHONE/EMAIL/ADRESSE » ≈ 3:1 en 10 px → nouvelle variable `--brand-accent-on-dark` (≈ 5,5:1), 11 px. |
| **Blog / FAQ** : pill « Guides & Conseils » en brun (était doré clair, ≈ 3:1) ; filtre actif de la FAQ en brun plein comme celui du blog ; contrôles de la FAQ alignés sur la colonne des questions (720 px). |
| **Hero de l'accueil** : nouveau H1 court « Ravalement, toiture et peinture **à Angoulême** » (2-3 lignes, mots-clés + ville) ; sous-titre réécrit ; taille max 76 → 68 px ; **vidéo lancée sur téléphone et tablette** (garde-fous conservés : économiseur de données, connexion lente, mouvement réduit) ; voile plus dense sur mobile/tablette (texte lisible sur toile claire) ; eyebrow en accent clair ; `text-wrap: balance`. |
| **Titres H1** des pages intérieures : plafond 60 → 48 px (FAQ et zone passaient sur 4 lignes). Pages de service : 60 → 48 px. |
| **Boutons** : tailles normalisées (suppression des paddings locaux `faq-actions-btn`, `zone-actions-btn`, `jobsheet-actions`, `cta-glass`, `.btn-lg` du blog) ; rayon unique 12 px (bouton « avis Google » et page 404 passés de pilule à 12 px ; `btn--sm`/`btn--lg` alignés) ; poids 600 partout ; boutons du hero de service pleine largeur sur mobile. |
| **Avis Google (accueil)** : fin de l'effet « carte dans une carte » (conteneur blanc retiré), cartes blanches avec ombre légère, nom puis étoiles en colonne (le nom ne se coupe plus), « 4,1 • 14 avis » sur une ligne. |
| **Cibles tactiles** : liens légaux et crédit du pied de page 44 px ; liens « contact direct » 32 px + texte 14 px. |

## 2026-09-30 — Petits chantiers (roadmap B) — *non déployé, en attente de validation*

| Changement |
|---|
| **Sitemap sans bruit** : `build-blog.js` ne réécrit plus les `<lastmod>` des pages hors blog (à mettre à jour à la main) ; `lastmod` de `/blog/` = max(valeur actuelle, dernier article). `blog/index.html` n'accumule plus de lignes vides à chaque build. |
| **Git** : `.gitignore` (`.agents/`, `.codex/`, `graphify-out/`, `AGENTS.md`, `.claude/settings*.json`) + `.gitattributes` (`* text=auto eol=lf`). |
| **Images** : `width`/`height` ajoutés (accueil ×9, pages de service ×4 chacune) ; lus depuis le fichier WebP par `scripts/lib/image-size.js`. Tailles affichées identiques avant/après. |
| **Accessibilité mobile (≤ 768 px)** : cibles tactiles ≥ 40 px (liens du pied de page, contact direct, « Lire la suite », « Voir ce service », bouton Envoyer 44 px) ; textes de 10–12 px passés à 13 px. Desktop inchangé ; pages mobiles ≈ +1 % de hauteur (accueil +394 px). |

## 2026-09-30 (soir) — Google Analytics 4 branché via GTM

Aucun changement de code du site : configuration du conteneur GTM `GTM-NKPGDBPG` (version 3 publiée, import
« Fusionner » — la balise Clarity est conservée).

- Balise Google `GA4 - Configuration` (`G-173V5FGW2S`, propriété GA4 « VPRR ») sur toutes les pages.
- Déclencheurs « Événement personnalisé » `CE - phone_click`, `CE - quote_cta_click`, `CE - generate_lead` + balises
  GA4 événement associées ; `quote_cta_click` transmet le paramètre `placement` (variable `DLV - placement`).
- Vérifié sur vprr.fr après « Tout accepter » : `page_view` et `phone_click` reçus (`region1.google-analytics.com/g/collect`, 204).
- Reste : étoile « événement clé » sur `generate_lead` dans GA4 après le premier envoi réel de formulaire.

## 2026-09-30 — Structure, cookies, mobile, ménage, suivi

Audit structure/routes/design system : [`audit-structure-design-2026-09-29.md`](./audit-structure-design-2026-09-29.md).

| Commit | Changement |
|---|---|
| `ef2c608` | **Suivi des conversions** (après consentement uniquement) : `phone_click`, `quote_cta_click` (avec emplacement), `generate_lead` sur `/merci` → GTM `dataLayer` + Clarity. Phrase ajoutée aux mentions légales. |
| `e7e1ac6` | **Ménage** : 112 règles CSS mortes, 3 `@keyframes`, 5 variables ; 3 variantes hero jamais servies + `hero-1200w`, ancienne image d'article, `favicon.svg` (346 Ko), `data/config.json`, `scripts/optimize-hero.js` ; dépendance `sharp` retirée ; `fetch_geojson.py` → `scripts/`. Hauteurs de pages identiques avant/après. |
| `20ceaf2` | **Mobile** : communes (8/18) et FAQ (5/9) avec « Voir plus », encadrés tarifs repliables (page ravalement), photos avant/après en double masquées, galerie de l'accueil en défilement horizontal. Nouveau `assets/js/mobile-condense.js`. Desktop inchangé. |
| `4b4bb0a` | **Densité mobile/tablette** : marges de sections resserrées, cartes « icône + titre sur une ligne, texte dessous » (`responsive.css`). Page ravalement −21 %. |
| `71cd337` | **Pages de service générées** : gabarit `scripts/templates/service-page.html` + composants + `content/pages/<slug>/page.json` (+ fragments HTML). JSON-LD généré. Rendu strictement identique. |
| `c18600e` | **Bannière cookies refaite** : compacte, centrée, « Tout refuser / Tout accepter », sans paramètres ; « Gérer mes cookies » réaffiche la bannière sur place (plus de rechargement/saut de page) ; `cookies.css` supprimé. |
| `3a28f95` | Formulaire de contact + section « Pourquoi nous choisir » factorisés en `includes/partials/` (intégrés depuis dans le gabarit de pages). |
| `384a24d` | Slider avant/après : `assets/js/before-after.js` partagé au lieu de 4 copies inline. |
| `4d53d62` | **Tests d'invariants** (`tests/site-invariants.test.js`) + documentation. |
| `5aea9bb` | **Tokenisation CSS** : 92 valeurs en dur → variables (couleurs, rayons). Preuve : CSS re-substitué identique caractère pour caractère à l'ancien. |
| `3146d6d` | **Correctif** : la bannière cookies n'était **jamais visible** (`opacity: 0`, classe `cookie-banner-visible` jamais posée) et un clic la réaffichait. Conséquence : les visiteurs ne pouvaient ni accepter ni refuser, donc GTM/Clarity ne se chargeaient (au mieux) que pour ceux ayant un ancien choix enregistré — les statistiques ne commencent réellement qu'à partir de cette date. |
| `7160215` | **Publication via `dist/`** (liste blanche) au lieu de la racine du dépôt ; ~35 règles 404 supprimées ; footer inclus dans le HTML ; `/blog/<slug>` → 301 ; `/favicon.ico`. |
| `e66084d` | CSS/JS du blog déplacés dans `assets/` (`blog-list.css`, `blog-article.css`, `blog-list.js`) ; gabarit d'article dans `scripts/`. |
| `bdf7fb3` | **Barre d'appel collante mobile** (« Appeler / Devis gratuit ») ; doublon « Votre avis nous aide beaucoup » retiré de l'accueil. |
| `7caf6d6` | Hygiène du dépôt : `.gitignore`, `node_modules` retiré de git, scss orphelin supprimé. |

## 2026-09-29 — Audit complet, performance, RGPD, sécurité

Détail : [`audit-complet-2026-09-29.md`](./audit-complet-2026-09-29.md) (sessions 1 à 6).

| Commit | Changement |
|---|---|
| `5b229c7` `28b2d7b` `e25eba3` `fc4f79c` | **CSP** : mode observation, puis appliquée après validation sur toutes les pages ; correctif d'un `srcset` d'image de blog. |
| `b48341f` | **Microsoft Clarity** + gestion des cookies (opt-in), « Gérer mes cookies ». |
| `750eb52` | **Captcha Cloudflare Turnstile** + fonction Netlify `/api/contact`. |
| `9967d67` | Purge des anciens caches `immutable` (`?v=` sur CSS/JS). |
| `8c4d681` | Audit : loader plein écran supprimé, contenu visible immédiatement, vidéo hero différée (desktop/tablette), polices/icônes/carte **auto-hébergées**, titres ≤ 60 car., NAP aligné (`llms.txt`/`humans.txt`), mentions légales complétées (SARL, TVA, décennale, sous-traitants), fichiers internes non servis, images de blog recompressées (13 → 2,4 Mo). Perf mobile 61 → 99. |

## 2026-09-21 — Audits design, UX/UI, responsive, qualité

Détail : [`design-audit-2026-09-21.md`](./design-audit-2026-09-21.md), [`ux-ui-responsive-audit.md`](./ux-ui-responsive-audit.md),
[`code-quality-refactor.md`](./code-quality-refactor.md).
`96c08c8` 8 bugs visuels corrigés · `031ebef` `e9d5739` `839756a` `e3c4be9` menu mobile (logo, sous-menu, clavier,
cibles tactiles 44 px) · `6e377a2` poids des images · `c600f64` `<fieldset>` du formulaire · `59c9859`
styles inline extraits des pages de service · audit des `!important`.

## 2026-09-18 — Chantier qualité de code (début)
Suppression de `config-loader.js` (il écrasait le contenu de l'accueil), header/nav centralisé
(`scripts/sync-header.js`), CSS des pages de service factorisé (`service-page.css`). Voir `code-quality-refactor.md`.

## 2026-09-16 — Audit SEO et premières corrections
Titres d'articles raccourcis (`seoTitle`), meta descriptions, page « Isolation intérieure », galerie avant/après.
Détail : [`seo/journal.md`](./seo/journal.md), décisions : [`seo/decisions.md`](./seo/decisions.md).
