# Site SERINA HBA

## Structure
- `site/` : à publier tel quel (GitHub Pages ou hébergement actuel). FR à la racine, `ar/`, `en/`.
- `src/` : sources. Après modification : `python3 build.py`, puis `python pdf.py` pour les PDF.

## Logo, photos et brochure : À FAIRE AVANT LA MISE EN LIGNE
Le site affiche pour l'instant ceux de l'ancien site (liens vers www.hba-serina.com).
Dans le terminal (ou OpenCode), depuis `src/` : `python recuperer_medias.py`
Il télécharge logo, photos et brochure, puis reconstruit le site.
PDF avec photos (facultatif) : `pip install playwright`, `playwright install chromium`, `python pdf.py`.
Revoir l'intro : ajouter `?intro` à la fin de l'adresse. Elle est désactivée si les animations de Windows le sont.

## Administration (/admin.html)
1. Créer un projet Firebase ; activer Authentication (e-mail/mot de passe) et Firestore.
2. Remplir `assets/firebase-config.js` (dans build.py pour le conserver entre deux générations).
3. Publier `firestore.rules`. Créer l'utilisateur, puis le document `admins/<UID>`.
4. Désactiver l'inscription libre (Authentication > Settings > User actions) et activer App Check contre le spam.
Sans Firebase, les formulaires ouvrent un e-mail vers dg@hba-serina.com.
Les produits ajoutés dans l'administration apparaissent dans le catalogue, sans fiche détaillée ni page SEO.
Une fiche masquée disparaît du catalogue mais sa page détaillée reste en ligne jusqu'à une nouvelle génération.

## À confirmer avec SERINA
- Catalogue : 24 références. L'ancien site répétait « coude4-500g » (avec la photo du tube) et « Spaghitti 1.7 500g » : une seule fiche chacun.
- Format du couscous gros (le nom du fichier photo indique 1 kg, la page ne le dit pas), de la langue d'oiseau, du plomb et du sucre.
- Équipe, numéros directs et les 4 e-mails toujours valables.
- Carte : les coordonnées de l'ancien site pointent sur un lieu nommé « Room Care Hai El Badr ».
- Mention « disponible 24 h/24 » de l'ancien site : non reprise.
- Histoire du couscous : la partie sur l'inscription à l'UNESCO (2020) a été mise à jour.
- Histoire de l'entreprise (dates), usine, processus, certifications : rien de détaillé relevé.
- Brochure emballage (la page emballages.html n'a pas pu être relue en entier).
- Redirection de l'ancienne adresse /emballages.html.
- Relecture des textes arabes et anglais.
