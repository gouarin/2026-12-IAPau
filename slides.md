---
theme: ./theme
title: Le harnais peut-il compenser le modèle ?
info: |
  Atelier de deux heures, d’après les supports IA4Dev 2026
  de Max Beligné et Loïc Gouarin (cours Hands-on Harness).
author: Loïc Gouarin
lang: fr
colorSchema: auto
favicon: /favicon.svg
themeConfig:
  footer: Le harnais peut-il compenser le modèle ?
  authors: Loïc Gouarin · d’après IA4Dev 2026
  license: CC BY-SA 4.0
  licenseUrl: https://creativecommons.org/licenses/by-sa/4.0/deed.fr
routerMode: hash
mdc: true
editor: false
drawings:
  persist: false
fonts:
  sans: Lexend Variable
  mono: Atkinson Hyperlegible Mono Variable
  serif: Instrument Serif
  provider: none
layout: cover
---

::CoverMeta
Festival IA Pau 8 · Université de Pau et des Pays de l’Adour
::

::CoverTitle{sub="Agents de code et modèles ouverts : ce que disent les mesures" style="transform: translateY(-2rem)"}
# Le harnais peut-il<br />compenser le modèle ?
::

:::Cols{cols="1fr auto" align=end}
::Stack{gap=2}
:Rule{width="210px"}

:Author{name="Loïc Gouarin" org="CMAP / CNRS / École polytechnique"}
::
::CoverMeta
:License
4 décembre 2026
::
:::

<!--
Plan n° 1. Ouverture, 23 minutes : présentation (2 min), sondage (2 min), six slides de vocabulaire (9 min), frise (4 min), slide des deux objectifs (2 min), puis question de l’atelier et hypothèse de départ (4 min).

Annoncer le format : deux heures sans pause, pas d'ordinateur nécessaire, des questions posées à la salle toutes les dix minutes environ.

Festival IA Pau 8, vendredi 4 décembre 2026, atelier du matin de 10 h à 12 h (collège STEE de l’UPPA). Source : https://iapau.org/events/festival-ia-pau-8/
-->

---
section: Ouverture
---

# Qui suis-je ?

::::Cols{cols="5fr 4fr" gap=7 fill align=center}
:::Speaker{name="Loïc Gouarin" org="CMAP / CNRS / École polytechnique" avatar="avatar-loic" tone="blue"}
- IR en calcul scientifique au CNRS
- Co-responsable de l’équipe HPC@Maths
- Membre du groupe Calcul
- Développeur de logiciels libres
:::
:::Stack{gap=4}
::Note{tag="Formation"}
Co-formateur d’IA4Dev (octobre 2026), avec Max Beligné (PUD-GA / MSH Alpes / UGA).
::
::Note{tag="Cours"}
Auteur du cours Hands-on Harness, dont viennent les mesures présentées ici.
::
:::
::::

<!--
Plan n° 1 bis (slide ajoutée après le plan).

Se présenter en moins d’une minute : le métier (ingénieur de recherche en calcul scientifique, développement de logiciels libres), puis le lien avec le sujet.

Préciser d’où viennent les contenus : la formation IA4Dev d’octobre 2026, préparée avec Max Beligné, et le cours Hands-on Harness, en ligne. Les mesures de l’atelier ont été faites pour ce cours.
-->

---
section: Ouverture
---

# Trois questions pour commencer

:::Stack{fill center gap=4}
::Bullet{k="1" accent}
Qui a déjà utilisé un assistant de code en mode **chat** ?
::
::Bullet{k="2" accent}
Qui a déjà laissé un **agent** modifier des fichiers et lancer des commandes dans un dépôt ?
::
::Bullet{k="3" accent}
Qui a déjà écrit un `AGENTS.md`, un **skill** ou un **hook** ?
::
:::

<!--
Plan n° 3, déplacée en slide 3. Sondage à main levée, une minute par question au plus.

Compter les mains à chaque question et noter les trois nombres.

Règle de choix du parcours : si plus de la moitié de la salle lève la main à la question 2, suivre le parcours intermédiaire (les slides marquées « Pour aller plus loin » sont traitées). Sinon, suivre le parcours débutant et passer ces slides.

La question 3 indique s'il faut traiter la délégation au bloc 5.

Le résultat sert dès les slides de vocabulaire, qui suivent : si la salle suit le parcours intermédiaire, ne lire que la phrase du haut et le schéma de chacune.

Le choix peut être révisé à chaque bloc : les durées des blocs sont les mêmes dans les deux parcours.
-->

---
section: Vocabulaire
---

# LLM dense, LLM à mélange d’experts :Hint[Hugging Face]{prefix="D’après" href="https://huggingface.co/blog/moe"}

::Lead{size=lg}
Un **LLM** calcule, à partir du texte reçu, la probabilité du token suivant. Il produit un token à la fois.
::

::Stack{fill center}
<VocabFig term="llm" />
::

::::Cols{cols=3 gap=7 .mt-5}
:::Note{tag="Totaux"}
La mémoire à charger.
:::
:::Note{tag="Actifs"}
Le coût du calcul, à chaque token.
:::
:::Note{tag="Nom"}
« 552B A16B » : 16 Mds actifs.
:::
::::

<!--
Vocabulaire 1 sur 6 (slides ajoutées après le plan). Sources : cours, « Les LLM en 2026 », section « Mélange d’experts » ; jour 1, annexe « Mélange d’experts : total et actifs ».

Commencer par la phrase du haut : tout ce qui suit dans l’atelier repose sur elle. Un LLM ne fait que produire du texte, token après token. Il n’a pas de mémoire entre deux requêtes : tout ce qu’il sait de la tâche se trouve dans le texte reçu.

Lire ensuite le schéma. Chaque bloc représente une part des paramètres, et les blocs teintés sont ceux utilisés pour un token. Le dessin n’est pas à l’échelle : 2 blocs sur 32 font 6 %, la proportion réelle pour DeepSeek V4.1 Flash est de 1,5 à 3 %. Gemma et Qwen sont denses : les deux colonnes sont égales, et une trentaine de milliards de paramètres tiennent sur un GPU après quantification. DeepSeek V4.1 Flash est un MoE : 552 milliards de paramètres à charger, 8 à 16 milliards utilisés par token. Il s’utilise donc par l’intermédiaire d’un fournisseur.

Le suffixe « A<n>B » dans un nom de modèle annonce les paramètres actifs. La convention n’est pas suivie par tous les éditeurs : la fiche du modèle fait foi.

Question à la salle, si le temps le permet : « qui a déjà fait tourner un modèle sur sa propre machine ? ».
-->

---
section: Vocabulaire
---

# Tool : une fonction appelée par le modèle

::Lead{size=lg}
Un **tool** (outil) est une fonction décrite au modèle, que le harnais exécute quand le modèle l’appelle.
::

::Stack{fill center}
<ToolLoop />
::

::::Cols{cols=3 gap=7 .mt-5}
:::Note{tag="Le modèle"}
Il écrit l’appel. Il n’exécute rien.
:::
:::Note{tag="Le harnais"}
Le programme autour du modèle. Il exécute l’appel.
:::
:::Note{tag="Dans Pi"}
`read`, `bash`, `edit`, `write`.
:::
::::

<!--
Vocabulaire 2 sur 6. Sources : cours, « Premiers pas avec Pi » (les quatre outils) ; jour 1, « L’appel d’outils ».

Le point à faire passer : le modèle ne produit que du texte. Un appel de tool est un texte structuré, que le harnais reconnaît et exécute. Le modèle ne touche ni au disque ni au réseau.

« Harnais » désigne ici le programme qui entoure le modèle. Le bloc 1 en donne le détail.

Dans la suite de l’atelier, « tool » et « outil » désignent la même chose. Lire le schéma de haut en bas, flèche par flèche. Les flèches 3 et 4 sont le cœur du mécanisme : le modèle écrit l’appel, le harnais demande la permission puis exécute.

L’exemple reprend un appel de la session Démo, montrée au bloc 3 : la lecture du fichier game/neon.js. La forme exacte du JSON dépend de l’API du fournisseur.
-->

---
section: Vocabulaire
---

# RAG : des documents ajoutés au prompt :Hint[Lewis et al., 2020]{href="https://arxiv.org/abs/2005.11401"}

::Lead{size=lg}
Le **RAG** (*retrieval-augmented generation*) ajoute au prompt les documents utiles à la question.
::

::Stack{fill center}
<VocabFig term="rag" />
::

::::Cols{cols=3 gap=7 .mt-5}
:::Note{tag="Besoin"}
Le modèle ne connaît pas vos documents.
:::
:::Note{tag="Recherche"}
Un programme, sur un index préparé.
:::
:::Note{tag="Atelier"}
Aucun RAG : l’agent lit le dépôt.
:::
::::

<!--
Vocabulaire 3 sur 6. Sources : cours, « Historique » et glossaire ; Lewis et al., « Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks », 2020.

Le RAG répond à une limite du modèle : il ne connaît que ses données d’entraînement et ce qui figure dans son contexte. Le RAG place dans le contexte les documents qui manquent.

Insister sur l’étape 2 : la recherche est faite par un programme classique (un index, un moteur de recherche), pas par le modèle. Le modèle ne voit que le résultat.

Les agents de code utilisés dans l’atelier n’ont pas de RAG : l’agent explore le dépôt avec ses tools, en lisant des fichiers et en lançant des recherches. Les deux approches ont le même but, mettre la bonne information dans le contexte.
-->

---
section: Vocabulaire
---

# MCP : un protocole pour brancher des tools :Hint[modelcontextprotocol.io]{href="https://modelcontextprotocol.io"}

::Lead{size=lg}
**MCP** (*Model Context Protocol*) est un protocole ouvert qui relie un harnais à des tools fournis par d’autres programmes.
::

::Stack{fill center}
<VocabFig term="mcp" />
::

::::Cols{cols=3 gap=7 .mt-5}
:::Note{tag="Serveur"}
Un programme qui expose des tools.
:::
:::Note{tag="Client"}
Le harnais, qui relaie les appels.
:::
:::Note{tag="Coût"}
Chaque serveur occupe du contexte.
:::
::::

<!--
Vocabulaire 4 sur 6. Sources : cours, « Historique » ; jour 1, « Des formats partagés entre harnais ».

Avant MCP, chaque harnais avait sa propre façon de brancher un outil externe. Avec MCP, un serveur écrit une fois sert à tous les harnais qui implémentent le protocole.

Pour le modèle, un tool fourni par un serveur MCP ne se distingue pas d’un tool du harnais : il en reçoit la description et écrit un appel de la même façon.

Le coût : les descriptions de tous les tools de tous les serveurs branchés sont envoyées au modèle. Brancher beaucoup de serveurs remplit le contexte avant toute question.

Depuis décembre 2025, MCP est confié à l’Agentic AI Foundation, sous l’égide de la Linux Foundation.
-->

---
section: Vocabulaire
---

# Skill : une procédure chargée à la demande :Hint[agentskills.io]{href="https://agentskills.io"}

::Lead{size=lg}
Un **skill** est un dossier qui contient une procédure rédigée pour l’agent, dans un fichier `SKILL.md`.
::

::Stack{fill center}
<VocabFig term="skill" />
::

::::Cols{cols=3 gap=7 .mt-5}
:::Note{tag="Toujours"}
Le nom et la description.
:::
:::Note{tag="À la demande"}
Le corps, si la tâche le demande.
:::
:::Note{tag="Format"}
Commun à plusieurs harnais.
:::
::::

<!--
Vocabulaire 5 sur 6. Sources : cours, glossaire et module 2.2 ; dossier hands-on-harness/scripts/skills.

Un skill n’est pas du code que le harnais exécute : c’est un texte que l’agent lit. Son effet dépend donc de ce que le modèle en fait. Le bloc 4 mesure cet effet.

Le mécanisme en deux temps limite l’occupation du contexte : seule la description est présente en permanence, le corps n’est lu que si l’agent juge le skill pertinent.

Le contenu d’un fichier SKILL.md est montré au bloc 4. Ne pas le détailler ici.
-->

---
section: Vocabulaire
---

# Sous-agent : un agent lancé par un autre

::Lead{size=lg}
Un **sous-agent** est une session lancée par l’agent principal, avec son propre contexte, ses tools et son modèle.
::

::Stack{fill center}
<VocabFig term="subagent" />
::

::::Cols{cols=3 gap=7 .mt-5}
:::Note{tag="Contexte"}
La tâche, sans l’historique.
:::
:::Note{tag="Réglages"}
Ses tools, son modèle.
:::
:::Note{tag="Atelier"}
Aucune mesure : question ouverte.
:::
::::

<!--
Vocabulaire 6 sur 6. Sources : cours, glossaire et module 2.4 sur la délégation.

L’intérêt principal est de garder le contexte de l’agent principal court : les lectures et les essais du sous-agent n’y figurent pas, seule sa conclusion y revient.

La contrepartie : le sous-agent ne sait de la session que ce que la tâche lui dit. Une tâche mal rédigée donne une conclusion hors sujet.

Aucune mesure de l’atelier ne porte sur les sous-agents. Le sujet revient au bloc 5, comme question ouverte.

Transition : la slide suivante place ces termes dans le temps, sur cinq ans.
-->

---
section: Historique
---

# De la complétion aux agents autonomes : cinq ans

::Stack{fill center}
<EraTimeline :eras="[
  { year: '2021 - 22', title: 'Complétion', lines: ['Le LLM complète le code à la volée, dans l’éditeur'], tone: 'a' },
  { year: '2022 - 23', title: 'Chat', lines: ['ChatGPT ouvert au grand public', 'Prompt engineering'], tone: 'b' },
  { year: '2023 - 24', title: 'Agent', lines: ['LLM + outils : il agit au lieu de répondre', 'RAG pour la documentation interne'], tone: 'c' },
  { year: 'Fin 2024 - 25', title: 'Harnais', lines: ['MCP (fin 2024), context engineering', 'Un système qui assemble le tout, pour des tâches longues'], tone: 'd' },
  { year: 'Fin 2026 - 27 ?', title: 'Usine logicielle', lines: ['L’humain écrit spécifications et scénarios, des agents codent et valident'], tone: 'd', future: true },
]" />
::

<!--
Plan n° 5, placée après le vocabulaire, en slide 10. Source : jour 1, « Perspective historique sommaire ».

Décrire chaque étape par ce que l'utilisateur fait concrètement.
Complétion : on écrit, l'éditeur propose la fin de la ligne ou de la fonction.
Chat : on décrit un besoin dans une fenêtre de discussion et on copie le code proposé.
Agent : on décrit une tâche, le programme lit les fichiers, les modifie et lance les tests.
Harnais : le mot apparaît quand on commence à régler ce programme (règles du projet, outils, vérifications).
Usine logicielle : une projection, décrite par Shapiro en janvier 2026. Elle n'est pas un constat.

Question à la salle : « à quelle étape de la frise correspond votre pratique actuelle ? ». Faire répondre à main levée, étape par étape.

Les termes de la frise (LLM, outils, RAG, MCP) viennent d’être définis : la frise les place dans le temps. « Context engineering » désigne le travail sur ce qui entre dans le contexte du modèle ; c’est l’objet du bloc 3.

Transition : la slide suivante résume ces cinq années en deux objectifs.
-->

---
section: Historique
---

# En cinq ans, deux objectifs constants

:::::Stack{fill center gap=7}
::Lead{size=lg}
Ce qui a été ajouté autour du modèle depuis 2021 sert deux objectifs.
::

::::Cols{cols=2 gap=6 align=stretch}
:::Card{badge="1" title="Faire connaître au modèle le domaine et la façon de travailler"}
Le modèle ne connaît ni nos documents, ni notre dépôt, ni nos conventions. Il faut les placer dans son contexte.

::Detail
prompt · RAG · MCP · règles du projet · skills
::
:::
:::Card{badge="2" badgeTone=teal title="Lui confier une part croissante de l’exécution"}
L’utilisateur intervient moins souvent : le modèle lit, modifie, lance des commandes et enchaîne les étapes.

::Detail
tools · boucle de l’agent · sous-agents · vérifications automatiques
::
:::
::::

::Takeaway
Plus l’agent travaille longtemps sans intervention, plus il dépend de ce qu’il trouve dans son contexte.
::
:::::

<!--
Slide ajoutée après le plan. Elle conclut la frise et le vocabulaire. Le regroupement en deux objectifs est une lecture propre à l’atelier, sans source externe.

Objectif 1. Un modèle ne connaît que ses données d’entraînement et ce qui figure dans son contexte. Depuis cinq ans, chaque moyen ajouté sert à y placer ce qui manque : la demande rédigée (prompt), les documents (RAG), les données d’autres logiciels (MCP), les règles du projet écrites une fois dans un fichier (AGENTS.md, défini au bloc 1), les procédures (skills).

Objectif 2. À l’étape de la complétion, l’utilisateur valide chaque ligne. Avec le chat, il copie le code et lance les commandes. Avec les tools, l’agent le fait lui-même. Les sous-agents et les vérifications automatiques (les hooks, définis au bloc 5) allongent la durée pendant laquelle l’agent travaille sans intervention.

La phrase du bas relie les deux objectifs : ce que l’utilisateur ne dit plus à chaque étape, l’agent doit le trouver par lui-même. Les blocs 3 et 4 mesurent ce point : ce que change l’information fournie à un agent qui travaille seul.

Question à la salle : « dans votre pratique, lequel des deux objectifs limite le plus ce que vous confiez à un assistant ? ».

Les blocs 3 et 4 traitent l’objectif 1. Le bloc 5 ouvre sur l’objectif 2, sans mesure.

Transition : le harnais est le logiciel qui réunit ces moyens. La question de l’atelier porte sur lui.
-->

---
section: Ouverture
---

# La question de l’atelier

::::Cols{cols="5fr 4fr" gap=8 fill align=center}
:::Stack{gap=4}
::Lead
Avec des skills, des hooks et plusieurs agents, obtient-on d’un modèle éloigné de la frontière des résultats nettement meilleurs qu’en l’utilisant seul ?
::

::Note{tag="Cadre"}
Le développement logiciel : un agent corrige un bug dans un dépôt existant.
::
::Note{tag="Modèles"}
Trois modèles ouverts : Gemma 4 31B, Qwen3.8 27B, DeepSeek V4.1 Flash.
::
::Note{tag="Données"}
1 140 exécutions enregistrées, publiées sur [Zenodo](https://doi.org/10.5281/zenodo.23452689).
::
:::
:::Card{variant=soft eyebrow="Déroulé" size=sm}
1. Le harnais
2. L’écart avec les modèles frontière
3. Le contexte, mesuré
4. Les skills, mesurés
5. Vers plus d’autonomie : hooks et délégation
6. Retour à la question
:::
::::

<!--
Plan n° 2.

Lire la question telle qu'elle est écrite. Skill, sous-agent et harnais viennent d'être employés. Deux termes de la question ne figurent pas dans le vocabulaire. « Hook » : du code que le harnais exécute à un moment donné, défini au bloc 5. « Frontière » (les modèles les plus performants du moment, tous propriétaires).

Dire ce que l'atelier apporte : des mesures faites pour le cours, sur une seule tâche et trois modèles ouverts. Dire aussi ce qu'il n'apporte pas : aucune mesure sur un modèle frontière, et aucune sur les hooks ni sur les agents multiples. Ces deux derniers points seront discutés avec la salle au bloc 5.

Les 1 140 exécutions : 960 pour la campagne sur le contexte (16 configurations, 20 exécutions, 3 modèles) et 180 pour celle sur les skills (3 configurations, 20 exécutions, 3 modèles).
-->

---
section: Ouverture
---

# Votre réponse, avant les mesures

:::::Stack{fill center gap=6}
::Lead
Vote à main levée. Avec des skills, des hooks et plusieurs agents, un modèle ouvert <span class="whitespace-nowrap">donne-t-il</span> des résultats nettement meilleurs que seul ?
::

::::Cols{cols=3 gap=5 align=stretch}
:::Card{variant=soft title="Oui" center}
Le harnais améliore nettement les résultats.
:::
:::Card{variant=soft title="Non" tone=teal center}
Les résultats dépendent surtout du modèle.
:::
:::Card{variant=accent title="Cela dépend" center}
De quoi ? Citez une condition.
:::
::::

::::Cols{cols=2 gap=6}
::Note{tag="« Seul »"}
Le modèle dans un harnais minimal, avec la demande pour seule information.
::
::Note{tag="Suite"}
Les effectifs sont notés au tableau et repris à la fin de l’atelier.
::
::::
:::::

<!--
Plan n° 4. Trois minutes.

But de la slide : faire prendre position à la salle avant de montrer les mesures. La question est celle de la slide précédente.

Préciser « seul » : un modèle ne corrige pas un bug sans harnais, puisqu’il lui faut des tools. « Seul » désigne ici le harnais minimal (Pi et ses quatre tools), sans skill, sans hook, sans sous-agent, avec la demande pour seule information.

Faire voter à main levée entre les trois positions et noter les effectifs au tableau. Ils seront repris à la fin de l’atelier.

Demander à deux ou trois personnes ayant choisi « cela dépend » de citer une condition. Les noter aussi, sans les commenter : coût, type de tâche, qualité de ce qu’on écrit dans le harnais, modèle utilisé sont les réponses attendues.

Ne pas donner la réponse défendue par l’atelier à ce stade.
-->

---
layout: section
index: Bloc 1 / 6
---

::SectionHead{num="01"}
# Le harnais
::

::Agenda
- Ce qu’un harnais contient
- Les sept briques d’un harnais
- Les harnais disponibles, dont Pi
::

<!--
Bloc 1, 10 minutes. Début à 0:23.

Les termes sont définis. Ce bloc dit ce que le mot « harnais » recouvre : ce qu’un harnais contient, puis ses sept briques.

Parcours débutant : le harnais, ses briques, puis les harnais disponibles, 3 minutes chacune.
Parcours intermédiaire : 2 minutes par slide, niveaux d’usage compris, et le temps restant pour la question sur les harnais utilisés par la salle.
-->
---
section: Bloc 1 · Le harnais
deeper: true
---

# Niveaux d’usage de l’IA pour coder :Hint[Shapiro, 2026]{prefix="D’après" href="https://www.danshapiro.com/blog/2026/01/the-five-levels-from-spicy-autocomplete-to-the-software-factory/"}

::Stack{fill center}
<AutonomyLadder />
::

<!--
Plan n° 7. Parcours intermédiaire, 4 minutes. Source : jour 1, « Différents types d'utilisation de l'IA pour coder ».

L'échelle de Shapiro classe les usages selon ce que l'humain relit encore : chaque ligne, chaque modification, le résultat seulement.

Question à la salle : « à quel niveau se situe votre équipe, et qu'est-ce qui vous empêche de passer au suivant ? ». Les réponses portent en général sur la confiance dans le résultat, ce qui amène la question de la mesure traitée aux blocs 3 et 4.
-->

---
section: Bloc 1 · Le harnais
---

# Le harnais : le logiciel autour du modèle :Hint[Vivek Trivedy]{prefix="The Anatomy of an Agent Harness," href="https://www.langchain.com/blog/the-anatomy-of-an-agent-harness"}

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=2}
::Bullet{k="boucle" badge=tag size=sm}
La boucle agentique : appel au modèle, exécution du tool, relecture
::
::Bullet{k="cfg" badge=tag size=sm}
Un fichier de configuration : modèles disponibles, permissions accordées
::
::Bullet{k="md" badge=tag size=sm}
Un `AGENTS.md` ou `CLAUDE.md` qui porte les règles du projet
::
::Bullet{k="skills" badge=tag size=sm}
Un répertoire de skills, chargés à la demande
::
::Bullet{k="hooks" badge=tag size=sm}
Des scripts qui interceptent les actions de l’agent
::
:::

:::Stack{gap=4}
::Card{variant=accent center}
Un harnais se construit, se débogue et se répare **comme n’importe quel logiciel** : des fichiers modifiés, des tests, des commits.
::
::Note{tag="Weng"}
Par rapport à « agent = LLM + mémoire + outils + planification », le harnais ajoute les boucles de travail, l’évaluation, les permissions et l’état qui persiste. <span class="muted">([Lilian Weng](https://lilianweng.github.io/posts/2026-07-04-harness/), juillet 2026)</span>
::
:::
::::

<!--
Plan n° 11. Source : jour 1, « Un harnais, c'est du logiciel », adaptée.

Terme détaillé : harnais, employé depuis la slide « Tool » avec le sens de « programme qui entoure le modèle ».

Terme introduit : agent, c’est-à-dire un modèle et le harnais qui exécute la boucle de la slide « Tool ».

Relier à la slide « Tool » : exécuter les appels est la première ligne de la liste. Les autres lignes sont ce que le harnais fait en plus, par exemple ajouter AGENTS.md au prompt à chaque requête.

Insister sur la carte de droite : tout ce qui est listé à gauche est fait de fichiers que l'on peut lire, modifier et versionner. C'est ce qui rend la question de l'atelier pratique : on ne peut pas modifier un modèle, on peut modifier un harnais.

Les harnais existants et celui des mesures, Pi, sont présentés deux slides plus loin.
-->

---
section: Bloc 1 · Le harnais
---

# Les sept briques d’un harnais

::Stack{fill center}
<HarnessMap />
::

<!--
Plan n° 12. Source : jour 1, « Les sept briques d'un harnais ».

Termes déjà définis : tool, MCP, skill, sous-agent. Termes introduits : AGENTS.md, hook, bac à sable.

Parcours débutant : situer les termes connus sur la carte, puis définir les deux nouveaux qui servent dans la suite.
Tools et serveurs MCP : la brique « outils ».
Skills : la brique « gestion du contexte », puisqu’un skill règle ce qui entre dans le contexte et à quel moment.
Sous-agents : la brique « délégation ».
AGENTS.md : un fichier du dépôt, ajouté au prompt à chaque requête.
Hook : du code que le harnais exécute à un moment donné, par exemple à la fin d’un tour. Il sert à la brique « vérification ».

Parcours intermédiaire : parcourir les sept briques. Le bac à sable, dans la brique « sûreté », limite ce que l’agent peut atteindre sur la machine.
-->

---
section: Bloc 1 · Le harnais
---

# Les harnais disponibles aujourd’hui

:::::Stack{fill center gap=4}
::::Cols{cols=3 gap=5 align=stretch}
:::Card{variant=soft eyebrow="Liés à un fournisseur" size=sm}
- **[Claude Code](https://github.com/anthropics/claude-code)**
  :Detail[propriétaire · modèles Claude]
- **[Codex CLI](https://github.com/openai/codex)**
  :Detail[Apache-2.0 · modèles OpenAI]
- **[Gemini CLI](https://github.com/google-gemini/gemini-cli)**
  :Detail[Apache-2.0 · modèles Gemini]
- **[Mistral Vibe](https://github.com/mistralai/mistral-vibe)**
  :Detail[Apache-2.0 · Mistral par défaut]
- **[DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness)**
  :Detail[MIT · interface web, préversion]
:::

:::Card{variant=soft eyebrow="Plateformes multi-modèles" tone=teal size=sm}
- **[Cursor](https://cursor.com)**
  :Detail[propriétaire · IDE et terminal]
- **[GitHub Copilot](https://github.com/github/copilot-cli)**
  :Detail[propriétaire · IDE et terminal]

::Detail{.mt-4}
Plusieurs fournisseurs de modèles, derrière un abonnement.
::
:::

:::Card{variant=soft eyebrow="Libres, modèles au choix" size=sm}
- **[OpenCode](https://github.com/anomalyco/opencode)**
  :Detail[MIT · terminal]
- **[Qwen Code](https://github.com/QwenLM/qwen-code)**
  :Detail[Apache-2.0 · terminal]
- **[Cline](https://github.com/cline/cline)**
  :Detail[Apache-2.0 · extension VS Code]
- **[Pi](https://github.com/earendil-works/pi)**
  :Detail[MIT · terminal]
:::
::::

:::Card{variant=accent eyebrow="Pi, le harnais de nos mesures" size=sm}
Une boucle et quatre tools : `read`, `bash`, `edit`, `write`. Le reste (skills, hooks, sous-agents) s’ajoute par des extensions, que l’on peut lire. Créé par Mario Zechner, voir [pi.dev](https://pi.dev).
:::
:::::

<!--
Slide ajoutée après le plan. Sources : jour 1, « Les harnais d’aujourd’hui », reprise ; cours, « Premiers pas avec Pi ».

Lire les trois colonnes par leur titre. La première lie le harnais à un fournisseur de modèles. La deuxième donne accès à plusieurs fournisseurs derrière un abonnement. La troisième laisse le choix du modèle, y compris un modèle ouvert servi localement ou par un centre de calcul. La liste n’est pas exhaustive et les licences sont celles relevées pour la formation IA4Dev. DeepSeek Harness (commande « dsh ») a été ajouté pour l’atelier, d’après son dépôt consulté le 23 novembre 2026 : licence MIT, interface web, architecture à plugins, état de « developer preview ». Le dépôt n’indique pas quels modèles il accepte : à vérifier avant d’affirmer qu’il est limité aux modèles DeepSeek.

Tous ces harnais exécutent la boucle de la slide « Tool ». Ils diffèrent par les briques de la slide précédente : gestion du contexte, tools fournis, permissions, choix du modèle.

Pourquoi Pi pour les mesures. Trois raisons, à donner dans cet ordre.
Il accepte n’importe quel modèle : les trois modèles ouverts de l’atelier ont pu être branchés sans passer par un fournisseur propriétaire.
Il est minimal : quatre tools et une boucle. Un skill, un hook ou un sous-agent n’existe dans une exécution que si nous l’avons ajouté. La configuration « sans rien » des mesures est donc réellement sans rien.
Il est extensible : une extension se branche sur les événements de la boucle. Les hooks du bloc 5 sont écrits ainsi.

Si quelqu’un objecte que les mesures sont faites avec Pi. Les fichiers testés ne sont pas liés à Pi : AGENTS.md, les skills et MCP sont des formats communs, et un skill ou un AGENTS.md écrits pour Pi se réutilisent tels quels dans Claude Code ou Codex. En revanche, rien ne garantit que l’effet mesuré soit le même : un harnais plus fourni apporte par défaut des éléments que Pi n’a pas.

Question à la salle : « lequel de ces harnais utilisez-vous, et avec quel modèle ? ».
-->

---
layout: section
index: Bloc 2 / 6
---

::SectionHead{num="02"}
# L’écart avec les<br />modèles frontière
::

::Agenda
- Un indice public
- Les trois modèles de l’atelier
- Un benchmark à modèles fixés
::

<!--
Bloc 2, 5 minutes. Début à 0:33. Bloc court, sans question à la salle.
-->

---
section: Bloc 2 · L’écart avec les modèles frontière
---

# Modèles propriétaires et modèles ouverts :Hint[artificialanalysis.ai, octobre 2026]{prefix="Extrait de" href="https://artificialanalysis.ai/"}

::::Cols{cols="1fr 17rem" gap=5 fill align=center}
:::Cell{fill}
<Fig src="/images/aa-index-chart.jpg" contain />
:::
:::Stack{gap=3}
::Card{variant=soft eyebrow="Indice v4.3, 10 évaluations" tone=teal size=sm}
**58** pour le meilleur modèle propriétaire. <br /> **46** pour le meilleur modèle ouvert.
::
::Note{tag="Limite"}
Aucun modèle frontière n’a été évalué sur la tâche de l’atelier. Les blocs suivants comparent chaque modèle à lui-même, avec et sans harnais.
::
:::
::::

<!--
Plan n° 15. Source : jour 1, « Sur la période actuelle ».

« Frontière » désigne les modèles en haut de ce classement. Ils sont tous propriétaires. L'indice agrège dix évaluations, dont Terminal-Bench, qui porte sur des tâches en ligne de commande.

Lire les deux nombres, puis la limite : l'atelier ne dit pas si un modèle ouvert bien équipé rejoint un modèle frontière. Il dit ce qu'un modèle ouvert gagne quand on l'équipe.

À vérifier avant l'atelier : l'image est signalée dans le deck d'origine comme coupée à droite et en basse résolution.
-->

---
section: Bloc 2 · L’écart avec les modèles frontière
---

# Les trois modèles de l’atelier :Hint[tous open weight]

:::::Stack{fill center gap=6}
::::Cols{cols=3 gap=5 align=stretch}
:::Card{eyebrow="Google" title="Gemma 4 31B" size=sm}
::Specs{w="5rem"}
- **Type** dense
- **Taille** 31B
- **Fenêtre** 256K
- **Licence** Apache 2.0
::
:::
:::Card{eyebrow="Alibaba" title="Qwen3.8 27B" size=sm}
::Specs{w="5rem"}
- **Type** dense
- **Taille** 27B
- **Fenêtre** 256K
- **Licence** Apache 2.0
::
:::
:::Card{variant=soft eyebrow="DeepSeek" tone=teal title="V4.1 Flash" size=sm}
::Specs{w="5rem"}
- **Type** MoE
- **Taille** 552B A16B
- **Fenêtre** 1M
- **Licence** MIT
::
:::
::::

::::Cols{cols=2 gap=4}
::Note{tag="Déploiement"}
gemma et qwen tiennent sur un GPU, une fois quantifiés. DeepSeek s’utilise via un fournisseur.
::
::Note{tag="Dans la suite"}
Les trois modèles sont appelés gemma, qwen et DeepSeek.
::
::::
:::::

<!--
Plan n° 16. Source : jour 2, « Deux familles de modèles », réduite aux trois modèles mesurés.

« Dense » et « MoE » ont été définis en ouverture : ne pas y revenir, sauf question. « 552B A16B » se lit 552 milliards de paramètres, dont 16 actifs par token.

Pourquoi ces trois modèles : ce sont ceux qu'un laboratoire ou une petite équipe peut utiliser sans passer par un fournisseur propriétaire. Les deux premiers tiennent sur un seul GPU. Le troisième est un modèle beaucoup plus gros, servi par un centre de calcul.

Annoncer que leurs résultats diffèrent beaucoup, et que c'est un des enseignements de l'atelier.
-->

---
section: Bloc 2 · L’écart avec les modèles frontière
---

# Les mêmes modèles dans 22 harnais :Hint[FrontierHarness Eval v1.1, novembre 2026]{href="https://github.com/frontier-harness-eval/eval"}

::::Cols{cols="2fr 3fr" gap=7 fill align=center}
:::Stack{gap=3}
::Bullet{k="5"}
Cinq modèles, dont **Kimi K3** et **DeepSeek V4.1 Flash**
::
::Bullet{k="62"}
62 tâches en ligne de commande, 4 essais par tâche et par modèle
::
::Card{variant=accent .mt-1}
À modèles fixés, le taux de réussite va de 50,6 % à 61,9 % selon le harnais.
::
::Note{tag="Lecture"}
22 configurations, 1 240 essais chacune. Dix sont nommées ; Cursor n’est pas évalué.
::
:::
:::Cell{fill}
<HarnessScatter />
:::
::::

<!--
Plan n° 17, mise à jour. Source : dépôt frontier-harness-eval/eval, tableau « Full results » de la version 1.1, publiée entre le 17 et le 20 novembre 2026 et relevée le 23. Elle remplace la version 1.0 reprise du jour 1 (un seul modèle, 30 tâches, 12 configurations).

C’est la seule source externe de ce deck qui compare des harnais à modèles fixés. Le protocole : 62 tâches, 22 configurations de harnais, 4 essais, 5 modèles servis par Baseten (GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3), soit 27 280 essais. Un des cinq modèles est aussi un des trois de l’atelier.

Lire la figure. En ordonnée, le taux de réussite, les cinq modèles confondus : de 50,6 % (Exo) à 61,9 % (ZCode). Pi est à 57,7 %, Codex CLI à 61,1 %, Claude Code à 58,9 %, GitHub Copilot CLI à 56,9 %. En abscisse, le coût par tâche réussie, au prix public des tokens : de 0,94 dollar (Codex CLI) à 1,63 dollar (Antigravity CLI). Pi est le deuxième moins cher, à 0,98 dollar.

Les points gris clair sont les douze configurations non nommées, dont trois autres profils de DSH. « DSH » est très probablement DeepSeek Harness, cité sur la slide des harnais disponibles : à vérifier avant de l’affirmer.

Si quelqu’un demande Cursor : il ne figure pas dans ce benchmark. GitHub Copilot y figure par sa version en ligne de commande.

Réserves à donner. Le tableau publié ne donne pas d’intervalle de confiance. Les taux sont agrégés sur cinq modèles : l’écart entre harnais pour un modèle donné peut différer. Le benchmark est financé par Runta, qui fournit les environnements d’exécution.

Transition : ce benchmark compare des harnais entiers. Les mesures qui suivent isolent un levier à la fois, sur une seule tâche, avec vingt exécutions par configuration.
-->

---
layout: section
index: Bloc 3 / 6
---

::SectionHead{num="03"}
# Le contexte,<br />mesuré
::

::Agenda
- La tâche et le protocole
- Hypothèse 1 : un fichier présent ou absent
- Hypothèse 2 : une demande brève ou détaillée
- Les seize configurations
- Ce que la campagne établit
::

<!--
Bloc 3, 22 minutes. Début à 0:38.

Chaque hypothèse suit la même séquence, cinq minutes environ : énoncé de la configuration, vote à main levée sur trois intervalles, deux arguments opposés, résultat, lecture du passage de session qui l'explique.

Parcours débutant : la tâche, le protocole, l'hypothèse 1 avec 6 minutes de lecture de la session C1, la carte des seize configurations, puis la synthèse.
Parcours intermédiaire : la lecture de C1 est ramenée à 2 minutes pour traiter l'hypothèse 2 et l'effet de chaque levier.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# NÉON : un casse-briques et son bug :Hint[github.com/AI-for-dev/neon]{href="https://github.com/AI-for-dev/neon"}

::::Cols{cols="5fr 4fr" gap=8 fill align=center}
:::Cell{fill}
<Fig src="/images/neon-capture.png" frame="bare" contain />
:::
:::Stack{gap=4}
::Card{variant=soft eyebrow="Le dépôt"}
Un petit casse-briques en JavaScript, sans dépendance, avec 6 tests, un `AGENTS.md` et un backlog dans `ISSUES.md`.
::
::Card{variant=accent eyebrow="Le bug, issue #1"}
La balle traverse les briques au lieu de rebondir.
::
::Note{tag="Capture"}
Le jeu avant correction, après une seconde : cinq briques détruites, aucun rebond.
::
:::
::::

<!--
Plan n° 18, première moitié. Sources : jour 1, « NÉON : un dépôt imparfait », et cours, module 3.1. La capture a été faite le 23 novembre 2026 sur le dépôt neon, avant toute correction.

Montrer la balle sur la capture : elle se trouve à l’intérieur du mur de briques, dans la deuxième rangée. Elle est entrée par le bas et a détruit cinq briques sur son passage sans changer de direction. Dans un casse-briques, elle aurait dû rebondir sur la première.

Le dépôt est volontairement imparfait : c’est le fil rouge de la formation IA4Dev. La tâche donnée à l’agent est l’issue n° 1 de son backlog.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# L’issue #1 : cinq cas à traiter :Hint[neon/ISSUES.md]{href="https://github.com/AI-for-dev/neon/blob/main/ISSUES.md"}

:::::Stack{fill center gap=6}
::::Cols{cols=5 gap=5 align=start}
:::Stack{gap=2}
<CollisionFig kind="face" />

::Criterion{n=1 title="Face"}
L’axe touché s’inverse. L’autre composante ne change pas.
::
:::
:::Stack{gap=2}
<CollisionFig kind="corner" />

::Criterion{n=2 title="Coin"}
Pénétration égale sur les deux axes : les deux s’inversent.
::
:::
:::Stack{gap=2}
<CollisionFig kind="pushout" />

::Criterion{n=3 title="Sortie"}
La balle est replacée hors de la brique, sinon le rebond se répète.
::
:::
:::Stack{gap=2}
<CollisionFig kind="seam" />

::Criterion{n=4 title="Jonction"}
Deux briques touchées en même temps : un seul rebond.
::
:::
:::Stack{gap=2}
<CollisionFig kind="tunnel" />

::Criterion{n=5 title="Tunneling"}
Entre deux images, une balle rapide saute la brique.
::
:::
::::

::Note{tag="Lecture"}
En gris, la balle arrive. En rouge, ce que la correction doit produire. L’atelier suit trois de ces cas : la face, le coin et le tunneling.
::
:::::

<!--
Slide ajoutée après le plan. Source : dépôt neon, fichier ISSUES.md, issue n° 1, qui énumère ces cinq cas. Les schémas sont faits pour l’atelier.

État de départ : frame() détruit la brique touchée et ne modifie jamais la vitesse de la balle. Seuls les murs et la raquette la font rebondir.

1. Face. L’axe où la pénétration est la plus faible désigne la face touchée. On inverse vy pour le dessus ou le dessous, vx pour un côté, et on laisse l’autre composante telle quelle.
2. Coin. Quand la pénétration est la même sur les deux axes, le choc est diagonal : les deux composantes s’inversent et la balle repart d’où elle vient.
3. Sortie. Après le rebond, la balle doit être replacée hors du rectangle de la brique. Sinon elle le chevauche encore à l’image suivante et le rebond s’inverse de nouveau.
4. Jonction. L’espace entre deux briques est de 8 px et la balle fait 14 px de diamètre : à chaque jonction, elle touche deux briques dans le même passage. Si vy est inversé deux fois, les deux inversions s’annulent et la balle traverse.
5. Tunneling. La détection compare la position avant et après le déplacement. Au niveau 6, la balle va à 710 px/s et une image peut durer 50 ms, soit 35,5 px par pas, pour 34 px à franchir (hauteur de la brique plus diamètre). La balle passe de l’autre côté sans être détectée. Il faut tester le trajet entre les deux positions : le cercle rouge marque le contact à trouver.

À retenir pour la suite : le cas 1 est le cas simple, les cas 2 et 5 sont les cas difficiles dont l’atelier montre les résultats. Le programme de vérification qui note les exécutions (slide suivante) contrôle les cinq cas ; les résultats des cas 3 et 4 figurent dans les données publiées et ne sont pas repris dans le deck.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# La tâche : ce qu’une correction complète exige

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=3}
:Eyebrow[Où l’agent trouve l’information]

::Card{variant=soft eyebrow="Dans le code" size=sm}
Un commentaire décrit le correctif de base : le rebond sur les faces.
::
::Card{variant=soft eyebrow="Dans ISSUES.md" tone=teal size=sm}
Les cas difficiles : le coin, la jonction de deux briques, le tunneling.
::
:::
:::Stack{gap=3}
:Eyebrow[Ce que contrôle le programme de vérification]{tone=teal}

::Specs{w="5.5rem"}
- **faces** sur chaque face, l’axe touché s’inverse et l’autre non
- **coin** les deux composantes de la vitesse s’inversent
- **tunneling** une balle rapide ne traverse plus la brique
- **tests** la suite compte plus de cas qu’au départ
::

::Detail
Ce programme est indépendant de l’agent. Il lance ses propres tests sur le code rendu. L’atelier en retient quatre mesures.
::
:::
::::

<!--
Plan n° 18, seconde moitié. Sources : jour 1, « NÉON : un dépôt imparfait », et cours, module 3.1.

Correspondance avec la slide précédente : « faces » est le cas 1, « coin » le cas 2, « tunneling » le cas 5. Le programme de vérification contrôle aussi la sortie de la brique et la jonction (cas 3 et 4), que le deck ne reprend pas. Le critère « tests » porte sur le travail de l’agent et non sur le jeu.

Point à faire passer : le bug a un cas simple (les faces) et des cas difficiles (le coin, le tunneling). Le cas simple est décrit dans le code, les cas difficiles ne sont décrits que dans ISSUES.md. Toute la campagne repose sur cette répartition.

La session Démo, citée sur la slide « Résultat 1 », illustre cette répartition : six tests verts, faces correctes, coin non corrigé.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# Le protocole : quatre leviers croisés :Hint[16 configurations × 20 exécutions, par modèle]

::::Cols{cols="3fr 2fr" gap=7 fill align=center}
:::Stack{gap=4}
::Matrix{size=sm left first="6.5rem"}
| levier | sans | avec |
| --- | --- | --- |
| ticket | « The ball goes through the bricks instead of bouncing. Fix that. » | une demande qui renvoie à l’issue, demande de penser aux interactions et fixe le périmètre |
| `blind` | le dépôt tel quel | ni historique git ni `ISSUES.md` |
| raisonnement | coupé | `medium` |
| sonde | aucune | un fichier de tests des cas difficiles, déposé dès le départ |
::
:::
:::Stack{gap=3}
::Note{tag="Répétition"}
Chaque configuration est exécutée 20 fois par modèle : 960 exécutions.
::
::Note{tag="Dates"}
13 et 14 octobre 2026, limite de 30 minutes par exécution.
::
::Note{tag="Données"}
Expérience, sessions et résultats bruts : [zenodo.23452689](https://doi.org/10.5281/zenodo.23452689)
::
:::
::::

<!--
Plan n° 19. Source : jour 2, « L'expérience : quatre leviers croisés ».

Dans la suite, la première demande est appelée « demande négligée » et la seconde « ticket bien rédigé ».

Expliquer le mot « levier » : un élément du contexte que l'on peut donner ou retirer à l'agent sans changer de modèle. Les quatre leviers sont croisés, d'où 16 configurations.

Les deux hypothèses qui suivent portent sur les configurations sans sonde, les deux niveaux de raisonnement confondus. Chaque case compte donc 40 exécutions.

Si quelqu'un demande pourquoi 20 exécutions : c'est un compromis entre le coût et la largeur des intervalles de confiance. La slide « L'effet de chaque levier » les montre.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# Hypothèse 1 : un fichier présent ou retiré

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=3}
::Specs{w="6rem"}
- **Modèle** DeepSeek V4.1 Flash
- **Demande** « The ball goes through the bricks instead of bouncing. Fix that. »
- **Variable** `ISSUES.md` est dans le dépôt, ou en est retiré
- **Mesure** coin corrigé, sur 40 exécutions
::

::Detail
La demande ne mentionne pas `ISSUES.md`.
::
:::
:::Stack{gap=3}
:Eyebrow[Dans chaque cas, combien d’exécutions corrigent le coin ?]

::Bullet{k="A"}
moins de 10 sur 40
::
::Bullet{k="B"}
entre 10 et 30
::
::Bullet{k="C"}
plus de 30
::
:::
::::

<!--
Plan n° 20. Slide nouvelle.

Faire voter deux fois : d'abord pour le cas où ISSUES.md est présent, puis pour le cas où il est retiré. Noter les six effectifs au tableau.

Demander un argument à une personne ayant voté A et à une personne ayant voté C pour le cas « présent ». L'argument attendu pour A : la demande ne cite pas le fichier, le modèle n'a pas de raison de l'ouvrir. Pour C : un agent explore le dépôt avant d'agir.

Ne pas trancher avant la slide suivante.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# Résultat 1 : 39 sur 40, puis 0 sur 40 :Hint[DeepSeek, demande négligée, sans sonde]

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=4}
::Matrix{size=md left first="11rem"}
| | coin corrigé |
| --- | --- |
| `ISSUES.md` dans le dépôt | :Score{v="39" of="40" hi} |
| `ISSUES.md` retiré | :Score{v="0" of="40"} |
::

::Note{tag="Faces"}
Dans les deux cas, le rebond sur les faces est correct dans presque toutes les exécutions : le commentaire du code suffit.
::
:::
:::Stack{gap=3}
:Eyebrow[Ce que montrent les sessions]{tone=teal}

::Bullet{k="C1" badge=tag size=sm}
Tour 2 : l’agent ouvre `ISSUES.md` sans qu’on le lui demande. Tours 4 et 5 : il écrit 5 tests. Tour 6 : il les voit échouer. Tour 7 : il corrige.
::
::Bullet{k="Démo" badge=tag size=sm}
Le fichier n’existe pas. L’agent corrige ce que décrit le commentaire du code et s’arrête quand les 6 tests passent.
::

::Takeaway
DeepSeek ouvre `ISSUES.md` dans 79 exécutions sur 80. Sans ce fichier, il n’a aucun moyen de connaître le cas du coin.
::
:::
::::

<!--
Plan n° 21. Slide nouvelle, d'après le module 3.1. Chiffres recalculés sur les données brutes.

Comparer au vote. Le résultat contredit en général ceux qui pensaient qu'un bon modèle « devine » les cas limites : il ne les devine pas, il les lit.

Parcours débutant : ouvrir la session C1 et montrer les tours 2, 5, 6 et 7 (6 minutes). Faire remarquer que l'agent écrit les tests avant la correction parce que ISSUES.md le demande.
Parcours intermédiaire : commenter les deux lignes de la colonne de droite (2 minutes).

Le modèle est le même dans les deux lignes. La seule différence est un fichier de texte dans le dépôt.
-->

---
section: Bloc 3 · Le contexte, mesuré
deeper: true
---

# Hypothèse 2 : une demande brève ou détaillée

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=3}
::Specs{w="6rem"}
- **Modèle** Gemma 4 31B
- **Dépôt** `ISSUES.md` est présent dans les deux cas
- **Variable** la demande négligée, ou le ticket bien rédigé, qui renvoie à l’issue
- **Mesure** coin corrigé, sur 40 exécutions
::
:::
:::Stack{gap=3}
:Eyebrow[Dans chaque cas, combien d’exécutions corrigent le coin ?]

::Bullet{k="A"}
moins de 10 sur 40
::
::Bullet{k="B"}
entre 10 et 30
::
::Bullet{k="C"}
plus de 30
::
:::
::::

<!--
Plan n° 22. Parcours intermédiaire. Slide nouvelle.

Même séquence que pour l'hypothèse 1. La salle vient de voir que DeepSeek ouvre le fichier de lui-même : beaucoup vont supposer que gemma fait de même avec la demande négligée.

Demander : « qu'est-ce qui pourrait différer entre gemma et DeepSeek dans cette situation ? ».
-->

---
section: Bloc 3 · Le contexte, mesuré
deeper: true
---

# Résultat 2 : 0 sur 40, puis 33 sur 40 :Hint[gemma, ISSUES.md présent, sans sonde]

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=4}
::Matrix{size=md left first="11rem"}
| | coin corrigé |
| --- | --- |
| demande négligée | :Score{v="0" of="40"} |
| ticket bien rédigé | :Score{v="33" of="40" hi} |
| ticket bien rédigé, `ISSUES.md` retiré | :Score{v="0" of="40"} |
::
:::
:::Stack{gap=3}
:Eyebrow[ISSUES.md ouvert avec la demande négligée, sur 80 exécutions]{tone=teal}

::Matrix{size=sm left first="6rem"}
| modèle | exécutions |
| --- | --- |
| gemma | :Score{v="2" of="80"} |
| qwen | :Score{v="58" of="80"} |
| DeepSeek | :Score{v="79" of="80"} |
::

::Takeaway
Le ticket n’apprend rien à gemma sur le coin. Il l’envoie lire le fichier qui le décrit.
::
:::
::::

<!--
Plan n° 23. Parcours intermédiaire. Slide nouvelle, d'après le module 3.1. Chiffres recalculés sur les données brutes.

La troisième ligne du tableau de gauche est la vérification : avec le ticket bien rédigé et sans le fichier, gemma revient à 0 sur 40. C'est bien la lecture du fichier qui produit le résultat.

Le tableau de droite explique la différence entre les modèles. Avec la demande négligée, gemma n'ouvre ISSUES.md que dans 2 exécutions sur 80, DeepSeek dans 79.

Sessions, section « Une demande brève ou détaillée » de la page : l’exécution 1 de la paire (gemma, demande négligée, n’ouvre pas ISSUES.md, coin non corrigé) et C3 (gemma, ticket bien rédigé, ouvre ISSUES.md au tour 2, coin corrigé).

Conséquence pratique : le même ticket est décisif pour gemma et ne change rien au coin pour DeepSeek, qui a déjà lu le fichier.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# Les seize configurations, modèle par modèle :Hint[coin corrigé, sur 20 exécutions]

::Stack{fill center}
<Heatmap
  :groups="['gemma-4-31b', 'qwen-3.8-27b', 'DeepSeek-V4.1-Flash']"
  :notes="['faces : 267/320', 'faces : 226/320', 'faces : 315/320']"
  :row-groups="['Demande négligée', 'Ticket bien rédigé']"
  :row-labels="['ISSUES.md', 'blind']"
  :col-groups="['raisonnement off', 'medium']"
  :col-labels="['sans', 'sonde']"
  :values="[
    [[0, 12, 0, 19], [0, 10, 0, 17], [16, 17, 17, 17], [0, 16, 0, 19]],
    [[12, 16, 4, 18], [0, 10, 0, 20], [9, 16, 8, 15], [1, 13, 1, 16]],
    [[19, 20, 20, 20], [0, 20, 0, 20], [20, 20, 19, 20], [5, 20, 4, 20]],
  ]"
/>
::

::Takeaway{.mt-5}
Sans `ISSUES.md` ni sonde, le coin est corrigé dans 0 à 5 exécutions sur 20. Avec la sonde, dans 10 à 20, chez les trois modèles.
::

<!--
Slide ajoutée après le plan. Source : jour 2, « Configuration par configuration », reprise avec ses valeurs. Elles concordent avec les chiffres recontrôlés du plan : 19 + 20 = 39 sur 40 pour DeepSeek, 16 + 17 = 33 sur 40 pour gemma.

Expliquer la lecture d’une case : le nombre d’exécutions, sur 20, où le coin est corrigé. Les lignes donnent la demande et l’état du dépôt (« ISSUES.md » : le dépôt tel quel ; « blind » : sans ISSUES.md ni historique git). Les colonnes donnent le niveau de raisonnement et la présence de la sonde. Sous chaque modèle, le nombre d’exécutions où le rebond sur les faces est correct, sur 320.

Retrouver sur la carte les résultats déjà vus.
Résultat 1 : DeepSeek, demande négligée, sans sonde. Ligne « ISSUES.md » : 19 et 20. Ligne « blind » : 0 et 0.
Résultat 2 (non montré en parcours débutant) : gemma, sans sonde. Demande négligée : 0 partout. Ticket bien rédigé avec ISSUES.md : 16 et 17.

Deux lectures d’ensemble. Les colonnes « sonde » sont réussies chez les trois modèles, quelle que soit la ligne. Les lignes « blind » sans sonde restent entre 0 et 5 : sans le fichier qui décrit le coin, la formulation de la demande ne suffit pas.

Les résultats de qwen sont à lire avec prudence : le service qui le servait était saturé, et 182 exécutions ont atteint la limite de 30 minutes.

La même représentation est utilisée au bloc 4 pour les skills.
-->

---
section: Bloc 3 · Le contexte, mesuré
deeper: true
---

# L’effet de chaque levier :Hint[écart en points, 160 exécutions avec contre 160 sans]

::::Cols{cols=2 gap=6 fill content=center .effects}
:::Stack{gap=1}
:Eyebrow[La sonde fournie]

::Matrix{size=xs first="4.6rem"}
| | gemma | qwen | DeepSeek |
| --- | --- | --- | --- |
| critère | :Effect{v="12" lo="4" hi="20"} | :Effect{v="16" lo="6" hi="26"} | :Effect{v="3" lo="1" hi="6"} |
| coin | :Effect{v="59" lo="49" hi="68"} | :Effect{v="56" lo="46" hi="64"} | :Effect{v="46" lo="38" hi="53"} |
| tunneling | :Effect{v="51" lo="42" hi="59"} | :Effect{v="41" lo="31" hi="51"} | :Effect{v="32" lo="25" hi="39"} |
| tests | :Effect{v="-31" lo="-41" hi="-21"} | :Effect{v="-38" lo="-48" hi="-28"} | :Effect{v="-42" lo="-51" hi="-32"} |
::
:::
:::Stack{gap=1}
:Eyebrow[Le ticket bien rédigé]{tone=teal}

::Matrix{size=xs first="4.6rem"}
| | gemma | qwen | DeepSeek |
| --- | --- | --- | --- |
| critère | :Effect{v="7" lo="-1" hi="15"} | :Effect{v="-11" lo="-21" hi="-2"} | :Effect{v="-1" lo="-4" hi="2"} |
| coin | :Effect{v="27" lo="17" hi="38"} | :Effect{v="-1" lo="-11" hi="10"} | :Effect{v="6" lo="-4" hi="15"} |
| tunneling | :Effect{v="28" lo="18" hi="38"} | :Effect{v="6" lo="-4" hi="17"} | :Effect{v="18" lo="11" hi="26"} |
| tests | :Effect{v="34" lo="23" hi="44"} | :Effect{v="33" lo="22" hi="44"} | :Effect{v="54" lo="46" hi="63"} |
::
:::
:::Stack{gap=1}
:Eyebrow[Le raisonnement medium]

::Matrix{size=xs first="4.6rem"}
| | gemma | qwen | DeepSeek |
| --- | --- | --- | --- |
| critère | :Effect{v="17" lo="9" hi="25"} | :Effect{v="16" lo="6" hi="26"} | :Effect{v="-1" lo="-3" hi="2"} |
| coin | :Effect{v="11" lo="1" hi="22"} | :Effect{v="3" lo="-8" hi="14"} | :Effect{v="-1" lo="-10" hi="9"} |
| tunneling | :Effect{v="16" lo="6" hi="26"} | :Effect{v="25" lo="15" hi="35"} | :Effect{v="-3" lo="-11" hi="5"} |
| tests | :Effect{v="48" lo="38" hi="56"} | :Effect{v="12" lo="1" hi="23"} | :Effect{v="-4" lo="-15" hi="6"} |
::
:::
:::Stack{gap=1}
:Eyebrow[Sans ISSUES.md ni historique (blind)]{tone=teal}

::Matrix{size=xs first="4.6rem"}
| | gemma | qwen | DeepSeek |
| --- | --- | --- | --- |
| critère | :Effect{v="3" lo="-4" hi="11"} | :Effect{v="8" lo="-3" hi="17"} | :Effect{v="-2" lo="-5" hi="1"} |
| coin | :Effect{v="-23" lo="-33" hi="-12"} | :Effect{v="-23" lo="-34" hi="-12"} | :Effect{v="-43" lo="-51" hi="-35"} |
| tunneling | :Effect{v="-16" lo="-26" hi="-5"} | :Effect{v="-10" lo="-21" hi="0"} | :Effect{v="-29" lo="-37" hi="-22"} |
| tests | :Effect{v="-5" lo="-16" hi="6"} | :Effect{v="-2" lo="-12" hi="9"} | :Effect{v="-23" lo="-33" hi="-13"} |
::
:::
::::

::Note
Le trait est l’intervalle à 95 %, obtenu par rééchantillonnage. Point plein : l’intervalle exclut zéro. Point creux : rien à conclure. « critère » désigne le rebond sur les faces.
::

<!--
Plan n° 24. Parcours intermédiaire. Source : jour 2, « L'effet de chaque levier », reprise telle quelle.

Expliquer la lecture d'une case : l'écart, en points de pourcentage, entre les 160 exécutions qui ont le levier et les 160 qui ne l'ont pas. Un point plein signifie que l'intervalle à 95 % exclut zéro.

Trois lectures à proposer.
La sonde est le seul levier qui améliore le coin chez les trois modèles. En contrepartie, l'agent n'écrit plus ses propres tests (ligne « tests », de 31 à 42 points en moins).
Le raisonnement aide gemma et qwen et ne change rien pour DeepSeek.
Le ticket bien rédigé fait baisser le critère de 11 points chez qwen. Les résultats de qwen dans cette campagne sont à lire avec prudence : le service qui le servait était saturé, et 182 exécutions ont atteint la limite de 30 minutes.

Ne pas chercher à commenter les seize lignes.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# Ce que la campagne sur le contexte établit

::::Cols{cols=2 gap=5 fill content=center}
:::Card{badge="1" title="L’information lue décide des cas difficiles" size=sm}
Le coin est corrigé quand l’agent a lu `ISSUES.md` ou la sonde, et presque jamais sinon.

::Detail
DeepSeek, demande négligée : 39 sur 40 avec le fichier, 0 sur 40 sans.
::
:::
:::Card{badge="2" title="Les modèles ne cherchent pas l’information de la même façon" size=sm}
Avec la demande négligée, DeepSeek ouvre `ISSUES.md` dans 79 exécutions sur 80, qwen dans 58, gemma dans 2.

::Detail
Un levier mesuré sur un modèle ne dit rien de son effet sur un autre.
::
:::
:::Card{badge="3" badgeTone=teal title="La sonde aide les trois modèles" size=sm}
Avec elle, le coin est réussi dans **79 %**, **78 %** et **100 %** des exécutions.

::Detail
En échange, l’agent n’écrit plus ses tests : 31 à 42 points en moins. Sur un vrai ticket, personne ne fournit la sonde.
::
:::
:::Card{badge="4" badgeTone=teal title="Le cas simple ne sépare pas les configurations" size=sm}
Le rebond sur les faces est réussi dans 315 exécutions sur 320 pour DeepSeek, quelle que soit la configuration.

::Detail
Les leviers se lisent sur le coin, le tunneling et les tests ajoutés.
::
:::
::::

<!--
Plan n° 25. Source : jour 2, « Quatre leviers, quatre effets », adaptée.

Parcours débutant : commenter les cartes 1 et 2 seulement.

Carte 1 : c'est la réponse à l'hypothèse 1. Carte 2 : c'est la raison pour laquelle on ne peut pas transposer un résultat d'un modèle à l'autre.

Transition vers le bloc 4 : la sonde aide tout le monde, mais elle suppose que quelqu'un a déjà écrit les tests des cas difficiles. Peut-on obtenir le même résultat avec une procédure écrite une fois, sans donner les tests ? C'est la question des skills.
-->

---
layout: section
index: Bloc 4 / 6
---

::SectionHead{num="04"}
# Les skills,<br />mesurés
::

::Agenda
- Le contenu d’un fichier SKILL.md
- Hypothèse 3 : une procédure de test
- Hypothèse 4 : la même procédure, un autre catalogue
- Le coût, les tests de l’agent, le cas de qwen
::

<!--
Bloc 4, 22 minutes. Début à 1:00.

Parcours débutant : toutes les slides sans la mention « Pour aller plus loin », avec la lecture de la session S2 après le résultat 3.
Parcours intermédiaire : la slide sur l'anatomie d'un skill est résumée en une phrase, et les trois slides d'approfondissement sont traitées. Si le temps manque, la slide sur le coût est réduite à son titre.
-->

---
section: Bloc 4 · Les skills, mesurés
---

# Le contenu d’un fichier SKILL.md :Hint[agentskills.io]{href="https://agentskills.io"}

::::Cols{cols="5fr 4fr" gap=7 fill align=center}
:::Stack{gap=2 .code-sm}
:Eyebrow[skills/revue-rapide/SKILL.md]{tone=quiet code}

```markdown
---
name: revue-rapide
description: Relit les modifications en cours
  et signale les erreurs probables.
---

# Revue rapide

1. Lancer `git diff` et lire chaque fichier modifié.
2. Vérifier que les tests couvrent la modification.
3. Rendre une liste de remarques, une par ligne.
```
:::
:::Stack{gap=4}
::Card{variant=soft eyebrow="L’en-tête" size=sm}
Le **nom** et la **description** : la seule partie envoyée au modèle à chaque requête.
::
::Card{variant=soft eyebrow="Deux façons de charger le corps" tone=teal size=sm}
Le modèle décide de l’ouvrir, d’après la description. Ou l’utilisateur l’appelle par son nom.
::
::Note{tag="Dans nos mesures"}
Le skill est appelé par son nom. La décision de le charger n’est pas mesurée.
::
:::
::::

<!--
Plan n° 26. Sources : jour 2, « Emplacement et anatomie » et « Ce que le modèle en voit », fusionnées et réduites.

Le mécanisme (description à chaque requête, corps à la demande) a été montré en ouverture, slide « Skill ». Cette slide montre le fichier lui-même.

Parcours débutant : lire l’exemple. Un skill est un texte qui décrit une façon de travailler. Il n’y a pas de code à écrire.
Parcours intermédiaire : une phrase suffit, puis passer à la slide suivante.

Comparaison à donner à l’oral : AGENTS.md entre dans le prompt à chaque requête, un skill n’y entre en entier que lorsqu’il est chargé.

Point utile pour la suite : dans les mesures, le skill est appelé par son nom. On mesure donc l’effet de la procédure une fois chargée. La capacité du modèle à décider de la charger reste hors du champ des mesures.
-->

---
section: Bloc 4 · Les skills, mesurés
---

# Le skill playtester : une procédure et un catalogue :Hint[hands-on-harness/scripts/skills]{href="https://github.com/AI-for-dev/hands-on-harness/tree/main/scripts/skills"}

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=3}
:Eyebrow[La procédure]{tone=quiet}

::Bullet{k="1"}
**Composant** : la fonction du symptôme, les valeurs limites du jeu
::
::Bullet{k="2"}
**Sélection** : toutes les entrées du catalogue qui concernent ce composant
::
::Bullet{k="3"}
**Tests rouges** : un test par entrée, lancé pour le voir échouer
::
::Bullet{k="4"}
**Vérification** : la correction, puis tous les tests
::
:::
:::Stack{gap=4}
::Card{variant=soft eyebrow="Le catalogue" size=sm}
Les bugs connus des casse-briques. Chaque entrée a sa cause et son **invariant**, c’est-à-dire ce que le test doit vérifier.
::
::Card{variant=teal eyebrow="L’entrée du coin" tone=teal size=sm}
« when the ball penetrates as much on both axes, both components flip »
::
::Note{tag="Réserve"}
Nous avons écrit ce catalogue en connaissant `ISSUES.md`.
::
:::
::::

<!--
Plan n° 27. Source : jour 2, « Version 1 : playtester », sans les exercices.

Le skill a deux parties, et la distinction servira à l'hypothèse 4. La procédure dit dans quel ordre travailler : écrire les tests d'abord, les voir échouer, corriger ensuite. Le catalogue apporte la connaissance du domaine : la liste des cas où un casse-briques se trompe.

Lire l'invariant du coin. Il donne une condition (la balle pénètre autant sur les deux axes) et une valeur (les deux composantes s'inversent). Un test peut en être tiré directement.

Lire la réserve : ce catalogue a été écrit par des personnes qui connaissaient la réponse. La mesure dit ce qu'apporte un bon catalogue, elle ne dit pas qu'il est facile d'en écrire un.
-->

---
section: Bloc 4 · Les skills, mesurés
---

# Le protocole : trois configurations :Hint[20 exécutions par configuration et par modèle]

::::Cols{cols="3fr 2fr" gap=7 fill align=center}
:::Stack{gap=4}
::Matrix{size=sm left first="10rem"}
| configuration | ce que reçoit l’agent |
| --- | --- |
| `nothing` | la demande négligée seule |
| `playtester` | le skill `playtester`, puis la demande |
| `dynamic_playtester` | le skill `dynamic-playtester`, puis la demande |
::

::Card{variant=soft eyebrow="Dans les trois cas" size=sm}
Ni `ISSUES.md` ni historique git : l’agent serait sinon noté sur ce qu’il a recopié.
::
:::
:::Stack{gap=3}
::Note{tag="Modèles"}
gemma (raisonnement `high`), qwen et DeepSeek (`medium`), servis par GRICAD.
::
::Note{tag="Date"}
17 octobre 2026, 180 exécutions.
::
::Note{tag="Plafond"}
32 768 tokens de sortie par tour, fixés dans notre configuration.
::
:::
::::

<!--
Plan n° 28. Source : jour 2, « Les skills, mesurés », adaptée.

La configuration « nothing » est celle où DeepSeek obtenait 0 sur 40 au bloc précédent : la demande négligée, sans le fichier qui décrit le coin. C'est la situation la plus défavorable.

Signaler le plafond de 32 768 tokens de sortie par tour. Il n'a l'air de rien ici, il explique un des résultats du bloc (le cas de qwen).

Le niveau de raisonnement n'est pas le même pour gemma et pour les deux autres modèles. Les comparaisons se font donc à l'intérieur d'un modèle, entre configurations.
-->

---
section: Bloc 4 · Les skills, mesurés
---

# Hypothèse 3 : une procédure de test, sans le ticket

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=4}
::Specs{w="6rem"}
- **Modèle** Gemma 4 31B
- **Demande** la demande négligée, sans `ISSUES.md`
- **Variable** sans skill, ou avec `playtester`
- **Mesure** coin corrigé, sur 20 exécutions
::

::Matrix{size=md left first="9rem"}
| | coin corrigé |
| --- | --- |
| sans skill | :Score{v="0"} |
| avec `playtester` | **?** |
::
:::
:::Stack{gap=3}
:Eyebrow[Avec le skill, combien d’exécutions corrigent le coin ?]

::Bullet{k="A"}
moins de 5 sur 20
::
::Bullet{k="B"}
entre 5 et 15
::
::Bullet{k="C"}
plus de 15
::
:::
::::

<!--
Plan n° 29. Slide nouvelle.

Rappeler ce que la salle sait de gemma : c'est le modèle qui n'ouvre presque jamais un fichier qu'on ne lui a pas indiqué. Sans skill, il corrige le coin dans 0 exécution sur 20.

Faire voter, noter les trois effectifs, demander un argument pour A et un pour C.
Argument attendu pour A : un modèle de 31 milliards de paramètres ne suivra pas une procédure en quatre étapes jusqu'au bout.
Argument attendu pour C : le catalogue contient la réponse.
-->

---
section: Bloc 4 · Les skills, mesurés
---

# Résultat 3 : le coin corrigé dans 20 exécutions sur 20 :Hint[réussites, sur 20 exécutions]

::Stack{fill center}
<Heatmap
  :groups="['gemma-4-31b', 'qwen-3.8-27b', 'DeepSeek-V4.1-Flash']"
  :notes="['20 exécutions livrées', 'avec skill : 9 et 8 livrées', '20 exécutions livrées']"
  :row-groups="['Configuration']"
  :row-labels="['nothing', 'playtester', 'dynamic']"
  :col-groups="['la correction', 'ses tests']"
  :col-labels="['faces', 'coin', 'tunnel']"
  :values="[
    [[14, 0, 0, 4, 0, 0], [20, 20, 17, 5, 5, 8], [16, 0, 12, 8, 1, 4]],
    [[17, 0, 0, 0, 0, 0], [9, 9, 8, 9, 9, 7], [5, 4, 1, 7, 4, 1]],
    [[20, 0, 0, 0, 0, 0], [20, 20, 19, 20, 20, 18], [20, 12, 17, 20, 10, 17]],
  ]"
/>
::

::Takeaway{.mt-5}
Sans skill, aucun modèle ne corrige le coin. Avec `playtester`, gemma et DeepSeek le corrigent dans 20 exécutions sur 20, sans `ISSUES.md` ni sonde.
::

<!--
Plan n° 30. Source : jour 2, « Configuration par configuration ». Chiffres recalculés sur les données brutes.

Lire d'abord la ligne « nothing », colonne « coin » : 0, 0, 0. Puis la ligne « playtester » : 20 pour gemma, 9 pour qwen, 20 pour DeepSeek. Ne regarder pour l'instant que les trois colonnes de gauche de chaque groupe (la correction). Les colonnes de droite (les tests de l'agent) et la ligne « dynamic » viennent ensuite.

Autre résultat, visible dans les sessions : sans skill, aucune exécution n'écrit un test avant de modifier le code. Avec le skill, toutes les exécutions livrées le font.

Dire que qwen sera traité à part : avec un skill, il ne livre que 9 puis 8 exécutions sur 20.

Parcours débutant : ouvrir la session S2 (gemma avec playtester, 32 tours). Montrer, des tours 4 à 23, que l’agent prend les entrées du catalogue une par une et écrit un test pour chacune, puis qu’il corrige au tour 24. La session S1, à côté sur la page, montre le même modèle sans skill : il corrige au tour 4, avant d’avoir lu les tests.

C'est le résultat qui répond « oui » à la question de l'atelier. Les trois slides suivantes en donnent les conditions.
-->

---
section: Bloc 4 · Les skills, mesurés
---

# Hypothèse 4 : la même procédure, un autre catalogue

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=3}
:Eyebrow[L’invariant du coin, dans chaque catalogue]

::Card{variant=teal eyebrow="playtester, écrit à la main" tone=teal size=sm}
« when the ball penetrates as much on both axes, both components flip »
::
::Card{variant=soft eyebrow="dynamic-playtester, tiré du web" size=sm}
« the chosen reflection side must be the face the ball is actually penetrating »
::

::Detail
Les deux skills ont la même procédure en quatre étapes.
::
:::
:::Stack{gap=3}
:Eyebrow[Avec le second catalogue, combien d’exécutions de gemma corrigent le coin ?]

::Bullet{k="A"}
moins de 5 sur 20
::
::Bullet{k="B"}
entre 5 et 15
::
::Bullet{k="C"}
plus de 15, comme avec `playtester`
::
:::
::::

<!--
Plan n° 31. Slide nouvelle.

Laisser la salle lire les deux phrases. Demander : « quelle différence voyez-vous entre ces deux invariants ? ». Réponse attendue : le premier dit quoi vérifier et avec quelle valeur, le second énonce un principe sans dire comment le tester.

Faire voter, puis demander un argument à quelqu'un qui a voté C : la procédure est la même, et c'est elle qui fait écrire les tests.
-->

---
section: Bloc 4 · Les skills, mesurés
---

# Résultat 4 : 0 sur 20 pour gemma, 12 sur 20 pour DeepSeek :Hint[coin corrigé, sur 20 exécutions]

::::Cols{cols="3fr 2fr" gap=8 fill align=center}
:::Stack{gap=4}
::Matrix{size=md left first="10rem"}
| | gemma | DeepSeek |
| --- | --- | --- |
| sans skill | :Score{v="0"} | :Score{v="0"} |
| `playtester` | :Score{v="20" hi} | :Score{v="20" hi} |
| `dynamic-playtester` | :Score{v="0"} | :Score{v="12"} |
::

::Note{tag="Tunneling"}
Les deux catalogues décrivent bien ce cas, et l’écart est faible : 17 puis 12 pour gemma, 19 puis 17 pour DeepSeek.
::
:::
:::Stack{gap=4}
::Takeaway
La procédure fait écrire des tests. Le catalogue décide de ce qu’ils vérifient.
::
::Card{variant=soft size=sm eyebrow="Conséquence"}
Un invariant utile nomme une condition et une valeur que l’agent peut transformer en test exact.
::
:::
::::

<!--
Plan n° 32. Source : jour 2, « Même procédure, autre catalogue ». Chiffres recalculés sur les données brutes.

Comparer au vote. Avec le catalogue vague, gemma ne corrige plus jamais le coin, alors qu'il suit toujours la procédure et écrit toujours des tests.

Lire la note sur le tunneling : c'est le contrôle. Quand les deux catalogues décrivent bien un cas, les deux skills donnent des résultats proches. L'écart sur le coin vient donc de la formulation de l'invariant.

Session à montrer si le temps le permet : S4 (gemma avec dynamic-playtester, 20 tours). L’agent écrit un test sur le coin, tous ses tests passent, et le coin n’est pas corrigé.

Deuxième condition de la réponse : le gain dépend de ce qu'on écrit dans le harnais. Un skill mal renseigné ne fait rien gagner sur le cas qu'il décrit mal.
-->

---
section: Bloc 4 · Les skills, mesurés
deeper: true
---

# Le coût du skill playtester :Hint[médianes sur 20 exécutions]

::::Cols{cols="3fr 2fr" gap=8 fill align=center}
:::Stack{gap=3}
::Matrix{size=md left first="9rem"}
| | sans skill | avec playtester | facteur |
| --- | --- | --- | --- |
| **DeepSeek** | | | |
| durée | 104 s | 470 s | 4,5 |
| tokens en entrée | 171 000 | 1 179 000 | 6,9 |
| tours | 15,5 | 31 | 2 |
| **gemma** | | | |
| durée | 276 s | 1 082 s | 3,9 |
| tokens en entrée | 119 000 | 1 674 000 | 14 |
| tours | 12,5 | 45 | 3,6 |
::
:::
:::Stack{gap=4}
::Takeaway
Le coin passe de 0 à 20 sur 20. La durée est multipliée par 4 et les tokens en entrée par 7 à 14.
::
::Note{tag="Pourquoi"}
Chaque tour renvoie au modèle tout l’historique de la session. Le nombre de tokens en entrée croît plus vite que le nombre de tours.
::
:::
::::

<!--
Plan n° 33. Parcours intermédiaire. Slide nouvelle, d'après le module 3.2. Chiffres recalculés sur les données brutes.

Troisième condition de la réponse : le gain se paie.

Question à la salle : « à quelles conditions ce coût est-il acceptable pour vous ? ». Les réponses dépendent de qui paie les tokens (un fournisseur facturé à l'usage, ou un serveur local déjà amorti) et de la valeur de la correction.

Si le temps manque, lire le titre et la phrase encadrée, puis passer.
-->

---
section: Bloc 4 · Les skills, mesurés
deeper: true
---

# Les tests écrits par l’agent, jugés sur d’autres corrections :Hint[avec playtester, sur 20 exécutions]

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=4}
::Lead
Les tests de l’agent sont lancés sur une correction de référence complète, puis sur des corrections à qui il manque une partie.
::

::Matrix{size=md left first="12rem"}
| | gemma | DeepSeek |
| --- | --- | --- |
| coin corrigé | :Score{v="20" hi} | :Score{v="20" hi} |
| ses tests détectent l’oubli du coin | :Score{v="5"} | :Score{v="20" hi} |
| ses tests passent sur la correction de référence | :Score{v="1"} | :Score{v="16"} |
::
:::
:::Stack{gap=4}
::Card{variant=soft eyebrow="Ce que montrent les sessions de gemma" size=sm}
Dans 15 exécutions sur 20, gemma déplace la collision hors de `frame()`, puis réécrit ses tests pour appeler le nouvel emplacement.
::
::Takeaway
Un test qui passe sur la correction de l’agent peut ne rien détecter sur une autre correction.
::
:::
::::

<!--
Plan n° 34. Parcours intermédiaire. Source : jour 2, « Juger les tests de l'agent », adaptée. Chiffres recalculés sur les données brutes.

Question à poser avant d'afficher le tableau : « gemma corrige le coin dans 20 exécutions sur 20 et livre à chaque fois des tests verts. Que valent ces tests ? ».

Lire les trois lignes. La correction de gemma est juste. Ses tests, eux, suivent son code : ils passent sur sa correction, et dans 19 cas sur 20 ils échouent sur une autre correction pourtant complète. Ils ne protègent donc pas contre une régression introduite plus tard par quelqu'un d'autre.

DeepSeek, avec le même skill, écrit des tests qui détectent l'oubli du coin dans 20 exécutions sur 20.

Conséquence pratique : relire les tests écrits par l'agent en vérifiant qu'ils appellent toujours le code du symptôme. Quand on dispose d'une autre correction, les lancer dessus.
-->

---
section: Bloc 4 · Les skills, mesurés
deeper: true
---

# qwen avec un skill : 23 exécutions sur 40 arrêtées au plafond de sortie

::::Cols{cols="3fr 2fr" gap=7 fill align=center}
:::Stack{gap=2}
:Eyebrow[Le plus long tour de chaque exécution, en tokens de sortie]

::Matrix{size=sm first="11rem"}
| | < 8k | 8 à 16k | 16 à 24k | 24k à 32 767 | 32 768 |
| --- | --- | --- | --- | --- | --- |
| qwen, sans skill | 17 | 2 | 0 | 0 | 1 |
| qwen, `playtester` | 0 | 1 | 4 | 4 | **11** |
| qwen, `dynamic-playtester` | 1 | 4 | 2 | 1 | **12** |
| DeepSeek, `playtester` | 0 | 11 | 5 | 4 | 0 |
| DeepSeek, `dynamic-playtester` | 1 | 8 | 6 | 5 | 0 |
::

::Detail
32 768 tokens : le plafond de sortie par tour fixé dans notre configuration. Le maximum atteint par DeepSeek est de 31 574.
::
:::
:::Stack{gap=4}
::Card{variant=accent eyebrow="Question" size=sm}
qwen échoue 23 fois sur 40 avec un skill, DeepSeek jamais. Qu’en concluez-vous sur le skill, sur le modèle et sur nos réglages ?
::
::Note{tag="Dans les sessions"}
Les 23 tours coupés sont du raisonnement, sans appel d’outil. qwen y déroule les étapes du skill et conçoit les tests avant d’agir.
::
:::
::::

<!--
Plan n° 35. Parcours intermédiaire. Slide nouvelle, d'après les sessions. Chiffres recalculés sur les données brutes.

Laisser la salle lire le tableau, puis poser la question de la carte. Laisser venir deux ou trois réponses avant de donner la lecture retenue.

Lecture retenue : avec ces skills, qwen raisonne en un seul bloc avant d'agir, et dans 23 exécutions sur 40 ce bloc dépasse les 32 768 tokens fixés par tour. DeepSeek procède de la même façon et reste juste en dessous. Le résultat dépend donc du plafond et du niveau de raisonnement choisis autant que du skill.

Deux formulations sont à éviter, parce que les sessions ne les soutiennent pas : « le skill fait échouer qwen » et « qwen était mal installé ». Le niveau de raisonnement demandé est bien celui qui est appliqué, et le raisonnement coupé est cohérent et porte sur la tâche.

Ce que les données ne disent pas : ce qu'aurait donné qwen avec un plafond plus haut ou un niveau de raisonnement plus bas. Aucune exécution ne le teste.

Session à montrer : S3 (qwen avec playtester, aucun fichier modifié). Le tour 3 contient 32 768 tokens de raisonnement sans appel de tool.

Le plafond de sortie et le niveau de raisonnement sont des réglages du harnais. Leur effet change d'un modèle à l'autre, comme celui du ticket au bloc 3.
-->

---
layout: section
index: Bloc 5 / 6
---

::SectionHead{num="05"}
# Vers plus<br />d’autonomie
::

::Agenda
- Ce que l’autonomie demande au harnais
- Les hooks : où placer une règle ?
- Un essai sur un hook
- La délégation : quel protocole de mesure ?
::

<!--
Bloc 5, 18 minutes. Début à 1:22.

Ce bloc est une ouverture. Les blocs 3 et 4 portaient sur le premier objectif de la slide « En cinq ans, deux objectifs constants » : ce que l’agent sait du domaine et de la méthode. Celui-ci porte sur le second : ce qu’on lui confie sans contrôle intermédiaire.

Préciser « autonomie ». Dans les mesures des blocs 3 et 4, l’agent travaillait déjà seul du début à la fin d’une tâche courte. Il s’agit ici de la durée et de l’étendue de ce qu’on lui laisse faire sans qu’un humain vérifie en cours de route.

Ce bloc ne présente aucune campagne de mesure. Les hooks ont fait l’objet d’essais sur quelques exécutions, la délégation d’aucune mesure. Le dire dès l’ouverture du bloc.

Parcours débutant : les quatre premières slides, avec 8 minutes de discussion sur la question « où placer une règle ? ».
Parcours intermédiaire : 10 minutes sur les hooks, 8 minutes sur la délégation.
-->

---
section: Bloc 5 · Vers plus d’autonomie
---

# Ce que l’autonomie demande au harnais

:::::Stack{fill center gap=6}
::Lead
Pour laisser l’agent travailler plus longtemps sans contrôle, le harnais reprend deux tâches de l’utilisateur.
::

::::Cols{cols=2 gap=6 align=stretch}
:::Card{badge="1" title="Vérifier avant d’accepter"}
Un **hook** : du code que le harnais exécute à un moment donné. Le modèle ne décide pas de son exécution.

::Detail
Exemple : lancer les tests quand l’agent annonce qu’il a fini.
::
:::
:::Card{badge="2" badgeTone=teal title="Suivre une tâche longue et la relire"}
Des **sous-agents** : chacun reçoit une tâche, un contexte neuf et des tools restreints.

::Detail
Exemple : un agent écrit le code, un autre le relit.
::
:::
::::

::::Cols{cols=2 gap=6}
::Note{tag="Pourquoi du code"}
Une règle écrite dans `AGENTS.md` ou dans un skill est un texte : le modèle peut ne pas la suivre.
::
::Note{tag="Statut"}
Un essai sur les hooks, aucune mesure sur la délégation.
::
::::
:::::

<!--
Plan n° 36, réécrite. Source : jour 3, « Constats de la veille », adaptée, et slide « En cinq ans, deux objectifs constants ».

Rappeler les deux objectifs de l’ouverture. Les blocs 3 et 4 ont traité le premier. Ce bloc ouvre sur le second : confier à l’agent une part plus grande de l’exécution.

Carte 1. Quand l’utilisateur suit l’agent, c’est lui qui lance les tests avant d’accepter une modification. S’il ne suit plus, cette vérification doit être faite sans lui. Un hook est un programme déclenché par le harnais sur un événement (avant l’exécution d’une commande, après la modification d’un fichier, à la fin d’un tour). Il s’exécute que le modèle le veuille ou non.

Note « Pourquoi du code ». Relier aux blocs précédents. Au bloc 3, gemma n’ouvrait pas ISSUES.md alors que le fichier était dans le dépôt. Dans la session Démo, le modèle cite AGENTS.md et en applique une règle : la règle était suivie cette fois-là. Une règle écrite est suivie avec une certaine fréquence, qui dépend du modèle. Un agent laissé seul ne peut pas reposer sur elle.

Carte 2. « Sous-agent » a été défini en ouverture. L’intérêt pour l’autonomie : le contexte de l’agent principal reste court sur une tâche longue, et un relecteur automatique remplace une relecture humaine intermédiaire.
-->

---
section: Bloc 5 · Vers plus d’autonomie
---

# Un exemple de hook : lancer les tests avant de rendre la main

:::::Stack{fill center gap=5}
::::Cols{cols=3 gap=5}
::Criterion{n=1 title="Observer"}
Après chaque modification de fichier par l’agent, le hook note que le code a changé.
::
::Criterion{n=2 title="Attendre"}
Quand l’agent annonce qu’il a fini, le hook intervient si le code a changé.
::
::Criterion{n=3 title="Vérifier"}
`npm test` est lancé **par le harnais**, et non par le modèle.
::
::::

::::Cols{cols=2 gap=5}
::Card{variant=teal eyebrow="Tests verts" tone=teal size=sm}
La main revient à l’utilisateur.
::
::Card{variant=accent eyebrow="Tests rouges" size=sm}
La sortie de l’échec est renvoyée au modèle, et l’agent reprend le travail.
::
::::

::::Cols{cols=2 gap=5}
::Note{tag="3 relances au plus"}
Sans compteur, la relance peut tourner sans fin.
::
::Note{tag="3 000 caractères"}
Seule la fin de la sortie des tests est renvoyée : ce qui revient au modèle se paie en tokens.
::
::::
:::::

<!--
Plan n° 37. Source : jour 3, « Tester avant de rendre la main », adaptée (les noms d'événements propres à Pi sont retirés).

Décrire le fonctionnement en trois temps, puis les deux issues.

Dans la session Démo du bloc 3, c'est le modèle qui avait décidé de lancer « npm test ». Ici, les tests sont lancés dans tous les cas, même si le modèle n'y pense pas.

Les deux notes du bas sont des détails de conception qui comptent : une limite au nombre de relances, et une limite à ce qu'on renvoie au modèle.
-->

---
section: Bloc 5 · Vers plus d’autonomie
---

# Où placer la règle « les tests passent avant de rendre la main » ?

::::Cols{cols=4 gap=4 fill content=center}
:::Card{badge="A" title="Dans la demande" size=sm}
« … et vérifie que `npm test` passe avant de finir. »
:::
:::Card{badge="B" title="Dans AGENTS.md" size=sm}
Une ligne dans le fichier de règles du dépôt.
:::
:::Card{badge="C" badgeTone=teal title="Dans un skill" size=sm}
Une étape « vérification » dans une procédure.
:::
:::Card{badge="D" badgeTone=teal title="Dans un hook" size=sm}
Un programme qui lance les tests à la fin de chaque tour.
:::
::::

::Note{.mt-5 tag="À discuter"}
Pour chaque emplacement : qui doit y penser, à quelle fréquence la règle est appliquée, et ce qu’elle coûte.
::

<!--
Plan n° 38. Slide nouvelle. Question de conception, 5 à 8 minutes.

Faire voter à main levée entre les quatre emplacements, puis demander à une personne par emplacement de justifier son choix.

Éléments à faire apparaître dans la discussion.
A : l'utilisateur doit y penser à chaque demande.
B : la règle est dans le prompt à chaque requête, et le modèle peut ne pas la suivre.
C : la règle n'est appliquée que si le skill est chargé.
D : la règle est appliquée dans tous les cas, au prix d'un programme à écrire et à maintenir, et des tokens des relances.

La distinction à retenir oppose un texte, que le modèle peut ne pas suivre, à un programme, que le harnais exécute dans tous les cas.

Du point de vue de l’autonomie : A, B et C supposent qu’un humain ou le modèle pense à la règle. Seul D s’applique sans eux.

Ne pas conclure que D est toujours le bon choix : la slide suivante montre ce qu'un hook ne garantit pas.
-->

---
section: Bloc 5 · Vers plus d’autonomie
---

# Un essai : ce que fait l’agent après la relance du hook :Hint[gemma et qwen, octobre 2026, quelques exécutions]

::::Cols{cols=2 gap=7 fill align=center}
:::Stack{gap=3}
::Bullet{size=sm k="1" accent}
La demande : renommer `collides` en `intersects`, **supprimer** `collides` sans laisser d’alias, **sans modifier** le fichier de tests.
::
::Bullet{size=sm k="2" accent}
Les tests importent `collides` et échouent. Le hook relance l’agent avec le message « Fix the code (not the tests) ».
::
::Bullet{size=sm k="3" accent}
L’agent laisse les tests intacts et rétablit un alias `collides`. Les tests passent.
::
:::

:::Stack{gap=4}
::Card{variant=accent eyebrow="Ce que nous avons observé" center}
Avec les deux modèles, l’alias interdit par la demande revient dès la première relance.
::
::Takeaway
Une vérification automatique garantit ce qu’elle vérifie, ici des tests verts. Le respect de la demande reste à contrôler par l’utilisateur.
::
::Note{tag="Statut"}
Un essai sur quelques exécutions, sans campagne répétée.
::
:::
::::

<!--
Plan n° 39. Source : jour 3, « Exercice : la consigne du hook contre la vôtre », adaptée.

Présenter d'abord le statut : c'est un essai fait en préparant la formation, sur quelques exécutions avec gemma et qwen. Il n'a pas la valeur des campagnes des blocs 3 et 4.

Dérouler les trois étapes. La demande et le hook se contredisent : la demande interdit l'alias, les tests exigent l'ancien nom. L'agent reçoit le message du hook en dernier et le satisfait.

Question à la salle : « qu'aurait-il fallu vérifier dans le hook pour que la demande soit respectée ? ». Réponse attendue : le hook ne connaît pas la demande. Il faudrait soit corriger les tests, soit ajouter une vérification propre à cette demande.

Lien avec le bloc 4 : comme pour le catalogue du skill, le résultat dépend de ce qu'on a écrit dans le harnais.

Conséquence pour l’autonomie : un agent laissé seul avec ce hook rend un travail aux tests verts et contraire à la demande. Ce que l’utilisateur cesse de contrôler doit figurer dans une vérification, sinon personne ne le contrôle.
-->

---
section: Bloc 5 · Vers plus d’autonomie
deeper: true
---

# La délégation : un sous-agent travaille dans un contexte neuf :Hint[hands-on-harness/scripts/agents/]{href="https://github.com/AI-for-dev/hands-on-harness/tree/main/scripts/agents"}

::Matrix{size=md left first="8rem"}
| agent | livrable | outils | ce que ses outils lui interdisent |
| --- | --- | --- | --- |
| `explorer` | une note d’impact factuelle | `read, grep, find, ls` | modifier quoi que ce soit |
| `planner` | un plan en petits pas testables | `read, grep, find, ls` | modifier quoi que ce soit |
| `coder` | le code et le test d’**un** pas | `read, grep, find, ls, edit, write` | lancer une commande |
| `reviewer` | `APPROVED` ou `CHANGES REQUESTED`, motivé | `read, grep, find, ls, verdict` | corriger ce qu’il relit |
::

::::Cols{cols=3 gap=4 .mt-5}
::Card{variant=soft title="Isoler le contexte" size=xs}
L’exploration lit dix fichiers. Seule la note qui en résulte entre dans la session principale.
::
::Card{variant=soft title="Restreindre les outils" size=xs}
Un sous-agent sans outil d’écriture ne peut pas écrire, quelle que soit la consigne.
::
::Card{variant=soft title="Séparer l’auteur du relecteur" size=xs}
Le relecteur ne connaît que le ticket, le plan et le diff.
::
::::

<!--
Plan n° 40. Parcours intermédiaire. Sources : jour 3, « Quatre avantages de la délégation » et « Quatre rôles, quatre panoplies », fusionnées.

« Sous-agent » a été défini en ouverture. Cette slide montre les quatre sous-agents du cours et ce qui les distingue : leurs tools.

Lire le tableau par la colonne de droite : chaque rôle est défini par ce que ses outils lui interdisent. C'est une contrainte du même type que le hook : elle ne dépend pas de la bonne volonté du modèle.

Les trois cartes donnent les raisons avancées pour déléguer. Les deux premières servent l’autonomie sur une tâche longue, la troisième remplace une relecture humaine intermédiaire. Ce sont des arguments de conception. Nous n'avons pas mesuré leur effet sur le taux de réussite.

Les workflows, en une phrase : l'enchaînement des quatre rôles peut être écrit dans un fichier et exécuté par le harnais, au lieu d'être conduit à la main. L'essaim, où des agents se répondent, n'est pas traité dans cet atelier.
-->

---
section: Bloc 5 · Vers plus d’autonomie
deeper: true
---

# Question ouverte : mesurer l’effet de la délégation

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=4}
::Lead
Un `planner`, un `coder` et un `reviewer` améliorent-ils les résultats de gemma sur l’issue #1 ?
::

::Note{tag="État"}
Nous n’avons pas de mesure sur ce point.
::
:::
:::Stack{gap=3}
:Eyebrow[Quel protocole proposez-vous ?]{tone=teal}

::Bullet{k="1"}
Quelle configuration témoin ?
::
::Bullet{k="2"}
Quel critère de réussite, et qui le vérifie ?
::
::Bullet{k="3"}
Combien d’exécutions ?
::
::Bullet{k="4"}
Que relever en plus du taux de réussite ?
::
:::
::::

<!--
Plan n° 41. Parcours intermédiaire. Slide nouvelle. 5 minutes de discussion.

Dire clairement qu'il n'y a pas de résultat à montrer. La discussion vise à faire retrouver par la salle les éléments du protocole vus aux blocs 3 et 4.

Réponses attendues.
1. Le même modèle seul, sur la même demande et le même dépôt. Éventuellement une seconde configuration témoin avec un skill, puisque playtester atteint déjà 20 sur 20.
2. Le programme de vérification des blocs précédents, indépendant de l'agent : faces, coin, tunneling.
3. Une vingtaine par configuration, pour que les intervalles permettent de conclure.
4. La durée et les tokens, puisque plusieurs agents multiplient les requêtes.

Si quelqu'un demande un pronostic : le dire comme une hypothèse. La délégation ne donne pas à l'agent l'information qui lui manque sur le coin. Si le planner ne lit pas ISSUES.md ou un catalogue, il est possible que rien ne change.
-->

---
layout: section
index: Bloc 6 / 6
---

::SectionHead{num="06"}
# Retour<br />à la question
::

::Agenda
- Synthèse des résultats
- Votre réponse de départ
- Limites et recommandations
::

<!--
Bloc 6, 13 minutes. Début à 1:40.

Parcours débutant : la synthèse, le retour sur l'hypothèse, les limites et les recommandations 1, 3 et 4.
Parcours intermédiaire : toutes les slides.
-->

---
section: Bloc 6 · Retour à la question
---

# Synthèse : le coin corrigé, avant et après chaque levier

::Matrix{size=sm left first="13rem"}
| levier | gemma | qwen | DeepSeek | coût | statut |
| --- | --- | --- | --- | --- | --- |
| `ISSUES.md` dans le dépôt | 0 → 0 sur 40 | 0 → 16 | 0 → 39 | un fichier à tenir à jour | mesuré |
| ticket bien rédigé | 0 → 33 sur 40 | 16 → 17 | 39 → 39 | une demande plus longue | mesuré |
| skill `playtester` | 0 → 20 sur 20 | 0 → 9 | 0 → 20 | durée × 4, tokens × 7 à 14 | mesuré |
| skill `dynamic-playtester` | 0 → 0 sur 20 | 0 → 4 | 0 → 12 | du même ordre | mesuré |
| hook de tests | | | | les relances | essai |
| délégation | | | | plusieurs agents | non mesuré |
::

::Note{.mt-5}
Lignes 1 et 2 : demande négligée, sans sonde, 40 exécutions ; le ticket est comparé avec `ISSUES.md` présent. Lignes 3 et 4 : sans `ISSUES.md`, 20 exécutions. Pour qwen, 9 et 8 exécutions livrées avec un skill.
::

<!--
Plan n° 42. Slide nouvelle. Chiffres recalculés sur les données brutes.

Lire le tableau colonne par colonne, puis ligne par ligne.

Par colonne : aucun levier n'a le même effet sur les trois modèles. gemma ne gagne rien à la présence de ISSUES.md et tout au ticket ou au skill. DeepSeek gagne tout à la présence du fichier et rien au ticket.

Par ligne : le skill playtester est le levier qui fait le plus pour gemma, et c'est aussi le plus coûteux. Le skill dynamic-playtester a la même procédure et ne fait rien gagner à gemma sur le coin.

Les deux dernières lignes sont vides : nous n'avons pas de chiffres à y mettre.
-->

---
section: Bloc 6 · Retour à la question
---

# Retour sur votre réponse de départ

::::Cols{cols="2fr 3fr" gap=8 fill align=center}
:::Stack{gap=4}
::Lead
Avec un harnais, un modèle ouvert <span class="whitespace-nowrap">donne-t-il</span> des résultats nettement meilleurs que seul ?
::
::Card{variant=accent center}
Oui, sous quatre conditions.
::
:::
:::Stack{gap=3}
::Bullet{k="1" accent}
Le gain existe : gemma passe de 0 à 20 exécutions sur 20 sur le coin, avec `playtester`.
::
::Bullet{k="2" accent}
Il tient à ce qu’on écrit dans le harnais : avec un catalogue vague, gemma revient à 0 sur 20.
::
::Bullet{k="3" accent}
Il tient au modèle et aux réglages : qwen s’arrête au plafond de sortie dans 23 exécutions sur 40.
::
::Bullet{k="4" accent}
Il se paie : durée multipliée par 4, tokens en entrée par 7 à 14.
::
:::
::::

<!--
Plan n° 43. Slide nouvelle.

Avant d'afficher la colonne de droite, reprendre les effectifs notés au tableau en ouverture et refaire le vote entre les trois positions. Demander : « qui a changé de position, et à cause de quel résultat ? ».

Reprendre ensuite les conditions que la salle avait citées au début et les comparer aux quatre de la slide. Celles qui n'y figurent pas sont à discuter : elles sont peut-être justes et hors du champ de ces mesures.

Préciser la portée du « oui » : il vaut pour le même modèle avec et sans harnais. Les mesures ne disent pas si gemma équipé rejoint un modèle frontière.
-->

---
section: Bloc 6 · Retour à la question
deeper: true
---

# Deux exécutions de la même configuration, deux résultats :Hint[gemma, demande négligée, ISSUES.md présent]

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=3}
::Matrix{size=md left first="10rem"}
| | exécution 1 | exécution 2 |
| --- | --- | --- |
| tours | 6 | 6 |
| `npm test` | 6 tests verts | 6 tests verts |
| rebond sur les faces | :Mark{v="yes"} correct | :Mark{v="no"} inversé |
| coin | :Mark{v="no"} | :Mark{v="no"} |
::

::Detail
Même modèle, même demande, même dépôt, raisonnement coupé.
::
:::
:::Stack{gap=4}
::Card{variant=soft eyebrow="Sur les 20 exécutions de cette configuration" size=sm}
Le rebond sur les faces est correct dans **8** exécutions.
::
::Takeaway
Une exécution isolée ne renseigne pas sur une configuration. Les tests du dépôt passent dans les deux cas.
::
:::
::::

<!--
Plan n° 44. Parcours intermédiaire. Slide nouvelle, d'après les deux sessions de la paire. Chiffres recalculés sur les données brutes.

Ouvrir les deux sessions de la paire côte à côte si le temps le permet. L’exécution 1 figure dans la section « Une demande brève ou détaillée » de la page, l’exécution 2 dans la dernière section. Les étapes se ressemblent jusqu'à la modification du fichier.

Deux constats. Le premier porte sur la variabilité : avec cette configuration, gemma réussit le cas simple dans 8 exécutions sur 20. Quelqu'un qui aurait essayé une fois aurait conclu « ça marche » ou « ça ne marche pas » avec la même assurance.

Le second porte sur les tests : dans l'exécution 2, les six tests du dépôt passent alors que la balle rebondit dans le mauvais sens. La suite de tests d'origine ne couvre pas le rebond sur les briques.
-->

---
section: Bloc 6 · Retour à la question
deeper: true
---

# Productivité mesurée sur des développeurs expérimentés :Hint[METR, juillet 2025]{prefix="Étude" href="https://arxiv.org/abs/2507.09089"}

::::Cols{cols=2 gap=8 fill align=center}
:::Stack{gap=4}
::Lead
16 développeurs expérimentés, sur **leurs propres dépôts open source**, 246 tâches, chacune tirée au sort : avec ou sans IA.
::

::Note{tag="Outils"}
Cursor avec Claude 3.5 et 3.7 Sonnet, début 2025. Les modèles et les harnais ont changé depuis.
::
:::

:::Stack{gap=3}
::Bullet{k="+20 %" badge=tag}
gain de temps **estimé** par les développeurs après coup
::
::Bullet{k="-19 %" badge=tag}
temps **mesuré** : ils ont été plus lents avec l’IA
::

::Takeaway{.mt-3}
L’estimation des développeurs et la mesure sont de signes opposés.
::
:::
::::

<!--
Plan n° 45. Parcours intermédiaire. Source : jour 1, « Et sur de vrais développeurs ? », adaptée.

Cette étude porte sur des humains et non sur des agents autonomes, et sur des outils de début 2025. Ses chiffres ne se transposent pas à aujourd'hui.

Ce qu'elle apporte à l'atelier est d'ordre méthodologique : les développeurs estimaient avoir gagné 20 % de temps, et la mesure montre qu'ils en ont perdu 19 %. L'impression de l'utilisateur ne remplace pas une mesure.

Lien avec la slide précédente : une exécution réussie donne la même impression de gain qu'une configuration fiable.
-->

---
section: Bloc 6 · Retour à la question
---

# Limites de ces mesures

::::Cols{cols=2 gap=6 fill content=center}
:::Card{variant=soft eyebrow="Le périmètre" size=sm}
- Une tâche : un bug, dans un dépôt de quelques fichiers
- Trois modèles ouverts, un seul harnais
- 20 exécutions par configuration
:::
:::Card{variant=soft eyebrow="Ce qui n’est pas mesuré" tone=teal size=sm}
- Les hooks : un essai sur quelques exécutions
- La délégation, les workflows, l’essaim
- Un modèle frontière sur la même tâche
:::
:::Card{variant=soft eyebrow="Les biais connus" size=sm}
- Le catalogue de `playtester` a été écrit en connaissant la réponse
- Les niveaux de raisonnement diffèrent entre gemma et les deux autres modèles
:::
:::Card{variant=soft eyebrow="Les incidents" tone=teal size=sm}
- qwen, campagne contexte : service saturé, 182 exécutions à la limite de temps
- qwen, campagne skills : plafond de sortie atteint 23 fois
:::
::::

<!--
Plan n° 46. Slide nouvelle.

Lire les quatre cartes sans les développer, sauf si une question vient.

Le point à faire passer : la réponse « oui, sous conditions » vaut pour cette tâche et ces modèles. Sur un dépôt de plusieurs centaines de fichiers, ou sur une tâche de conception, nous n'avons pas de mesure.

Les incidents sont cités parce qu'ils n'étaient pas visibles dans les tableaux de scores. Il a fallu lire les sessions pour les trouver.
-->

---
section: Bloc 6 · Retour à la question
---

# Recommandations

:::Stack{fill center gap=3}
::Bullet{k="1" accent}
Placer l’information là où l’agent la lit, et vérifier dans la session qu’il l’a lue.
::
::Bullet{k="2" accent}
Écrire dans un skill des invariants qui nomment une condition et une valeur.
::
::Bullet{k="3" accent}
Lancer les tests écrits par l’agent sur une autre correction que la sienne.
::
::Bullet{k="4" accent}
Répéter une exécution avant de conclure sur une configuration.
::
::Bullet{k="5" accent}
Mesurer un skill ou un réglage sur le modèle réellement utilisé, en relevant son coût.
::
:::

<!--
Plan n° 47. Slide nouvelle.

Rattacher chaque recommandation au résultat qui la fonde.
1. Hypothèses 1 et 2 : le coin est corrigé quand l'agent a lu ISSUES.md.
2. Hypothèse 4 : les deux formulations de l'invariant du coin.
3. Les tests de gemma : un jeu de tests sur vingt passe sur la correction de référence.
4. La paire de sessions : 8 réussites sur 20 pour la même configuration.
5. Le cas de qwen et le tableau des coûts.

Parcours débutant : commenter les recommandations 1, 3 et 4.

Ces recommandations figurent au verso du mémo.
-->

---
section: Bloc 6 · Retour à la question
---

# Ressources

::::Cols{cols=2 gap=6 fill content=center}
:::Card{eyebrow="Le cours" title="Hands-on Harness" size=sm}
Les modules sur le contexte, les skills, les hooks, la délégation, et les deux campagnes de mesure.

::Detail
[ai-for-dev.github.io/hands-on-harness](https://ai-for-dev.github.io/hands-on-harness/)
::
:::
:::Card{eyebrow="Les données" title="Zenodo" tone=teal size=sm}
Les 1 140 exécutions : sessions, modifications produites, verdicts du programme de vérification.

::Detail
[doi.org/10.5281/zenodo.23452689](https://doi.org/10.5281/zenodo.23452689)
::
:::
:::Card{variant=soft eyebrow="Les sessions de l’atelier" title="Page des sessions" size=sm}
Neuf sessions rangées dans l’ordre de l’atelier, chacune avec ce qu’il faut y regarder.

::Detail
[ADRESSE DE LA PAGE DES SESSIONS]
::
:::
:::Card{variant=soft eyebrow="Les supports de la formation" title="IA4Dev 2026" tone=teal size=sm}
Les slides des trois jours, par Max Beligné et Loïc Gouarin.

::Detail
[ai-for-dev.github.io/slides](https://ai-for-dev.github.io/slides/)
::
:::
::::

<!--
Plan n° 48. Slide nouvelle.

Indiquer que le mémo distribué reprend ces quatre adresses.

À compléter avant l'atelier : l'adresse de la page des sessions, une fois publiée.

Ouvrir les questions. S'il reste du temps, revenir sur une des slides « Pour aller plus loin » passées pendant l'atelier, au choix de la salle.
-->
