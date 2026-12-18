# Deck adapté (maquette)

Maquette d'un jeu de 40 cartes Kiboo adapté aux familles musulmanes.
Ce n'est **ni dans Kiboo ni dans Kiboom** : c'est une maquette rangée ici pour ne pas la perdre.

On garde le graphisme, les couleurs et un maximum de cartes : 33 cartes gardées, 7 nouvelles.
Les robots et les dinosaures ne changent pas.

## Les 7 nouvelles cartes

| Carte | Nouvelle | Remplace |
|---|---|---|
| bleu 2 | Galop, le cheval | Plume, l'oiseau |
| bleu 4 | Éclair, le faucon | Filou, le chien |
| bleu 5 | Dune, le chameau | Rosette, le cochon |
| jaune 1 | Astrolabe, l'astronome | Martin, le policier |
| jaune 2 | Pixel, l'informaticienne (avec foulard) | Féeline, la fée |
| jaune 3 | Calame, le calligraphe | Lasso, le cow-boy |
| jaune 4 | Tableau, la maîtresse (avec foulard) | Lina |

## Contenu du dossier

- `index.html` : la maquette (ouvrir dans un navigateur). On y voit toutes les familles, les cartes gardées et les nouvelles.
- `cards/` : les petites images utilisées par la maquette (les 40 cartes d'origine et les `new-*.webp`).
- `grand-format/` : les 7 nouvelles cartes en 580 × 880 pixels.
- `makecard.py` : le petit script qui met un dessin dans le cadre d'une carte.
  Utilisation : `python3 makecard.py dessin.jpg '#0060fc' 2 bleu-2.png`
  (bleu `#0060fc`, jaune `#fcd901`). Le dessin est au fond, le cadre et les numéros par-dessus.

## À faire

- Écrire les textes des 7 nouvelles cartes (présentation et petite phrase).
- Faire relire le jeu par une ou deux familles musulmanes.
- Léger fond gris derrière le cheval, venu de l'image d'origine : à blanchir si besoin.
