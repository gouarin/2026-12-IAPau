# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Environ 25 personnels de l'enseignement supérieur et de la recherche (chercheurs, ingénieurs), réunis en salle pour un atelier de deux heures. Leur pratique du développement et des assistants de code n'est pas connue à l'avance : un sondage de trois questions à main levée, en ouverture, décide du parcours suivi (débutant ou intermédiaire). Ils n'ont pas besoin d'ordinateur pendant la séance.

Loïc Gouarin (CMAP / CNRS / École polytechnique) présente l'atelier et fait évoluer les supports. Il lit les notes orateur dans le mode présentateur de Slidev.

## Product Purpose

Les supports de l'atelier « Le harnais peut-il compenser le modèle ? ». L'atelier examine une question : avec des skills, des hooks et plusieurs agents, obtient-on d'un modèle ouvert éloigné de la frontière des résultats nettement meilleurs qu'en l'utilisant seul, en développement logiciel ? La réponse défendue est « oui, sous conditions », appuyée sur quatre résultats mesurés.

Trois supports :

- le deck (`slides.md`), 60 slides avec une note orateur par slide ;
- la page des sessions enregistrées (`traces/`), où la salle lit des exécutions d'agents ;
- un mémo d'une page (vocabulaire au recto, recommandations au verso), à écrire.

L'atelier est réussi si la salle formule une hypothèse avant chaque résultat, la confronte à la mesure, et repart avec le vocabulaire commun et les conditions sous lesquelles le harnais améliore les résultats.

## Positioning

L'atelier s'appuie sur des mesures faites pour le cours Hands-on Harness, et non sur des démonstrations : 1 140 exécutions enregistrées sur une même tâche (l'issue n° 1 du dépôt NÉON), avec trois modèles ouverts (Gemma 4 31B, Qwen3.8 27B, DeepSeek V4.1 Flash) et le harnais Pi. Les données sont publiées sur Zenodo. Les limites sont énoncées : une seule tâche, aucun modèle frontière mesuré, aucune mesure sur les hooks ni sur la délégation.

## Operating Context

- Projection en salle sur vidéoprojecteur, lue de loin par 25 personnes. C'est le seul mode d'usage confirmé.
- Plénière uniquement : pas de travail en sous-groupes, pas de démonstration en direct. Tout ce qui est montré est à l'écran, y compris les sessions enregistrées.
- Une question est posée à la salle toutes les dix minutes environ. Les slides de résultat ne s'affichent qu'après le vote sur l'hypothèse.
- Deux parcours partagent le même deck : les slides du parcours intermédiaire portent `deeper: true` et affichent « Pour aller plus loin » dans le pied de page.
- `PLAN.md` fait référence pour le déroulé, la numérotation des slides et les chiffres recontrôlés.

Non décidé : diffusion en visio, publication en ligne du deck, export PDF, adresse de la page des sessions.

## Capabilities and Constraints

- Slidev, contenu en markdown avec syntaxe MDC. Le thème est une copie de celui de la formation IA4Dev (`theme/`, depuis `../slides/theme`) : une évolution du thème d'origine ne s'y reporte pas automatiquement.
- Écrire une slide reste une affaire de markdown et de composants du thème, sans CSS propre à l'atelier.
- Contenu en français, espaces insécables devant `: ; ! ?` et dans les guillemets, pas de tiret cadratin.
- Pièges MDC connus : pas de code en ligne dans un titre ni dans un `:Eyebrow[]` ; un bloc ouvert par cinq deux-points ou plus absorbe la suite.
- La page `traces/` est générée par `scripts/build_traces.py` à partir de `../evaluation-acte3/resultats` : neuf sessions rangées dans l'ordre du deck, chacune avec une indication « à regarder ». Une session ajoutée ou retirée se déclare dans ce script.
- `v1/` conserve la première version de l'atelier. Elle ne sert pas de référence, ni pour le texte ni pour le thème.

## Brand Commitments

- Titre : « Le harnais peut-il compenser le modèle ? ». Sous-titre : « Agents de code et modèles ouverts : ce que disent les mesures ».
- Auteur en couverture : Loïc Gouarin seul. Pied de page : « Loïc Gouarin · d'après IA4Dev 2026 ». Les logos de l'ANF ne figurent pas. Max Beligné est cité pour les supports d'origine.
- Identité visuelle : celle du thème IA4Dev, reprise telle quelle. Le thème de la première version est écarté.
- Registre : scientifique. Chaque phrase énonce un fait, une mesure, une définition ou une question précise. Pas de métaphore, de slogan, de formule à effet ni de contraste artificiel. Les règles écrites sont celles de `../hands-on-harness/AGENTS.md` (sections Style, Tics à éliminer, Voix).
- Licence : CC BY-SA 4.0.

## Evidence on Hand

- Mesures : `../hands-on-harness/evaluation-acte3/resultats/`, campagnes contexte (960 exécutions) et skills (180 exécutions). Les chiffres utilisés dans le deck ont été recalculés ; le tableau est dans `PLAN.md`, section « Chiffres recontrôlés ».
- Figures dans `public/images/` : indice Artificial Analysis (image coupée à droite, à remplacer), benchmark Frontier Harness v1.0 (plus utilisé : la slide trace la v1.1 avec le composant `HarnessScatter`), avatar, capture du jeu NÉON avant correction (`neon-capture.png`, faite le 23 novembre 2026).
- Sessions enregistrées dans `traces/`.
- Seize slides viennent des decks de la formation (`../slides/`), avec leurs sources d'origine.

À ne pas inventer : mesure sur un modèle frontière, mesure sur les hooks ou sur la délégation, chiffre sans source. Champs encore vides dans le deck : événement, lieu, date, adresse de la page des sessions.

## Product Principles

1. La mesure précède l'interprétation : un résultat s'affiche avec son effectif et sa source, et ce qui n'a pas été mesuré est dit non mesuré.
2. La salle formule son hypothèse avant de voir le résultat.
3. Lisible de loin : une slide doit passer au vidéoprojecteur avant tout autre critère.
4. Un vocabulaire commun d'abord : chaque terme est défini avant d'être utilisé, sans supposer de culture partagée.
5. Un seul deck pour deux niveaux : le tronc commun se suffit, les approfondissements s'ajoutent sans le modifier.
