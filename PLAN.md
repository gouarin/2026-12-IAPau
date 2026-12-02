# Le harnais peut-il compenser le modèle ? Plan détaillé de l'atelier

Sous-titre : agents de code et modèles ouverts, ce que disent les mesures.

Atelier de deux heures pour 25 participants, tiré du cours
[Hands-on Harness](https://ai-for-dev.github.io/hands-on-harness/) et des decks de `../slides/`. La première
version de l'atelier est archivée dans `v1/`.

## Question et réponse défendue

L'atelier pose une question : avec des skills, des hooks et plusieurs agents, obtient-on d'un modèle éloigné
de la frontière des résultats nettement meilleurs qu'en l'utilisant seul, dans un cadre de développement
logiciel ?

La réponse défendue est « oui, sous conditions ». Elle s'appuie sur quatre résultats du cours, tous obtenus
sur l'issue #1 de NÉON.

1. Sans accès au ticket, gemma corrige le cas du coin dans 0 exécution sur 20 quand il travaille seul, et dans
   20 sur 20 avec le skill `playtester`.
2. Ce gain tient au contenu du skill : avec la même procédure et un catalogue d'invariants moins précis
   (`dynamic-playtester`), gemma revient à 0 sur 20.
3. Il tient aussi au modèle et aux réglages : avec `playtester`, qwen ne livre que 9 exécutions sur 20, parce
   que son raisonnement atteint le plafond de 32 768 tokens de sortie que nous avions fixé.
4. Il se paie en temps et en tokens : avec `playtester`, la durée médiane de DeepSeek passe de 104 à
   470 secondes et ses tokens en entrée sont multipliés par sept environ.

Ces mesures portent sur le contexte et sur les skills. Les hooks n'ont fait l'objet que d'essais, et la
délégation d'aucune mesure : l'atelier les traite comme des questions ouvertes. Aucun modèle frontière n'a
été évalué sur cette tâche. La comparaison disponible est celle du même modèle avec et sans harnais, complétée
par deux benchmarks publics.

## Cadre

| Sujet | Décision |
| --- | --- |
| Durée | 2 h sans pause, 113 min planifiées et 7 min de marge |
| Public | 25 personnes, niveau inconnu avant la séance |
| Matériel | tout est projeté ; ni installation ni accès aux modèles pour les participants |
| Interaction | plénière uniquement : questions à la salle, votes à main levée suivis d'arguments |
| Démonstration | aucune exécution en direct ; lecture de sessions enregistrées |
| Parcours | un seul deck, un tronc commun et des slides d'approfondissement dans chaque bloc |
| Slides | thème de `../slides/`, slides existantes reprises et adaptées à la question de l'atelier |
| Style | règles de `../hands-on-harness/AGENTS.md`, titres descriptifs, protocole indiqué pour chaque résultat |

## Choix du parcours

Le sondage d'ouverture comporte trois questions à main levée.

1. Qui a déjà utilisé un assistant de code en mode chat ?
2. Qui a déjà laissé un agent modifier des fichiers et lancer des commandes dans un dépôt ?
3. Qui a déjà écrit un `AGENTS.md`, un skill ou un hook ?

Si plus de la moitié de la salle répond oui à la deuxième question, l'atelier suit le parcours intermédiaire.
La troisième indique s'il faut traiter la délégation dans le bloc 5. Le choix peut être révisé à chaque bloc,
puisque les durées des blocs sont les mêmes dans les deux parcours.

## Conduite d'une hypothèse de la salle

Les résultats mesurés sont présentés selon la même séquence, qui dure cinq minutes environ.

1. Énoncé de la configuration : modèle, demande, fichiers accessibles, nombre d'exécutions (1 min).
2. Vote à main levée sur trois intervalles, par exemple « moins de 5 réussites sur 20, entre 5 et 15, plus de
   15 ». L'animateur note les trois effectifs au tableau.
3. Deux arguments, demandés à une personne de chaque intervalle extrême (2 min).
4. Résultat, avec le chiffre et la source (1 min).
5. Lecture du passage de session qui explique le résultat (1 à 2 min, parcours débutant surtout).

## Déroulé

| Début | Durée | Bloc | Ce que fait la salle |
| --- | --- | --- | --- |
| 0:00 | 23 min | 0. Ouverture, vocabulaire et historique | répond au sondage, situe sa pratique sur la frise, donne son hypothèse sur la question |
| 0:23 | 10 min | 1. Le harnais | dit quel harnais et quel modèle elle utilise |
| 0:33 | 5 min | 2. L'écart avec les modèles frontière | lit deux benchmarks |
| 0:38 | 22 min | 3. Le contexte, mesuré | formule une ou deux hypothèses, lit les résultats |
| 1:00 | 22 min | 4. Les skills, mesurés | formule deux ou trois hypothèses, lit les résultats |
| 1:22 | 18 min | 5. Vers plus d'autonomie : hooks et délégation | choisit où placer une règle, propose un protocole de mesure |
| 1:40 | 13 min | 6. Retour à la question | compare les résultats à son hypothèse de départ |

Le déroulé compte six blocs depuis la révision du 23 novembre 2026 : la frise et le vocabulaire ont été placés
en ouverture, et les anciens blocs 1 et 2 ont été réunis. Les numéros de slides (colonne « N° ») sont ceux du
plan d'origine et ne suivent plus l'ordre du deck ; les notes orateur de `slides.md` les rappellent.

Dans les tableaux qui suivent, la colonne « Parcours » vaut T pour le tronc commun, D pour une slide détaillée
dans le parcours débutant et passée rapidement sinon, A pour un approfondissement réservé au parcours
intermédiaire. La colonne « Source » donne le deck et le titre de la slide d'origine, ou « à écrire ».

### Bloc 0. Ouverture, vocabulaire et historique (23 min)

| N° | Parcours | Contenu | Source |
| --- | --- | --- | --- |
| 1 | T | Couverture : titre, sous-titre, événement, date | à écrire |
| 1 bis | T | Présentation de l'intervenant : poste, équipe, lien avec la formation IA4Dev et le cours | `slides/jour1.md` (« Qui sommes-nous ? »), adaptée |
| 3 | T | Sondage : les trois questions | à écrire |
| 2 | T | La question de l'atelier, les trois modèles ouverts utilisés, le déroulé en six blocs | à écrire |
| 4 | T | Hypothèse de départ : « un harnais rend-il utilisable un modèle qui, seul, ne l'est pas ? » | à écrire |
| V1 | T | LLM dense et LLM à mélange d'experts : schéma des paramètres utilisés par token | cours, « Les LLM en 2026 » |
| V2 | T | Tool : la séquence d'un appel entre l'utilisateur, le harnais, le modèle et l'outil | jour 1, « L'appel d'outils, ou comment un modèle agit » |
| V3 | T | RAG : schéma de la recherche et de l'ajout des extraits au prompt | cours, « Historique » et glossaire |
| V4 | T | MCP : schéma du harnais relié à plusieurs serveurs | jour 1, « Des formats partagés entre harnais » |
| V5 | T | Skill : schéma de ce qui est dans le contexte à chaque requête et de ce qui est chargé à la demande | cours, module 2.2 |
| V6 | T | Sous-agent : schéma des deux contextes, la tâche à l'aller, la conclusion au retour | cours, module 2.4 |
| 5 | T | Frise « De la complétion aux agents : cinq ans » | jour 1, « Perspective historique sommaire » |
| 5 bis | T | Conclusion de la frise et du vocabulaire : deux objectifs constants en cinq ans (faire connaître au modèle le domaine et la façon de travailler ; lui confier une part croissante de l'exécution) | à écrire |

Durées : présentation 2 min, sondage 2 min, question et hypothèse 4 min, vocabulaire 9 min (une minute et demie par terme),
frise 4 min, slide 5 bis 2 min. Le sondage suit la présentation : son résultat règle le temps passé sur le vocabulaire.
La question et le vote viennent ensuite pour donner une ligne directrice avant les définitions et l'historique.

Question à la salle, slide 5 : « à quelle étape de la frise correspond votre pratique actuelle ? ».

Les six slides de vocabulaire suivent le même gabarit : une phrase de définition, un schéma, trois précisions
d'une ligne. Les schémas sont dessinés par le composant `VocabFig` du thème, sauf celui du tool, qui reprend
le composant `ToolLoop` de la formation.

À la slide 4, la salle vote entre trois positions (oui, non, selon des conditions à préciser). L'animateur note
les effectifs et deux ou trois conditions citées. Ces notes sont reprises au bloc 6.

### Bloc 1. Le harnais (10 min)

Slide 6 retirée le 23 novembre 2026 (tableau complétion, chat, agent) : son contenu est couvert par la slide « Tool », la frise et la slide 5 bis.

Slide 10 retirée le même jour (la session Démo lue tour par tour) : la slide « Tool » montre déjà le mécanisme. La session Démo reste citée au bloc 3, sur la slide du résultat 1 ; elle est renommée C2 le 2 décembre 2026. Le bloc est renommé « Le harnais ».

Slide 13 retirée le même jour (formats partagés) : MCP et skills sont définis en V4 et V5, et la portabilité des fichiers est dite à l'oral sur la slide 12 bis.

| N° | Parcours | Contenu | Source |
| --- | --- | --- | --- |
| 7 | A | Les niveaux d'usage décrits par Shapiro (2026) | jour 1, « Différents types d'utilisation de l'IA pour coder » |
| 11 | T | Définition du harnais : le logiciel qui entoure le modèle | jour 1, « Un harnais, c'est du logiciel » |
| 12 | T | Les sept briques d'un harnais | jour 1, « Les sept briques d'un harnais » |
| 12 bis | T | Les harnais disponibles aujourd'hui, en trois familles, et Pi, le harnais des mesures | jour 1, « Les harnais d'aujourd'hui » ; cours, « Premiers pas avec Pi » |

Slides retirées du deck, parce que le vocabulaire d'ouverture les remplace : 8 (ce qu'un modèle fait),
9 (l'appel d'outils) et 14 (carte des douze termes). La carte reste le recto du mémo ; elle doit y être
complétée par RAG, MCP et MoE.

La slide 6 est un tableau à trois lignes. Avec la complétion, l'éditeur envoie le fichier ouvert et insère la
suite proposée. Avec le chat, l'interface conserve l'historique de la conversation et l'utilisateur copie le
code. Avec l'agent, un programme exécute les commandes demandées par le modèle et lui renvoie leur résultat.

Question à la salle, slide 10 : « dans ce tour, quelle partie a été écrite par le modèle, et quelle partie a
été exécutée par le harnais ? ». Elle est posée sur deux tours, une lecture de fichier et un `npm test`.

Parcours débutant : la slide 10 occupe 7 min et la slide 12 se limite aux quatre briques utilisées dans la
suite. Parcours intermédiaire : la slide 10 est parcourue en 3 min, et le temps libéré va aux slides 7 et 13.

### Bloc 2. L'écart avec les modèles frontière (5 min)

| N° | Parcours | Contenu | Source |
| --- | --- | --- | --- |
| 15 | T | Indice Artificial Analysis v5, relevé le 2 décembre 2026 : 65 pour le meilleur modèle propriétaire, 47 pour le meilleur modèle ouvert ; nos trois modèles à 32, 20 et 4 | jour 1, « Sur la période actuelle » |
| 16 | T | Les trois modèles de l'atelier : gemma 4 31B, Qwen3.8 27B, DeepSeek V4.1 Flash (552B, 16B actifs). Dense et MoE sont définis en V1 | jour 2, « Deux familles de modèles », adaptée |
| 17 | T | FrontierHarness Eval v1.1 : 22 configurations de harnais, 5 modèles, 62 tâches ; taux de réussite de 50,6 % à 61,9 % ; figure redessinée | dépôt `frontier-harness-eval/eval`, relevé le 23 novembre 2026 (remplace la v1.0 du jour 1) |

La slide 17 a été mise à jour le 23 novembre 2026 avec la version 1.1 du benchmark (22 configurations, 5 modèles, 62 tâches, 1 240 essais par configuration). Le tableau publié ne donne pas d'intervalle de confiance, et la note orateur le signale.

La slide 15 précise ce que l'atelier ne montre pas : aucun modèle frontière n'a été évalué sur NÉON, et les
blocs 3 et 4 comparent chaque modèle à lui-même.

### Bloc 3. Le contexte, mesuré (22 min)

| N° | Parcours | Contenu | Source |
| --- | --- | --- | --- |
| 18 | T | Deux slides. NÉON : capture du jeu avant correction, le dépôt, le bug. Puis la tâche : où l'agent trouve l'information, ce que contrôle le programme de vérification | jour 1, « NÉON : un dépôt imparfait », et cours, module 3.1 |
| 18 bis | T | Les cinq cas de l'issue n° 1 en schémas : face, coin, sortie de la brique, jonction, tunneling | à écrire, d'après `neon/ISSUES.md` |
| 19 | T | Le protocole : 16 configurations, 20 exécutions chacune, trois modèles | jour 2, « L'expérience : quatre leviers croisés » |
| 20 | T | Hypothèse 1 : DeepSeek, demande négligée, `ISSUES.md` présent ou retiré du dépôt | à écrire |
| 21 | T | Résultat 1 : coin corrigé dans 39 exécutions sur 40, puis dans 0 sur 40 | à écrire, d'après le tableau du module 3.1 |
| 22 | A | Hypothèse 2 : gemma, `ISSUES.md` présent, demande négligée ou ticket bien rédigé | à écrire |
| 23 | A | Résultat 2 : 0 sur 40, puis 33 sur 40 ; avec la demande négligée, gemma ouvre `ISSUES.md` dans 2 exécutions sur 80 | à écrire, d'après le module 3.1 |
| 23 bis | T | Carte des seize configurations par modèle : coin corrigé sur 20 exécutions (même représentation que la slide 30) | jour 2, « Configuration par configuration » |
| 24 | A | L'effet de chaque levier, par modèle | jour 2, « L'effet de chaque levier » |
| 25 | T | Ce que la campagne établit | jour 2, « Quatre leviers, quatre effets », adaptée |

Les deux hypothèses portent sur les configurations sans sonde, les deux niveaux de raisonnement confondus,
d'où 40 exécutions par case.

Sessions projetées : C2 (sans `ISSUES.md`, coin non corrigé) et C1 (avec `ISSUES.md`, l'agent lit le
fichier puis écrit cinq tests avant de corriger) pour le résultat 1 ; C3 et la première session de la paire
gemma pour le résultat 2.

La slide 25 retient deux constats. L'information lue par l'agent décide du résultat sur les cas difficiles. La
propension à chercher cette information sans y être invité varie d'un modèle à l'autre : DeepSeek ouvre
`ISSUES.md` dans 79 exécutions sur 80, gemma dans 2.

Parcours débutant : slides 18 à 21 et 25, avec 6 min de lecture de la session C1. Parcours intermédiaire : la
lecture de C1 est ramenée à 2 min pour traiter les slides 22 à 24.

### Bloc 4. Les skills, mesurés (22 min)

| N° | Parcours | Contenu | Source |
| --- | --- | --- | --- |
| 26 | D | Le contenu d'un fichier SKILL.md ; les deux façons de charger le corps ; dans les mesures, le skill est appelé par son nom. Le mécanisme de chargement est montré en V5 | jour 2, « Emplacement et anatomie » et « Ce que le modèle en voit » |
| 27 | T | Le skill `playtester` : une procédure (tests avant correction) et un catalogue d'invariants | jour 2, « Version 1 : playtester » |
| 28 | T | Le protocole : trois configurations, 20 exécutions, `ISSUES.md` et historique git retirés | jour 2, « Les skills, mesurés » |
| 29 | T | Hypothèse 3 : gemma seul corrige le coin dans 0 exécution sur 20 ; et avec `playtester` ? | à écrire |
| 30 | T | Résultat 3 : 20 sur 20 pour gemma et pour DeepSeek ; avec le skill, toutes les exécutions livrées écrivent un test avant de corriger | jour 2, « Configuration par configuration » |
| 31 | T | Hypothèse 4 : la même procédure, avec un catalogue tiré du web | à écrire |
| 32 | T | Résultat 4 : 0 sur 20 pour gemma, 12 sur 20 pour DeepSeek | jour 2, « Même procédure, autre catalogue » |
| 33 | A | Le coût, mesuré sur DeepSeek : durée médiane de 104 à 470 s, tokens en entrée multipliés par sept environ | à écrire, d'après le module 3.2 |
| 34 | A | Les tests écrits par gemma avec `playtester` : coin corrigé dans 20 exécutions, défaut du coin détecté par ses tests dans 5, un seul jeu de tests sur vingt passe sur la correction de référence | jour 2, « Juger les tests de l'agent » |
| 35 | A | qwen avec les skills : 23 exécutions sur 40 s'arrêtent au plafond de 32 768 tokens de sortie | à écrire, d'après les traces |

La slide 31 affiche les deux formulations de l'invariant du coin. Celle de `playtester` donne une condition et
une valeur : « when the ball penetrates as much on both axes, both components flip ». Celle du catalogue tiré
du web est : « the chosen reflection side must be the face the ball is actually penetrating ».

La slide 35 affiche la répartition du plus long tour de chaque exécution, en tokens de sortie.

| | moins de 8k | 8 à 16k | 16 à 24k | 24k à 32 767 | 32 768 (plafond) |
| --- | --- | --- | --- | --- | --- |
| qwen sans skill | 17 | 2 | 0 | 0 | 1 |
| qwen `playtester` | 0 | 1 | 4 | 4 | 11 |
| qwen `dynamic-playtester` | 1 | 4 | 2 | 1 | 12 |
| DeepSeek `playtester` | 0 | 11 | 5 | 4 | 0 |
| DeepSeek `dynamic-playtester` | 1 | 8 | 6 | 5 | 0 |

Question à la salle, slide 35 : « qwen échoue 23 fois sur 40 avec un skill et DeepSeek jamais. Qu'en
concluez-vous sur le skill, sur le modèle et sur nos réglages ? ». La formulation retenue est la suivante :
avec ces skills, qwen raisonne en un seul bloc avant d'agir, et dans 23 exécutions sur 40 ce bloc dépasse les
32 768 tokens fixés par tour ; DeepSeek procède de la même façon et reste juste en dessous (31 574 tokens au
maximum). Le résultat dépend donc du plafond et du niveau de raisonnement choisis autant que du skill. Deux
formulations sont à éviter, parce que les traces ne les soutiennent pas : « le skill fait échouer qwen » et
« qwen était mal installé ».

Sessions projetées : S1 et S2 pour le résultat 3, une session gemma avec `dynamic-playtester` pour le résultat
4 (à ajouter), S3 pour qwen.

Parcours débutant : slides 26 à 32, avec la lecture de S2 (l'agent suit le catalogue test par test).
Parcours intermédiaire : la slide 26 est résumée en une phrase et les slides 33 à 35 sont traitées. Si le temps
manque, la slide 33 est réduite à sa phrase de titre.

### Bloc 5. Vers plus d'autonomie : hooks et délégation (18 min)

Recadré le 23 novembre 2026 : le bloc est une ouverture sur le second objectif de la slide 5 bis (confier à l'agent une part croissante de l'exécution). Les blocs 3 et 4 traitent le premier.

| N° | Parcours | Contenu | Source |
| --- | --- | --- | --- |
| 36 | T | Ce que l'autonomie demande au harnais : vérifier avant d'accepter (hook), suivre une tâche longue et la relire (sous-agents) ; une règle écrite peut ne pas être suivie | jour 3, « Constats de la veille », adaptée |
| 37 | T | Un hook est du code déclenché par le harnais à un moment donné ; exemple : relancer l'agent tant que les tests échouent | jour 3, « Tester avant de rendre la main », adaptée |
| 38 | T | Question de conception : où placer la règle « les tests passent avant que l'agent rende la main » ? | à écrire |
| 39 | T | Un essai d'octobre 2026 : ce que fait l'agent après la relance du hook | jour 3, « Exercice : la consigne du hook contre la vôtre », adaptée |
| 40 | A | La délégation : un sous-agent travaille dans un contexte neuf ; quatre rôles | jour 3, « Quatre avantages de la délégation » et « Quatre rôles, quatre panoplies » |
| 41 | A | Question ouverte : quel protocole pour mesurer l'effet de la délégation sur gemma ? | à écrire |

Question à la salle, slide 38. La salle vote entre quatre emplacements (la demande, `AGENTS.md`, un skill, un
hook) et justifie. La discussion doit faire apparaître la différence entre un texte, que le modèle peut ne pas
suivre, et un programme, que le harnais exécute dans tous les cas.

La slide 39 rapporte un essai fait sur quelques exécutions, sans campagne répétée, et elle le dit. Avec gemma
et qwen, la demande interdisait de conserver un alias de la fonction renommée et de modifier le fichier de
tests. Après la première relance du hook, l'agent laisse les tests intacts et rétablit l'alias : les tests
passent, et la demande n'est pas respectée. Le hook ne fait respecter que ce qu'il vérifie, ici des tests verts.

Question à la salle, slide 41 : « pour savoir si un planner, un coder et un reviewer améliorent les résultats
de gemma sur l'issue #1, quelle configuration témoin, quel critère et combien d'exécutions faut-il ? ».
Nous n'avons pas de résultat à montrer sur ce point, et la discussion vise à faire retrouver par la salle les
éléments du protocole vus aux blocs 3 et 4 : une configuration témoin, un programme de vérification indépendant de l'agent,
des exécutions répétées, le coût relevé.

Les workflows sont cités en une phrase à la slide 40. L'essaim n'est pas traité.

Parcours débutant : slides 36 à 39, avec 8 min de discussion sur la slide 38. Parcours intermédiaire : 10 min
sur les slides 36 à 39, 8 min sur les slides 40 et 41.

### Bloc 6. Retour à la question (13 min)

| N° | Parcours | Contenu | Source |
| --- | --- | --- | --- |
| 42 | T | Tableau de synthèse : pour chaque levier, l'effet par modèle, le coût, le statut (mesuré, essai, non mesuré) | à écrire |
| 43 | T | Retour sur la réponse de départ (même question que la slide 4) : nouveau vote, puis la réponse défendue et ses quatre conditions | à écrire |
| 44 | A | Deux exécutions de la même configuration, deux résultats : la paire gemma | à écrire, d'après les deux sessions |
| 45 | A | Productivité mesurée sur des développeurs expérimentés (METR, 2025) : +24 % prévu, +20 % ressenti, −19 % mesuré | jour 1, « Et sur de vrais développeurs ? » |
| 46 | T | Limites : une tâche, un dépôt, trois modèles, 20 exécutions par configuration ; hooks et délégation non mesurés ; aucun modèle frontière | à écrire |
| 47 | T | Recommandations | à écrire |
| 48 | T | Ressources : le cours, les données sur Zenodo, les outils trysquare et combo, le mémo | à écrire |

À la slide 43, l'animateur reprend les effectifs et les conditions notés à la slide 4 et demande qui a changé
de position, et pour quelle raison.

Recommandations de la slide 47 :

1. Placer l'information là où l'agent la lit, et vérifier dans la session qu'il l'a lue.
2. Écrire dans un skill des invariants qui nomment une condition et une valeur.
3. Lancer les tests écrits par l'agent sur une autre correction que la sienne.
4. Répéter une exécution avant de conclure sur une configuration.
5. Mesurer un skill ou un réglage sur le modèle réellement utilisé, en relevant son coût.

Parcours débutant : slides 42, 43, 46 et 47, avec les recommandations 1, 3 et 4 commentées. Parcours
intermédiaire : toutes les slides.

## Sessions enregistrées

La page `traces/` sert à la projection pendant l'atelier et à la relecture par les participants. Elle a été
régénérée le 23 novembre 2026 avec `scripts/build_traces.py` : neuf sessions, rangées dans l'ordre du deck, une
section par résultat discuté en séance. Chaque session porte une indication « à regarder » avec les numéros de
tour, relevés dans les fichiers de session. L'enquête en binôme et sa grille ont disparu.

| Section de la page | Session | Modèle et configuration | Slide du deck |
| --- | --- | --- | --- |
| Bloc 3 · Un fichier présent ou retiré | C1 | DeepSeek, demande négligée, avec `ISSUES.md` | résultat 1 |
| | C2 | DeepSeek, demande négligée, sans `ISSUES.md` | résultat 1 |
| Bloc 3 · Une demande brève ou détaillée | Paire, exécution 1 | gemma, demande négligée, avec `ISSUES.md` | résultat 2 |
| | C3 | gemma, ticket bien rédigé, avec `ISSUES.md` | résultat 2 |
| Bloc 4 · Sans skill, puis avec playtester | S1 | gemma, sans skill | résultat 3 |
| | S2 | gemma, `playtester` | résultat 3, et tests jugés sur d'autres corrections |
| Bloc 4 · La même procédure, un autre catalogue | S4 | gemma, `dynamic-playtester`, coin non corrigé (exécution 7d49f336) | résultat 4 |
| Bloc 4 · Le plafond de sortie | S3 | qwen, `playtester`, aucun fichier modifié | qwen et le plafond de sortie |
| Bloc 6 · Deux exécutions de la même configuration | Paire, exécution 2 | gemma, même configuration que l'exécution 1 | deux exécutions, deux résultats |

Retirées : l'ancienne C2 (même configuration que la session Démo, depuis renommée C2), C4 (qwen, campagne contexte) et l'ancienne S4 (DeepSeek,
`dynamic-playtester`), remplacée par une exécution de gemma. S2 sert aussi d'exemple pour les tests de l'agent :
un de ses tests échoue sur la correction de référence.

C4 est retirée pour une seconde raison. Dans la campagne contexte, 127 des 182 exécutions de qwen arrêtées
par le timeout ont le raisonnement désactivé, et les réponses de 150 tokens ou moins y mettent 130 secondes au
90e centile, contre 4 secondes pour DeepSeek chez le même fournisseur. Les scores de qwen dans cette campagne
dépendent donc de la charge du service, ce qui les rend difficiles à commenter devant une salle.

## Supports à préparer

- Le deck, au thème de `../slides/` : 48 slides, dont 21 à écrire et 27 reprises ou adaptées.
- Le mémo d'une page, imprimé en 25 exemplaires et disponible en PDF : au recto la carte du vocabulaire et les
  douze définitions, au verso les recommandations et les liens.
- La page des sessions, régénérée avec `scripts/build_traces.py` puis publiée ; son adresse figure sur la
  slide 48 et sur le mémo.
- Une copie locale de la page des sessions, pour une salle sans réseau.

## À vérifier avant de rédiger les slides

- La valeur « +24 % prévu » de la slide 45 ne figure pas dans la slide du jour 1, qui donne seulement +20 %
  (gain estimé après coup) et −19 % (temps mesuré). Elle est à reprendre de l'article
  ([arXiv:2507.09089](https://arxiv.org/abs/2507.09089)) ou à retirer.
- La session S2 : ses tests passent-ils sur la correction de référence ? La réponse décide de la session à
  ajouter pour la slide 34.
- L'image de la slide 15 : le deck du jour 1 la signale comme coupée à droite et en basse résolution.
- L'événement, la date et le lieu, pour la couverture.

## Chiffres recontrôlés

Les chiffres du plan ont été recalculés le 23 novembre 2026 à partir de `measures.json` et des sessions de
`../evaluation-acte3/resultats/`, sans passer par les tableaux du cours.

| Slide | Chiffre | Résultat du recalcul |
| --- | --- | --- |
| 21 | DeepSeek, demande négligée, sans sonde : coin 39/40 avec `ISSUES.md`, 0/40 sans | confirmé (19/20 et 0/20 avec le raisonnement désactivé) |
| 23 | gemma, avec `ISSUES.md`, sans sonde : coin 0/40 avec la demande négligée, 33/40 avec le ticket bien rédigé | confirmé |
| 23, 25 | `ISSUES.md` lu avec la demande négligée : gemma 2 exécutions sur 80, DeepSeek 79 | confirmé (appels `read` sur le fichier) |
| 30, 32 | coin avec `playtester` : gemma 20/20, DeepSeek 20/20 ; avec `dynamic-playtester` : 0/20 et 12/20 | confirmé |
| 33 | DeepSeek : durée médiane 104 s puis 470 s ; tokens en entrée 171 234 puis 1 178 850 en médiane, soit un facteur 6,9 | confirmé |
| 34 | gemma avec `playtester` : défaut du coin détecté dans 5 exécutions, tests sains dans 1 | confirmé |
| 35 | qwen : 11 et 12 exécutions arrêtées à 32 768 tokens, toutes avec `stopReason: length` ; répartition du tableau ; maximum de DeepSeek à 31 574 | confirmé |
| 44 | gemma, demande négligée, avec `ISSUES.md`, raisonnement désactivé : faces correctes dans 8 exécutions sur 20 | confirmé ; les deux sessions de la paire ont 6 tours chacune |
| Sessions | qwen, campagne contexte : 127 des 182 exécutions de 1 790 s ou plus ont le raisonnement désactivé ; réponses de 150 tokens ou moins à 130 s au 90e centile, contre 4 s pour DeepSeek | confirmé |

Le recalcul donne aussi les médianes de gemma dans la campagne skills, que la slide 33 peut citer à côté de
celles de DeepSeek : 276 s puis 1 082 s, 119 212 puis 1 673 896 tokens en entrée, 12,5 puis 45 tours.

## Écart relevé dans le cours

`act3-skill.md` attribue les échecs de qwen au skill. Les sessions montrent que les 23 exécutions non livrées
avec un skill s'arrêtent toutes au plafond de sortie fixé côté client, et que les 2 exécutions non livrées
sans skill ont une autre cause (`stopReason: stop`, après 1 et 135 tokens de sortie). Cet écart est à traiter
dans le dépôt du cours.

Le nombre de timeouts de qwen dans `act3-contexte.md` (181) est correct : il compte les exécutions de 1 800 s
ou plus, et le total passe à 182 avec un seuil de 1 790 s.
