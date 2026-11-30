# Mettre à jour le portfolio BARA WRLD

Le dossier `_build/` n'est pas publié par GitHub Pages (les dossiers qui commencent par `_` sont ignorés).

## Ajouter ou modifier un projet
1. Mets les médias dans `assets/projects/<nom-du-projet>/`
   - Images : `.webp` (1600 px max) **et** une version vignette `-card.webp` (900 px max)
   - Vidéos : `.mp4` (H.264) + une image `-poster.webp`
2. Édite `_build/projects_data.py` (nom, catégorie, rôle, textes, résultats, médias).
3. Depuis la racine du site : `python3 _build/build.py`
   → régénère `projects/*.html`, `portfolio.html` et la sélection de l'accueil.

## Tailles des cartes dans la galerie
`lg` (grande), `tall` (verticale), `wide` (horizontale), `sm` (petite).
Si une case vide apparaît dans la grille, change la taille d'une carte voisine.

## Voir les emplacements de médias manquants
Ajoute `?edit` à l'adresse d'une page projet, par exemple :
`https://hilarionv.github.io/bara/projects/kyzito.html?edit`
Les visiteurs ne voient pas ces emplacements.

## Pages conservées
- `church.html` (Bara Christ) : inchangée, avec images allégées et liens corrigés
- `world.html` et `design.html` : redirigent vers `portfolio.html` pour ne casser aucun ancien lien
- Le dossier `images/` d'origine n'a pas été modifié
