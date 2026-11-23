# Atelier « Le harnais peut-il compenser le modèle ? »

Atelier de 2 h tiré de [Hands-on Harness](https://ai-for-dev.github.io/hands-on-harness/) et des decks de
`../slides/`. Le plan détaillé, les décisions et les chiffres recontrôlés sont dans [PLAN.md](PLAN.md).

```
PLAN.md              le plan détaillé, slide par slide, pour les deux parcours
slides.md            le deck Slidev : 60 slides, dont 6 slides de bloc, une note orateur par slide
theme/               copie du thème de ../slides/theme
public/images/       les figures reprises de ../slides/public/images
traces/              page des sessions enregistrées : neuf sessions, dans l'ordre du deck
scripts/build_traces.py   régénère traces/ et traces.zip depuis ../evaluation-acte3/resultats
v1/                  la première version de l'atelier (plan, deck, thème)
```

## Les slides

```bash
npm install
npm run dev       # présentation sur http://localhost:3030, notes dans le mode présentateur
npm run build     # site statique dans dist/
npm run export    # PDF (utilise playwright-chromium)
```

Les notes orateur sont les commentaires `<!-- -->` en fin de slide. Chacune commence par le numéro de la slide
dans `PLAN.md`. Les slides réservées au parcours intermédiaire portent `deeper: true`, qui affiche « Pour
aller plus loin » dans le pied de page.

Trois champs restent à compléter dans `slides.md` : `[ÉVÉNEMENT]`, `[LIEU]` et `[DATE]` sur la couverture,
`[ADRESSE DE LA PAGE DES SESSIONS]` sur la dernière slide.

Les règles d'écriture sont celles de `../hands-on-harness/AGENTS.md`.

Données : Hands-on Harness, évaluation de l'acte 3, [zenodo.23452689](https://doi.org/10.5281/zenodo.23452689),
CC BY-SA 4.0.
