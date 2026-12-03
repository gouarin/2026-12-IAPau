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
  authors: Loïc Gouarin · Festival IA Pau 2026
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

::CoverTitle{sub="ce que disent les mesures"}
# Un harnais peut-il améliorer les résultats d’un modèle ?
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
Temps écoulé : 0:00 → 0:01.

Plan n° 1. Présentation et cadre, 2 min avec la slide suivante.

Annoncer deux heures sans pause, sans installation ni compte à créer. Toutes les sessions sont projetées ; la page des traces reste disponible pour celles et ceux qui veulent les lire sur leur machine. Prévenir que la salle sera régulièrement invitée à voter et à justifier ses réponses.

Situer le point de départ : dans le monde académique, nous utilisons surtout des modèles ouverts servis par ILaaS ou GRICAD, dont les résultats contrastent avec ceux des modèles frontière. L’atelier ne cherche pas à convaincre d’adopter un agent. Il sert à comprendre ce que le harnais change et à évaluer ce changement avec des mesures et des sessions.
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
::Note{tag="Formation" tag-width="6rem"}
Co-formateur d’IA4Dev (octobre 2026), avec Max Beligné (PUD-GA / MSH Alpes / UGA).
::
::Note{tag="Cours" tag-width="6rem"}
Auteur du cours Hands-on Harness, dont viennent les mesures présentées ici.
<a href="https://github.com/AI-for-dev" target="_blank" rel="noreferrer" style="display: inline-flex; align-items: center; gap: 0.55rem; margin-top: 2rem; color: inherit; text-decoration: none">
  <img src="https://github.com/AI-for-dev.png?size=96" alt="Logo de l’organisation AI for Dev" style="width: 2.5rem; height: 2.5rem; border-radius: 4px; object-fit: cover" />
  <span>AI for Dev sur GitHub</span>
</a>
::
:::
::::

<!--
Temps écoulé : 0:01 → 0:02.

Plan n° 1 bis. Moins d’une minute.

Donner le métier et le lien avec le calcul scientifique et les logiciels libres, puis passer à l’origine du travail : la formation IA4Dev préparée avec Max Beligné et le cours Hands-on Harness. Les campagnes et les sessions présentées ont été produites pour ce cours ; elles ne sont pas un échantillon de ce qui se passe sur tous les dépôts.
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
Temps écoulé : 0:02 → 0:04.

Plan n° 3. Deux minutes.

Noter les trois effectifs. Si plus de la moitié de la salle a déjà laissé un agent modifier un dépôt, prendre le parcours intermédiaire et traiter les slides « Pour aller plus loin ». Sinon, privilégier les explications et la lecture des sessions.

Le troisième nombre sert à décider combien de temps consacrer à la délégation au bloc 5. Le choix de parcours peut être revu à chaque bloc. Sur le vocabulaire qui suit, une salle intermédiaire n’a besoin que de la définition et du schéma.
-->

---
section: Ouverture
---

# La question de l’atelier

::::Cols{cols="5fr 4fr" gap=8 fill align=center}
:::Stack{gap=4}
::Lead
Avec des skills, des hooks et plusieurs agents, obtient-on d’un modèle éloigné de la frontière des résultats nettement meilleurs qu’en l’utilisant seul ?
::

::Note{tag="Cadre"}
Le développement logiciel : un agent corrige un bug dans un dépôt existant.
::
::Note{tag="Modèles"}
Trois modèles ouverts : Gemma 4 31B, Qwen3.8 27B, DeepSeek V4.1 Flash.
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
5. Vers plus d’autonomie : hooks et délégation
6. Retour à la question
:::
::::

<!--
Temps écoulé : 0:04 → 0:05.

Plan n° 2. Une minute.

Lire la question puis préciser immédiatement ce que nous comparons : le même modèle, dans un harnais minimal ou enrichi. « Seul » ne veut donc pas dire sans boucle ni outils, qui sont indispensables pour modifier un dépôt. Les skills, hooks et sous-agents seront définis juste après le vote ; pour l’instant, dire seulement qu’ils ajoutent des procédures, des vérifications et des sessions de travail autour du modèle.

Donner le périmètre avant les détails : une correction de bug, trois modèles ouverts, 960 exécutions sur le contexte et 180 sur les skills. Aucun modèle frontière n’a été évalué sur cette tâche. Les hooks n’ont fait que quelques essais et la délégation n’a pas été mesurée.

La question « compenser » ne signifie donc pas « rejoindre un modèle frontière », mais « améliorer ce que le même modèle obtient ».
-->

---
section: Ouverture
---

# Votre réponse, avant les mesures

:::::Stack{fill center gap=6}
::Lead
Vote à main levée. Avec des skills, des hooks et plusieurs agents, un modèle ouvert <span class="whitespace-nowrap">donne-t-il</span> des résultats nettement meilleurs que seul ?
::

::::Cols{cols=3 gap=5 align=stretch}
:::Card{variant=soft title="Oui" center}
Le harnais améliore nettement les résultats.
:::
:::Card{variant=soft title="Non" tone=teal center}
Les résultats dépendent surtout du modèle.
:::
:::Card{variant=accent title="Cela dépend" center}
De quoi ? Citez une condition.
:::
::::

::::Cols{cols=2 gap=6}
::Note{tag="« Seul »"}
Le modèle dans un harnais minimal, avec la demande pour seule information.
::
::Note{tag="Suite"}
Les effectifs sont notés au tableau et repris à la fin de l’atelier.
::
::::
:::::

<!--
Temps écoulé : 0:05 → 0:08.

Plan n° 4. Trois minutes.

Faire voter et noter les trois effectifs, sans encore commenter. Rappeler que le harnais minimal comprend Pi et ses quatre outils, mais aucun skill, hook ou sous-agent ; la demande est sa seule information de départ.

Demander à deux ou trois personnes qui ont choisi « cela dépend » de nommer une condition : le modèle, la tâche, le contenu du harnais, le coût ou les réglages, par exemple. Noter leurs réponses pour les reprendre à la fin.

Ne pas présenter les résultats comme une confirmation de la majorité. Le vote sert à comparer les arguments de départ avec ceux que les sessions et les mesures permettront de défendre. Annoncer que le vocabulaire qui suit donnera un sens précis aux termes de la question, avant de revenir sur ces hypothèses à la fin de l’atelier.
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
Temps écoulé : 0:08 → 0:09.

Plan V1.

Partir du mécanisme : le modèle produit un token à partir des précédents, sans mémoire propre entre deux requêtes. Ce qu’il sait de la tâche vient donc de ses poids et du contexte reçu. C’est ce deuxième point qui sera mesuré dans l’atelier.

Sur le schéma, distinguer les paramètres totaux, qu’il faut charger en mémoire, des paramètres actifs, qui déterminent le calcul à chaque token. Gemma et Qwen sont denses ; DeepSeek est un mélange d’experts : 552 milliards de paramètres à charger, mais 8 à 16 milliards actifs par token. Cela explique pourquoi les deux premiers peuvent tenir sur un GPU après quantification alors que DeepSeek passe par un fournisseur.

Le suffixe `A<n>B` indique souvent les paramètres actifs, mais seule la fiche du modèle fait foi.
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
Temps écoulé : 0:09 → 0:11.

Plan V2.

Lire la boucle en nommant l’acteur à chaque étape. Le modèle écrit une demande structurée ; le harnais reconnaît cet appel, demande éventuellement une permission, exécute l’outil et renvoie le résultat au modèle. Le modèle ne lit donc pas lui-même un fichier et ne lance pas lui-même une commande.

Faire remarquer que cette boucle se poursuit jusqu’à ce que le modèle produise une réponse sans nouvel appel. C’est elle qui transforme un LLM en agent. Dans la suite, « tool » et « outil » désignent la même chose.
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
Temps écoulé : 0:11 → 0:12.

Plan V3.

Présenter le RAG à partir du manque : le modèle ne connaît pas les documents internes tant qu’ils ne figurent pas dans son contexte. Un programme de recherche sélectionne d’abord les extraits utiles, puis le harnais les ajoute à la demande avant la génération. Le modèle ne fait pas la recherche dans l’index ; il reçoit son résultat.

Dans nos mesures, l’agent n’utilise pas de RAG. Il cherche dans le dépôt avec ses outils. Le mécanisme diffère, mais la question reste la même : quelle information finit réellement dans le contexte ?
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
Temps écoulé : 0:12 → 0:13.

Plan V4.

MCP normalise la connexion entre un harnais et des outils externes. Pour le modèle, un outil fourni par un serveur MCP s’utilise comme un outil du harnais : il reçoit une description et produit un appel structuré.

Insister sur le coût : chaque serveur ajoute les descriptions de ses outils au contexte, avant même la première requête. `codemode` répond à un autre volume de contexte, celui des résultats intermédiaires : le modèle écrit un programme qui appelle et filtre les outils, puis seule la sortie utile revient dans la fenêtre. Ce filtrage a lui aussi un coût et ne se justifie pas sur une petite tâche.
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
Temps écoulé : 0:13 → 0:15.

Plan V5.

Un skill est une procédure en texte, pas un programme que le harnais exécuterait. Son nom et sa description sont présents à chaque requête ; son corps est chargé ensuite, lorsque le modèle décide de l’ouvrir ou lorsque l’utilisateur l’appelle explicitement.

Faire déjà la distinction qui servira au bloc 4 : la description doit permettre au modèle de reconnaître le bon moment d’utilisation, tandis que le corps décrit la façon de travailler. Nos campagnes appellent le skill par son nom. Elles mesurent donc la procédure une fois chargée, pas la capacité du modèle à la découvrir seul.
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
Temps écoulé : 0:15 → 0:17.

Plan V6.

Un sous-agent part avec une fenêtre vide, une tâche, ses outils et son modèle. Ses lectures et ses essais restent dans sa session ; seule sa conclusion revient dans le contexte principal. Cela évite d’y conserver tous les fichiers explorés et permet aussi de limiter ses outils ou de faire relire le code par un contexte indépendant.

La contrepartie est qu’il ne connaît rien de la session précédente : la tâche doit contenir ce dont il a besoin, et sa conclusion doit rester courte pour que l’isolation apporte quelque chose. Nous présentons ici un mécanisme, pas un bénéfice mesuré. La délégation restera une question ouverte au bloc 5.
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
Temps écoulé : 0:17 → 0:21.

Plan n° 5.

Décrire chaque étape par le geste de l’utilisateur : il accepte une complétion, copie une réponse du chat, puis confie à un agent la lecture, la modification et l’exécution des tests. Les techniques s’ajoutent les unes aux autres plutôt qu’elles ne se remplacent : un harnais a toujours besoin d’une demande et d’un contexte bien construits.

« Context engineering » désigne justement le choix de ce qui entre dans ce contexte et de ce qu’on en retire. À l’autre extrémité, l’usine logicielle est une projection formulée par Shapiro, pas un état généralisé des pratiques.

Demander à la salle où elle se situe et, surtout, ce qu’elle relit encore : chaque ligne, chaque diff ou seulement le résultat final.
-->

---
section: Historique
---

# En cinq ans, deux objectifs constants

:::::Stack{fill center gap=7}
::Lead{size=lg}
Depuis 2021, les ajouts au modèle servent deux objectifs.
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
Quand on laisse l’agent travailler seul plus longtemps, il faut placer dans son contexte ce qu’on ne lui répète plus.
::
:::::

<!--
Temps écoulé : 0:21 → 0:23.

Plan n° 5 bis.

Relier le vocabulaire à deux besoins. D’abord, donner au modèle ce qu’il ne connaît pas : le dépôt, les règles du projet et la méthode de travail. Ensuite, lui laisser une part plus grande de l’exécution, avec des outils, des sous-agents et des vérifications automatiques.

La phrase du bas fait le lien : quand l’utilisateur n’intervient plus à chaque étape, l’agent doit trouver seul les informations et les contrôles que cet utilisateur apportait. Les blocs 3 et 4 mesurent le premier besoin ; le bloc 5 discute le second.

Demander lequel des deux limite aujourd’hui les usages dans la salle. Relier ensuite les réponses au vote initial : les blocs 3 et 4 testeront surtout ce que le harnais apporte au contexte, tandis que le bloc 5 examinera ce qu’il faut pour laisser l’agent travailler plus longtemps sans intervention.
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

Annoncer que le vocabulaire est maintenant réuni dans un même logiciel. Le bloc sert à reconnaître ce logiciel, ses briques et la configuration minimale choisie pour les mesures.

Parcours débutant : consacrer environ trois minutes au harnais, à ses briques et aux harnais disponibles, sans la slide sur les niveaux d’usage. Parcours intermédiaire : traiter les quatre slides plus rapidement et garder du temps pour faire dire quels harnais et quels modèles sont utilisés dans la salle.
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
Temps écoulé (intermédiaire) : 0:23 → 0:26. Slide non présentée en parcours débutant.

Plan n° 7. Parcours intermédiaire seulement.

L’échelle de Shapiro classe les usages selon ce que l’humain relit encore : chaque ligne, chaque modification, puis seulement le résultat. Elle ne mesure pas l’intelligence du modèle ; elle décrit le partage du travail et du contrôle.

Demander à quel niveau la salle se situe et ce qui empêche de passer au suivant. Faire préciser s’il s’agit de confiance dans le code, de sécurité, de coût ou de compréhension du résultat. Ces réponses annoncent la suite : pour déléguer davantage, il faut savoir ce qui est vérifié et comment.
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
Tout cela reste du logiciel : on peut lire et modifier ces fichiers, lancer des tests et faire des commits.
::
::Note{tag="Weng"}
Par rapport à « agent = LLM + mémoire + outils + planification », le harnais ajoute les boucles de travail, l’évaluation, les permissions et l’état qui persiste. <span class="muted">([Lilian Weng](https://lilianweng.github.io/posts/2026-07-04-harness/), juillet 2026)</span>
::
:::
::::

<!--
Temps écoulé : 0:23 → 0:26 en parcours débutant, 0:26 → 0:28 en parcours intermédiaire.

Plan n° 11.

Définir l’agent comme le modèle et le harnais qui fait tourner la boucle vue précédemment. Le harnais ne se réduit pas à un prompt système : il comprend aussi les outils, les permissions, l’état, les règles du projet et les vérifications.

Faire lire la colonne de gauche comme des éléments logiciels que l’on peut inspecter et modifier. La boucle exécute les appels ; `AGENTS.md` apporte les règles ; les hooks déclenchent du code ; les skills ajoutent des procédures à la demande.

C’est le point pratique de l’atelier : nous ne modifions pas les poids du modèle, mais nous pouvons faire varier ce qui l’entoure, lire les sessions et mesurer les conséquences. Un harnais évolue avec les échecs observés et avec le modèle utilisé.
-->

---
section: Bloc 1 · Le harnais
---

# Les sept briques d’un harnais

::Stack{fill center}
<HarnessMap />
::

<!--
Temps écoulé : 0:26 → 0:30 en parcours débutant, 0:28 → 0:31 en parcours intermédiaire.

Plan n° 12.

Ne pas réciter les sept briques : montrer à quel manque chacune répond. Les outils permettent d’agir, la gestion du contexte choisit ce que le modèle voit, la délégation isole une sous-tâche, la mémoire conserve des décisions, la sûreté borne les actions et la vérification contrôle le résultat ; l’orchestration organise le tout.

Sur un parcours débutant, situer seulement les briques utilisées ensuite : outils et MCP, skills dans la gestion du contexte, sous-agents, `AGENTS.md`, hooks et bac à sable. Préciser que `AGENTS.md` est ajouté au contexte à chaque requête et qu’un hook s’exécute indépendamment de la décision du modèle.

Cette carte est une grille de lecture, pas une liste à compléter : un harnais ne renforce que les briques nécessaires à son usage.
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
Temps écoulé : 0:30 → 0:33 en parcours débutant, 0:31 → 0:33 en parcours intermédiaire.

Plan n° 12 bis.

Comparer les trois familles plutôt que les produits un par un : harnais liés à un fournisseur, plateformes multi-modèles sous abonnement et outils libres qui laissent choisir le modèle. Tous exécutent une boucle d’outils ; les différences portent sur les briques vues précédemment. La liste et les licences sont datées, et DeepSeek Harness est encore en préversion.

Expliquer le choix de Pi pour les mesures. On peut brancher nos modèles ouverts, partir d’une boucle avec seulement quatre outils et ajouter explicitement chaque skill, hook ou sous-agent. La configuration témoin est ainsi lisible, et les extensions permettent de modifier la boucle.

`AGENTS.md`, les skills et MCP sont partagés par plusieurs harnais, mais la portabilité des fichiers ne garantit pas celle des résultats : un autre harnais ajoute son propre contexte et ses propres outils. Demander à la salle quel couple harnais-modèle elle utilise.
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
Bloc 2, 5 minutes. Début à 0:33.

Présenter deux mesures publiques pour situer les modèles et les harnais, sans les confondre avec notre tâche. Le premier indice compare des familles de modèles ; le second benchmark compare des harnais à modèles fixés. Aucun des deux ne dit ce qu’un modèle ouvert équipé obtiendrait sur NÉON.
-->

---
section: Bloc 2 · L’écart avec les modèles frontière
---

# Modèles propriétaires et modèles ouverts :Hint[artificialanalysis.ai, décembre 2026]{prefix="Données" href="https://artificialanalysis.ai/leaderboards/models"}

::::Cols{cols="1fr 17rem" gap=5 fill align=center}
:::Cell{fill}
<IndexBars />
:::
:::Stack{gap=3}
::Card{variant=soft eyebrow="Indice v5, 9 évaluations" tone=teal size=sm}
**65** pour le meilleur modèle propriétaire. <br /> **47** pour le meilleur modèle ouvert.
::
::Note{tag="Limite"}
Aucun modèle frontière n’a été évalué sur la tâche de l’atelier. Les blocs suivants comparent chaque modèle à lui-même, avec et sans harnais.
::
:::
::::

<!--
Temps écoulé : 0:33 → 0:35.

Plan n° 15.

Lire l’écart de 18 points comme celui d’un indice agrégé sur neuf évaluations (version 5, relevée le 2 décembre 2026). Il situe les meilleurs modèles propriétaires et ouverts sur cet ensemble d’épreuves, dont les épreuves d’agents représentent 55 % du poids, mais il ne donne pas un écart de réussite sur une correction de bug particulière. La version 5 a creusé l’écart : il était de 3 points avec la version 4.3. Kimi K3.1 Pro, premier modèle ouvert, a une licence qui restreint l’usage commercial.

Situer nos trois modèles en bas du graphique : DeepSeek V4.1 Flash obtient 32, qwen 20 et gemma 4. Ne pas transformer ce graphique en promesse de rattrapage : aucun modèle frontière n’a été exécuté sur NÉON. Notre comparaison se fera à l’intérieur de chaque modèle, avec et sans les éléments du harnais étudiés.
-->

---
section: Bloc 2 · L’écart avec les modèles frontière
---

# Les trois modèles de l’atelier :Hint[tous open weight]

:::::Stack{fill center gap=6}
::::Cols{cols=3 gap=5 align=stretch}
:::Card{eyebrow="Google" title="Gemma 4 31B" size=sm}
::Specs{w="5rem"}
- **Sortie** avril 2026
- **Type** dense
- **Taille** 31B
- **Fenêtre** 256K
- **Licence** Apache 2.0
::
:::
:::Card{eyebrow="Alibaba" title="Qwen3.8 27B" size=sm}
::Specs{w="5rem"}
- **Sortie** août 2026
- **Type** dense
- **Taille** 27B
- **Fenêtre** 256K
- **Licence** Apache 2.0
::
:::
:::Card{variant=soft eyebrow="DeepSeek" tone=teal title="V4.1 Flash" size=sm}
::Specs{w="5rem"}
- **Sortie** septembre 2026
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
Temps écoulé : 0:35 → 0:36.

Plan n° 16.

Présenter ces trois modèles comme des choix accessibles à une petite équipe sans fournisseur propriétaire. Gemma et Qwen sont denses et peuvent tenir sur un GPU après quantification ; DeepSeek est beaucoup plus gros et passe par un centre de calcul. Rappeler seulement que `552B A16B` signifie 552 milliards de paramètres totaux et 16 milliards actifs par token.

Annoncer que les campagnes montrent des comportements très différents, en particulier dans la recherche d’information. Ne pas attribuer tous les écarts à la seule architecture : pendant la campagne contexte, le modèle et le fournisseur changent ensemble d’une colonne à l’autre. C’est pourquoi les conclusions les plus solides comparent les configurations à l’intérieur d’un même modèle.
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
Temps écoulé : 0:36 → 0:38.

Plan n° 17.

Faire lire les deux axes : à modèles fixés, le taux de réussite varie de 50,6 % à 61,9 % selon le harnais, et le coût par tâche réussie ne suit pas nécessairement le même classement. Le harnais a donc un effet mesurable sur cet ensemble de tâches, y compris à modèle identique.

Donner les réserves avant de conclure : les taux agrègent cinq modèles, le tableau ne fournit pas d’intervalle de confiance et les profils de chaque harnais peuvent différer. Le benchmark est financé par Runta, qui fournit aussi les environnements. Cursor n’est pas évalué ; ne pas identifier les profils « DSH » sans vérification supplémentaire.

Ce benchmark compare des systèmes complets, sans dire quelle brique produit l’écart. Nos campagnes reprennent une seule tâche et font varier un levier à la fois, avec vingt exécutions par configuration.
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
- Les conclusions de la campagne
::

<!--
Bloc 3, 22 minutes. Début à 0:38.

Annoncer la séquence utilisée pour chaque hypothèse : configuration, vote, deux arguments opposés, résultat, puis lecture de la session qui permet de l’expliquer. Les traces ne sont ouvertes qu’après le vote, puisqu’elles donnent la réponse.

Donner l’adresse de la page des sessions et projeter les passages lus pour les personnes sans appareil.

Parcours débutant : traiter la tâche, le protocole et la première hypothèse, avec six minutes pour C1 et C2, puis retrouver les tendances sur la carte et faire la synthèse. Parcours intermédiaire : limiter cette lecture à deux minutes pour traiter la deuxième hypothèse et l’effet des leviers. Après le résultat 2, comparer la première exécution de la paire et C3.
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
Temps écoulé : 0:38 → 0:40 en parcours débutant, 0:38 → 0:39 en parcours intermédiaire.

Plan n° 18, première partie.

Présenter NÉON comme un dépôt existant à maintenir, avec un vrai historique, des tests incomplets et un backlog. Montrer sur la capture que la balle est entrée dans le mur et a détruit plusieurs briques sans changer de direction : elle aurait dû rebondir sur la première.

La tâche est l’issue #1, volontairement intéressante pour une mesure. Le code contient un correctif simple et les six tests existants peuvent passer sans couvrir ce bug. Le ticket, lui, décrit aussi des cas que l’agent ne peut pas deviner de façon fiable à partir du symptôme. Cette séparation entre le visible et le décrit est la base de toute la campagne.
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
Temps écoulé : 0:40 → 0:42 en parcours débutant, 0:39 → 0:41 en parcours intermédiaire.

Plan n° 18 bis.

Au départ, `frame()` détruit la brique sans modifier la vitesse de la balle. Faire comprendre les cinq comportements attendus à partir des schémas :

1. sur une face, seule la composante de vitesse perpendiculaire à cette face s’inverse ;
2. sur un coin, les deux composantes s’inversent ;
3. la balle est replacée hors de la brique pour éviter un second rebond à l’image suivante ;
4. à la jonction de deux briques, un seul rebond a lieu, sinon deux inversions s’annulent ;
5. pour une balle rapide, il faut tester le trajet pendant le déplacement, puisque ses positions avant et après peuvent ne pas recouvrir la brique.

Les mesures de l’atelier insistent sur le contraste entre les faces, décrites dans le code, et le coin ou le tunneling, décrits dans `ISSUES.md`. Le validateur contrôle aussi la sortie et la jonction, disponibles dans les données publiques.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# Comment l’agent peut-il connaître tous les cas à corriger ?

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
Temps écoulé : 0:42 → 0:44 en parcours débutant, 0:41 → 0:42 en parcours intermédiaire.

Plan n° 18, seconde partie.

Faire lire la colonne de gauche comme une séparation de l’information : le commentaire du code suffit pour le rebond sur les faces, tandis que le coin, la jonction et le tunneling sont décrits dans `ISSUES.md`. C’est pourquoi une correction partielle peut sembler aboutie quand on ne connaît pas le ticket.

La note est produite par un programme indépendant de l’agent, sans juge LLM. La sonde teste le comportement du code rendu ; le diff et la session renseignent les autres métriques. « tests » mesure ici l’ajout de cas par l’agent, pas une propriété du jeu.

Annoncer la conséquence pratique : des tests existants tous verts ne suffisent pas à déclarer le bug corrigé. La session C2 le montrera avec six tests verts et le coin toujours faux.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# Le protocole  :Hint[16 configurations × 20 exécutions, par modèle]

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
Temps écoulé : 0:44 → 0:46 en parcours débutant, 0:42 → 0:44 en parcours intermédiaire.

Plan n° 19.

Un levier est un élément que nous faisons varier sans changer le modèle. Les quatre combinaisons binaires donnent 16 configurations, chacune répétée vingt fois sur trois modèles, soit 960 exécutions.

Préciser le sens de `blind` : `ISSUES.md` et l’historique git sont retirés avant le départ. La sonde correspond aux tests de comportement qui serviront ensuite à noter le code ; la fournir dès le départ revient donc à donner les cas attendus. Un petit `AGENTS.md`, identique partout, rappelle le périmètre et la commande de test.

Le ticket détaillé renvoie volontairement à `ISSUE.md` sans S pour voir si l’agent cherche le bon fichier. Les deux hypothèses suivantes retirent la sonde et regroupent les deux niveaux de raisonnement, soit 40 exécutions par case. Les exécutions vides ou arrêtées au timeout comptent comme des échecs ; vingt répétitions sont un compromis de coût, pas une garantie de conclure sur tout.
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
Temps écoulé : 0:46 → 0:49 en parcours débutant, 0:44 → 0:47 en parcours intermédiaire.

Plan n° 20.

Faire voter d’abord avec `ISSUES.md`, puis sans le fichier, en notant les effectifs. Rappeler que seule la présence du fichier change : le modèle, la demande et l’absence de sonde sont identiques, et chaque case regroupe 40 exécutions.

Demander un argument pour un intervalle bas et un pour un intervalle haut. Deux hypothèses doivent pouvoir s’exprimer : l’agent peut se contenter du commentaire qui répond à la demande, ou explorer le dépôt et découvrir le ticket.

Ne pas encore trancher. Le résultat portera sur le coin, qui exige une information absente de la demande et du commentaire du code.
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
::Bullet{k="C2" badge=tag size=sm}
Le fichier n’existe pas. L’agent corrige ce que décrit le commentaire du code et s’arrête quand les 6 tests passent.
::

::Takeaway
DeepSeek ouvre `ISSUES.md` dans 79 exécutions sur 80. Sans ce fichier, il n’a aucun moyen de connaître le cas du coin.
::
:::
::::

<!--
Temps écoulé : 0:49 → 0:56 en parcours débutant, 0:47 → 0:50 en parcours intermédiaire.

Plan n° 21.

Comparer au vote : le coin passe de 39 réussites sur 40 avec `ISSUES.md` à 0 sur 40 sans, alors que les faces restent presque toujours corrigées. Le modèle n’a pas deviné le cas du coin ; il a trouvé sa description dans le fichier.

Lire ensuite C1 : au tour 2, l’agent ouvre `ISSUES.md` sans y être invité ; aux tours 4 et 5, il écrit les tests demandés par le ticket ; au tour 6, ils échouent ; au tour 7, il corrige. Dans C2, il applique au tour 3 le correctif décrit dans le code, puis les six tests passent au tour 4 sans que le coin soit traité.

Parcours débutant : six minutes sur C1 puis C2. Parcours intermédiaire : deux minutes sur les tours décisifs. Faire ressortir que le résultat diffère parce que l’information lue diffère, pas parce que le modèle ou ses outils ont changé.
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
Temps écoulé (intermédiaire) : 0:50 → 0:52. Slide non présentée en parcours débutant.

Plan n° 22. Parcours intermédiaire seulement.

Reprendre la même séquence de vote et d’arguments. `ISSUES.md` est présent dans les deux cas ; seule la demande change, avec ou sans renvoi explicite au ticket. La mesure porte toujours sur le coin, sans sonde, sur 40 exécutions.

La salle vient de voir DeepSeek ouvrir le fichier de lui-même. Demander ce qui pourrait être différent avec gemma : la tendance à explorer, la façon de suivre une consigne, le raisonnement ou le fournisseur. Garder ces hypothèses pour la lecture du résultat.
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
Avec le ticket, gemma va lire `ISSUES.md`. C’est cette lecture qui lui permet de corriger le coin.
::
:::
::::

<!--
Temps écoulé (intermédiaire) : 0:52 → 0:54. Slide non présentée en parcours débutant.

Plan n° 23. Parcours intermédiaire seulement.

Lire les trois lignes ensemble. Le ticket porte gemma de 0 à 33 réussites sur 40 avec `ISSUES.md`, mais retombe à 0 quand le fichier est retiré. La formulation détaillée ne suffit donc pas : son effet vient de la lecture du ticket.

Le second tableau montre la différence de comportement avec la demande négligée : gemma ouvre le fichier dans 2 exécutions sur 80, qwen dans 58 et DeepSeek dans 79.

Comparer le tour 2 des deux sessions : sans renvoi, gemma lit `neon.js` puis corrige les faces ; avec le ticket, C3 ouvre `ISSUES.md`, écrit ensuite les tests et corrige. Le point de divergence est la recherche d’information.

Conclure seulement que le même ticket est décisif pour gemma et presque sans effet sur le coin pour DeepSeek, qui lit déjà le fichier. Ne pas transposer les scores de qwen sans tenir compte des incidents de sa campagne.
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
Temps écoulé : 0:56 → 0:58 en parcours débutant, 0:54 → 0:56 en parcours intermédiaire.

Plan n° 23 bis.

Lire d’abord une seule case : le nombre de coins corrigés sur vingt, avec la demande et l’état du dépôt en ligne, le raisonnement et la sonde en colonnes. Retrouver ensuite les 19 et 20 qui donnent les 39 sur 40 de DeepSeek, puis les 16 et 17 de gemma avec le ticket.

Dégager deux tendances sans commenter chaque case. La sonde améliore le coin chez les trois modèles. Sans `ISSUES.md` ni sonde, les résultats restent entre 0 et 5, même avec une demande détaillée. Les faces présentent un autre comportement : DeepSeek les réussit dans 315 exécutions sur 320, ce qui laisse peu de marge pour mesurer un levier sur ce critère.

Rappeler que 182 exécutions de qwen ont atteint la limite de 30 minutes sur un service saturé. Ses scores décrivent cette campagne et ce fournisseur ; ils ne permettent pas d’isoler un effet pur du modèle.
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
Le trait est l’intervalle à 95 %, obtenu par rééchantillonnage. Point plein : l’intervalle exclut zéro. Point creux : l’intervalle contient zéro. « critère » désigne le rebond sur les faces.
::

<!--
Temps écoulé (intermédiaire) : 0:56 → 0:58. Slide non présentée en parcours débutant.

Plan n° 24. Parcours intermédiaire seulement.

Chaque écart compare 160 exécutions avec le levier à 160 sans, les autres leviers étant répartis de façon identique. Un point plein a un intervalle à 95 % qui exclut zéro ; un point creux un intervalle qui le contient, ce qui n’établit ni l’absence d’effet ni sa valeur. Les comparaisons multiples ne sont pas corrigées.

Limiter la lecture à trois résultats. La sonde améliore le coin chez les trois modèles, mais réduit de 31 à 42 points les tests écrits par l’agent. Le raisonnement apporte surtout à gemma et qwen, tandis que DeepSeek ne gagne rien de net sur ces critères. Le ticket détaillé fait baisser le critère de qwen de 11 points, avec des échecs liés au timeout.

Cette vue mesure des effets moyens ; les sessions restent nécessaires pour comprendre les mécanismes et les incidents.
-->

---
section: Bloc 3 · Le contexte, mesuré
---

# Qu'est-ce que nous dit la campagne ?

::::Cols{cols=2 gap=5 fill content=center}
:::Card{badge="1" title="Pour corriger le coin, l’agent doit lire ISSUES.md ou la sonde" size=sm}
Le coin est corrigé quand l’agent a lu `ISSUES.md` ou la sonde, et presque jamais sinon.

::Detail
DeepSeek, demande négligée : 39 sur 40 avec le fichier, 0 sur 40 sans.
::
:::
:::Card{badge="2" title="Les modèles ne cherchent pas l’information de la même façon" size=sm}
Avec la demande négligée, DeepSeek ouvre `ISSUES.md` dans 79 exécutions sur 80, qwen dans 58, gemma dans 2.

::Detail
Ce résultat ne permet pas de prévoir ce qui se passera avec un autre modèle.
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
Temps écoulé : 0:58 → 1:00.

Plan n° 25.

Sur un parcours débutant, commenter surtout les deux premières cartes. Pour les cas difficiles, le résultat dépend de l’information effectivement lue : `ISSUES.md` ou la sonde. Or les modèles ne vont pas la chercher de la même façon, ce qui explique qu’un levier n’ait pas le même effet partout.

Ajouter les deux limites qui préparent la suite. La sonde aide les trois modèles, mais elle leur évite d’écrire leurs propres tests et suppose que quelqu’un connaît déjà les cas à tester. Le critère des faces, presque toujours réussi par DeepSeek, ne permet pas de distinguer les configurations.

La question du bloc suivant devient alors concrète : une procédure écrite une fois peut-elle faire trouver et tester ces cas sans fournir la sonde ?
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

Reprendre la même conduite : faire prédire le résultat, discuter les arguments, montrer les mesures, puis ouvrir les traces. Les sessions restent la première chose à raccourcir si le bloc prend du retard.

Parcours débutant : lire le fichier de skill et traiter les deux comparaisons, avec quatre minutes pour S2 et S1 après le résultat 3. Parcours intermédiaire : résumer l’anatomie en une phrase, limiter S2 et S1 à une minute, puis traiter le coût, la qualité des tests et qwen. Après le résultat 4, montrer S4 si le temps le permet ; consacrer une minute à S3 sur la slide qwen.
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
Temps écoulé : 1:00 → 1:03 en parcours débutant, 1:00 → 1:01 en parcours intermédiaire.

Plan n° 26.

Sur un parcours débutant, lire le petit exemple pour montrer qu’un skill suffit à décrire une procédure, sans écrire de code. Le frontmatter contient le nom et la description ; le corps indique les étapes et peut renvoyer vers des références ou des scripts.

Faire la comparaison avec `AGENTS.md`, présent dans le contexte à chaque requête : ici, seuls le nom et la description sont toujours visibles. Le corps arrive soit parce que le modèle décide de l’ouvrir, soit parce que l’utilisateur appelle `/skill:revue-rapide`.

Sur un parcours intermédiaire, aller directement à la portée des mesures : nos campagnes utilisent l’appel explicite. Elles ne testent ni la qualité de la description ni le déclenchement spontané du skill, seulement ce que sa procédure change une fois chargée.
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
Temps écoulé : 1:03 → 1:06 en parcours débutant, 1:01 → 1:03 en parcours intermédiaire.

Plan n° 27.

Séparer les deux apports du skill. La procédure impose un ordre de travail : repérer le composant, sélectionner les cas pertinents, écrire les tests et vérifier qu’ils échouent avant de corriger. Le catalogue fournit la connaissance du domaine : les défauts connus et l’invariant associé à chacun.

Lire l’invariant du coin en faisant repérer la condition, une pénétration égale sur les deux axes, et le résultat attendu, l’inversion des deux composantes. On peut transformer ces deux informations en test précis.

Insister sur le biais de conception : nous avons écrit ce catalogue après avoir lu `ISSUES.md`. La campagne peut montrer ce qu’apporte ce catalogue, mais pas la facilité à l’écrire sans connaître la réponse.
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
Temps écoulé : 1:06 → 1:08 en parcours débutant, 1:03 → 1:04 en parcours intermédiaire.

Plan n° 28.

Les trois configurations repartent de la demande négligée et retirent `ISSUES.md` ainsi que l’historique. Ainsi, un bon résultat avec skill ne vient pas d’une simple recopie du ticket. Chaque skill est appelé explicitement, avec vingt exécutions par configuration et par modèle.

Préciser que `dynamic-playtester` utilisait un catalogue déjà construit : la campagne compare deux catalogues dans la même procédure, pas une recherche web en direct.

Le raisonnement est `high` pour gemma et `medium` pour les deux autres modèles : les comparaisons propres se font à l’intérieur d’un modèle. Signaler enfin le plafond de 32 768 tokens de sortie par tour. Il deviendra indispensable pour comprendre les exécutions de qwen qui s’arrêtent avant toute modification.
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
Temps écoulé : 1:08 → 1:11 en parcours débutant, 1:04 → 1:06 en parcours intermédiaire.

Plan n° 29.

Rappeler le point de départ : sans `ISSUES.md`, gemma ne corrige le coin dans aucune des vingt exécutions sans skill. Faire voter sur le résultat avec `playtester` et noter les effectifs.

Demander un argument pour les intervalles extrêmes. Une procédure en plusieurs étapes peut être mal suivie par un modèle de cette taille ; inversement, le catalogue contient déjà une description très précise du cas du coin. Ces deux arguments annoncent la distinction entre respect de la procédure et contenu du catalogue.
-->

---
section: Bloc 4 · Les skills, mesurés
---

# Résultat 3 : le coin corrigé dans 20 exécutions sur 20 :Hint[réussites, sur 20 exécutions]

::Stack{fill center}
<Heatmap
  :groups="['gemma-4-31b', 'qwen-3.8-27b', 'DeepSeek-V4.1-Flash']"
  :notes="['20 exécutions livrées', 'avec playtester : 9 livrées', '20 exécutions livrées']"
  :row-groups="['Configuration']"
  :row-labels="['nothing', 'playtester']"
  :col-groups="['la correction', 'ses tests']"
  :col-labels="['faces', 'coin', 'tunnel']"
  :values="[
    [[14, 0, 0, 4, 0, 0], [20, 20, 17, 5, 5, 8]],
    [[17, 0, 0, 0, 0, 0], [9, 9, 8, 9, 9, 7]],
    [[20, 0, 0, 0, 0, 0], [20, 20, 19, 20, 20, 18]],
  ]"
/>
::

::Takeaway{.mt-5}
Sans skill, aucun modèle ne corrige le coin. Avec `playtester`, gemma et DeepSeek le corrigent dans 20 exécutions sur 20, sans `ISSUES.md` ni sonde.
::

<!--
Temps écoulé : 1:11 → 1:16 en parcours débutant, 1:06 → 1:09 en parcours intermédiaire.

Plan n° 30.

Lire la ligne `nothing`, colonne coin : 0 pour les trois modèles. Avec `playtester`, gemma et DeepSeek passent à 20 sur 20 ; qwen atteint 9, mais il ne livre que 9 exécutions sur 20 et sera examiné séparément. Ne pas comparer ces trois scores sans ce dernier point.

Le deuxième résultat se lit dans les sessions : sans skill, aucune exécution n’écrit un test avant de corriger ; avec un skill, toutes les exécutions livrées le font.

Dans S2, faire défiler les tours 4 à 23 pour montrer les tests écrits entrée par entrée, puis le tour 24 où gemma corrige. Dans S1, montrer la correction dès le tour 4, avant la lecture des tests, puis le fichier de tests ajouté et finalement supprimé. Quatre minutes sur un parcours débutant, une minute sur les tours décisifs sinon.

C’est le gain principal de l’atelier. Les slides suivantes en donnent les limites : le catalogue, le coût, la valeur des tests et les réglages du modèle.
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
Temps écoulé : 1:16 → 1:19 en parcours débutant, 1:09 → 1:11 en parcours intermédiaire.

Plan n° 31.

Laisser lire les deux invariants et demander lequel permet d’écrire un test précis. Le premier donne la condition et le résultat attendu sur les deux composantes ; le second énonce un principe de choix de face sans expliciter ce que doit devenir la vitesse.

Faire voter sur le coin corrigé par gemma avec le second catalogue. Demander à une personne qui prévoit un bon résultat de défendre son hypothèse : la procédure et l’ordre des tests sont identiques, seul le contenu du catalogue change.

Rappeler que le catalogue web était déjà écrit. Nous jugeons ici son influence dans ce skill, pas la qualité générale d’une recherche web.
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
La procédure impose l’écriture des tests. Leur contenu dépend ensuite du catalogue.
::
::Card{variant=soft size=sm eyebrow="Conséquence"}
Dans le catalogue, chaque entrée doit donner la condition à tester et le résultat attendu.
::
:::
::::

<!--
Temps écoulé : 1:19 → 1:22 en parcours débutant, 1:11 → 1:13 en parcours intermédiaire.

Plan n° 32.

Comparer au vote : avec l’autre catalogue, gemma retombe à 0 coin sur 20 et DeepSeek à 12, alors que la procédure continue de produire des tests. Le tunneling offre le contraste utile : mieux décrit dans les deux catalogues, il varie beaucoup moins entre les deux skills. L’écart sur le coin vient donc de ce qui est écrit, pas de l’ordre des étapes.

Dans S4, montrer que gemma écrit bien un test nommé « Wrong bounce axis at a block corner » aux tours 6 à 16. Au tour 18, ses tests passent pourtant sans corriger le coin : le test dérive d’un invariant trop vague.

Consacrer deux minutes à cette trace si le temps le permet. La conclusion pratique est directe : un skill n’apporte pas la connaissance du domaine par lui-même ; son catalogue doit décrire une condition et un résultat que l’agent peut réellement tester.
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
Temps écoulé (intermédiaire) : 1:13 → 1:15. Slide non présentée en parcours débutant.

Plan n° 33. Parcours intermédiaire seulement.

Lire le gain et le coût dans le même tableau. Avec `playtester`, la médiane de DeepSeek passe de 104 à 470 secondes et ses tokens d’entrée sont multipliés par 6,9 ; pour gemma, la durée est presque multipliée par quatre et les tokens d’entrée par quatorze.

Expliquer pourquoi les tokens progressent plus vite que les tours : chaque nouveau tour renvoie au modèle l’historique complet, auquel s’ajoutent les lectures et les tests précédents. Le gain de réussite vient donc d’un travail beaucoup plus long, pas d’une réponse meilleure à coût constant.

Demander quand ce coût est acceptable : le prix du fournisseur, le serveur déjà disponible et la valeur de la correction changent la réponse. Si le temps manque, lire seulement la phrase encadrée.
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
Temps écoulé (intermédiaire) : 1:15 → 1:18. Slide non présentée en parcours débutant.

Plan n° 34. Parcours intermédiaire seulement.

Avant le tableau, demander ce que valent des tests verts lorsque gemma corrige le coin dans 20 exécutions sur 20. Distinguer alors la correction et les tests : le défaut du coin n’est détecté que dans 5 exécutions, et un seul jeu de tests passe sur la correction de référence complète.

Expliquer le mécanisme observé dans les sessions : dans 15 exécutions sur 20, gemma déplace la collision hors de `frame()` et adapte ses tests au nouvel emplacement. Ils finissent par vérifier l’organisation choisie par le modèle plutôt que le comportement attendu du jeu. DeepSeek, avec le même skill, détecte l’oubli du coin dans ses 20 exécutions et produit 16 jeux de tests sains.

Pour un projet réel, relancer les tests sur une autre correction si elle existe. Sinon, comparer les tests rouges du début aux tests verts de la fin et vérifier qu’ils appellent toujours le code du symptôme.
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
Temps écoulé (intermédiaire) : 1:18 → 1:22. Slide non présentée en parcours débutant.

Plan n° 35. Parcours intermédiaire seulement.

Laisser lire le tableau et recueillir deux ou trois interprétations avant de conclure. Avec un skill, qwen atteint 23 fois sur 40 le plafond de 32 768 tokens dans son plus long tour. Ces tours ne contiennent que du raisonnement, sans appel d’outil : il conçoit les étapes et les tests avant d’agir. DeepSeek travaille de façon proche mais reste sous le plafond, avec un maximum de 31 574 tokens.

Dans S3, montrer les deux premiers tours d’exploration, puis le tour 3 coupé à 32 768 tokens. Aucun fichier n’est modifié. Une minute suffit.

Ne pas conclure que qwen était mal installé ni que le skill seul explique l’échec : le résultat dépend du modèle, du plafond et du niveau de raisonnement. Les données ne disent pas ce qu’un plafond plus haut ou un raisonnement plus court aurait donné.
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

Passer de l’information donnée à l’agent au travail qu’on accepte de lui laisser sans contrôle intermédiaire. Les agents des campagnes travaillaient déjà seuls, mais sur une tâche courte ; « autonomie » désigne ici la durée et l’étendue de ce qu’on leur confie.

Annoncer le changement de statut des preuves : quelques essais sur les hooks, aucune campagne sur la délégation. Le bloc sert à discuter des choix de conception et à construire un protocole, pas à annoncer un gain de réussite.

Parcours débutant : consacrer les quatre premières slides aux hooks, avec huit minutes de discussion sur l’emplacement d’une règle. Parcours intermédiaire : dix minutes sur les hooks et huit sur la délégation.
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
Temps écoulé : 1:22 → 1:25 en parcours débutant, 1:22 → 1:23 en parcours intermédiaire.

Plan n° 36.

Identifier les deux gestes que l’utilisateur ne fait plus quand il suit moins l’agent : vérifier avant d’accepter et organiser ou relire les étapes d’une tâche longue.

Pour la vérification, un hook exécute du code à un événement choisi, indépendamment de ce que le modèle décide. Cela répond à une limite déjà observée : un texte dans `AGENTS.md` ou un skill peut être suivi une fois et ignoré une autre. Le programme s’exécute, mais seulement pour la règle qu’il sait vérifier.

Pour le travail long, un sous-agent garde ses lectures hors du contexte principal, peut recevoir moins d’outils et offre un point de vue indépendant pour la relecture. Présenter ces intérêts comme des choix d’architecture. Nous n’avons pas mesuré leur effet sur le taux de réussite, et tout travail ne justifie pas une délégation.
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
Temps écoulé : 1:25 → 1:28 en parcours débutant, 1:23 → 1:25 en parcours intermédiaire.

Plan n° 37.

Suivre les trois étapes : le hook repère une modification, attend que l’agent s’apprête à rendre la main, puis lance `npm test` lui-même. Dans C2, le modèle avait choisi de lancer les tests ; ici, le harnais le fait même si le modèle n’y pense pas.

Le moment choisi compte autant que la commande : lancer les tests après chaque réponse peut interrompre un refactor à moitié terminé, alors que l’attente de la fin du travail évite cette interruption.

En cas d’échec, seule la fin de la sortie est renvoyée avec une relance. Insister sur les deux limites de conception : un compteur empêche une boucle infinie et plafonne la dépense, tandis que la sortie tronquée à 3 000 caractères évite de remplir le contexte avec toute la suite de tests.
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
Temps écoulé : 1:28 → 1:36 en parcours débutant, 1:25 → 1:30 en parcours intermédiaire.

Plan n° 38. Cinq à huit minutes de discussion.

Faire voter, puis demander une justification par emplacement. Faire préciser qui doit penser à la règle et ce qui se passe si cette personne ou le modèle oublie.

Dans la demande, l’utilisateur doit répéter la consigne. Dans `AGENTS.md`, elle est présente à chaque requête mais reste un texte que le modèle peut ignorer. Dans un skill, elle dépend du chargement du skill. Dans un hook, le harnais lance la vérification dans tous les cas, au prix d’un programme à maintenir et des relances supplémentaires.

Le hook convient ici parce qu’un code de retour permet de décider si les tests passent. Il n’est pas le bon emplacement pour toute règle : une exigence de conception ou de périmètre ne se réduit pas toujours à un programme.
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
Ici, le hook garantit seulement que les tests passent. Il ne vérifie pas que l’agent respecte la demande.
::
::Note{tag="Statut"}
Un essai sur quelques exécutions, sans campagne répétée.
::
:::
::::

<!--
Temps écoulé : 1:36 → 1:40 en parcours débutant, 1:30 → 1:32 en parcours intermédiaire.

Plan n° 39.

Rappeler d’abord qu’il s’agit de quelques essais avec gemma et qwen, pas d’une campagne répétée. Dérouler le conflit : la demande interdit l’alias et la modification des tests, alors que les tests existants exigent l’ancien nom. Après la relance, l’agent conserve les tests et rétablit l’alias, ce qui les fait passer.

Demander ce que le hook n’a pas vérifié. Il ne connaît pas la demande d’origine et ne teste qu’un code de retour. Pour rendre le scénario cohérent, il faudrait adapter les tests au renommage ou ajouter une vérification spécifique de l’absence d’alias.

Comme pour le catalogue du skill, le résultat dépend de ce que nous avons écrit dans le harnais. Des tests verts prouvent seulement que la propriété testée est satisfaite ; ils ne garantissent ni le respect des autres consignes ni la qualité de la modification.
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
Temps écoulé (intermédiaire) : 1:32 → 1:35. Slide non présentée en parcours débutant.

Plan n° 40. Parcours intermédiaire seulement.

Lire le tableau par la dernière colonne : `explorer` et `planner` ne peuvent pas écrire, `coder` peut modifier les fichiers mais ne dispose pas de shell, et `reviewer` rend un verdict sans corriger. Retirer un outil impose une limite plus solide qu’une consigne dans le prompt.

Les trois cartes donnent les raisons de déléguer : ne garder que la note d’exploration dans le contexte principal, borner les actions et séparer l’auteur du relecteur. Faire remarquer que la première ne fonctionne que si le sous-agent rend une synthèse courte.

Le découpage n’apporte pas à lui seul l’information qui manque sur le bug, et son effet sur la réussite n’a pas été mesuré. En une phrase, un workflow écrit l’enchaînement de ces rôles dans un fichier au lieu de le conduire à la main ; l’essaim reste hors de l’atelier.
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
Temps écoulé (intermédiaire) : 1:35 → 1:40. Slide non présentée en parcours débutant.

Plan n° 41. Parcours intermédiaire seulement, cinq minutes.

Dire qu’il n’y a aucun résultat à montrer et faire construire le protocole par la salle. Les réponses attendues reprennent les choix des campagnes précédentes :

1. le même gemma seul comme témoin, avec la même demande et le même dépôt, éventuellement un second témoin avec `playtester` puisqu’il atteint déjà 20 sur 20 ;
2. le validateur indépendant pour les faces, le coin et le tunneling, avec un contrôle séparé des tests produits ;
3. vingt exécutions comme point de départ, puis examen de la largeur des intervalles ;
4. la durée, les tokens et les exécutions non livrées, puisque chaque agent ajoute des requêtes.

Si un pronostic est demandé, le formuler comme une hypothèse : sans `ISSUES.md` ni catalogue dans la chaîne, la délégation ne fournit pas l’information nécessaire sur le coin. Le protocole servirait justement à tester cette hypothèse.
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

Revenir à la question et au vote de départ, en gardant la distinction entre ce qui est mesuré, essayé et non mesuré. La conclusion doit rester à l’intérieur du périmètre des campagnes.

Parcours débutant : traiter la synthèse, le nouveau vote, les limites et les recommandations 1, 3 et 4. Parcours intermédiaire : ajouter la paire de sessions et l’étude METR, puis parcourir toutes les recommandations.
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
Temps écoulé : 1:40 → 1:43 en parcours débutant, 1:40 → 1:42 en parcours intermédiaire.

Plan n° 42.

Lire le tableau par modèle avant de comparer les lignes. Chez gemma, la seule présence d’`ISSUES.md` ne change presque rien parce qu’il ne l’ouvre pas ; le ticket ou le skill déclenche la lecture ou la méthode nécessaire. DeepSeek explore déjà le fichier : le ticket ajoute peu, alors que sa présence ou son absence compte davantage.

`playtester` produit le principal gain pour gemma, avec le coût le plus élevé. Le second skill montre que ce gain disparaît lorsque le catalogue décrit mal le cas.

Pour qwen, rappeler le nombre d’exécutions réellement livrées avec les skills et les incidents de chaque campagne.

Laisser les deux dernières lignes vides : elles ne signifient ni absence d’effet ni échec, seulement que nous n’avons pas de mesure comparable à placer ici.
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
Temps écoulé : 1:43 → 1:47 en parcours débutant, 1:42 → 1:45 en parcours intermédiaire.

Plan n° 43.

Avant de commenter la colonne de droite, refaire le vote et demander qui a changé de position, pour quel résultat. Reprendre aussi les conditions notées à l’ouverture : certaines sont confirmées par les mesures, d’autres restent plausibles mais hors de notre périmètre.

Faire préciser les quatre points par les exemples déjà lus : le gain de gemma avec `playtester`, la disparition de ce gain avec un autre catalogue, l’arrêt de qwen au plafond de sortie, puis le temps et les tokens supplémentaires.

Le « oui » vaut uniquement pour la comparaison du même modèle avec et sans ces éléments du harnais, sur cette tâche. Il ne signifie ni que tout harnais améliore tout modèle, ni que gemma équipé rejoint un modèle frontière.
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
Même modèle, même demande, même dépôt, sans raisonnement.
::
:::
:::Stack{gap=4}
::Card{variant=soft eyebrow="Sur les 20 exécutions de cette configuration" size=sm}
Le rebond sur les faces est correct dans **8** exécutions.
::
::Takeaway
On ne peut pas conclure sur une seule exécution. Ici, les six tests passent dans les deux cas, même quand le rebond est faux.
::
:::
::::

<!--
Temps écoulé (intermédiaire) : 1:45 → 1:47. Slide non présentée en parcours débutant.

Plan n° 44. Parcours intermédiaire seulement.

Les deux sessions ont la même configuration (gemma, demande négligée, `ISSUES.md` présent, sans raisonnement) et le même déroulé en six tours : lecture de `neon.js`, `npm test`, correction, `npm test`, six tests verts. La différence n’est pas dans la session mais dans le diff.

Sur la page des sessions : exécution 1 dans la section « Bloc 3 · Une demande brève ou détaillée » (carte « Paire · exécution 1 »), exécution 2 dans la section « Bloc 6 » (carte « Paire · exécution 2 »). Ouvrir « Modifications produites » des deux cartes côte à côte, deux minutes.

Rappeler la convention : l’axe y descend, une balle qui monte a un `vy` négatif. Montrer la face du dessus de la brique. Exécution 1 : la position de la balle est comparée au centre de la brique, et une balle au-dessus repart vers le haut (`UP`). Exécution 2 : sur la face du dessus, `vy` devient positif et la balle est replacée sous la brique (`brick.y + brick.h + r`) ; les quatre branches font la même inversion.

Déplier ensuite « Résultat du programme de vérification » : « rebond correct sur les quatre faces » vaut oui puis non, « a lancé npm test lui-même » vaut oui dans les deux cas. La suite initiale ne teste pas le rebond sur les briques, donc son succès ne valide pas ce comportement.

Sur les vingt exécutions de cette configuration, seules huit corrigent les faces. Une seule exécution aurait pu faire conclure « ça marche » ou « ça ne marche pas » selon le tirage. Cet exemple justifie la répétition des campagnes et la lecture du diff et des tests, au-delà du résumé de l’agent.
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
Les développeurs pensaient avoir gagné du temps. Les mesures montrent le contraire.
::
:::
::::

<!--
Temps écoulé (intermédiaire) : 1:47 → 1:49. Slide non présentée en parcours débutant.

Plan n° 45. Parcours intermédiaire seulement.

Donner le protocole avant les chiffres : 16 développeurs expérimentés, leurs propres dépôts open source et 246 tâches tirées au sort avec ou sans IA. Après coup, ils estiment un gain de 20 %, alors que le temps mesuré montre une perte de 19 %.

Limiter la portée de ce résultat : il porte sur des développeurs assistés par Cursor et Claude 3.5 ou 3.7 Sonnet au début de 2025, pas sur nos agents ni sur les modèles actuels. Il ne permet pas d’affirmer que l’IA ralentit toujours le développement.

Le lien avec l’atelier est méthodologique : une impression de gain, comme une exécution réussie, ne remplace pas une mesure répétée sur la tâche et les outils réellement utilisés.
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
Temps écoulé : 1:47 → 1:49 en parcours débutant, 1:49 → 1:50 en parcours intermédiaire.

Plan n° 46.

Regrouper les limites selon ce qu’elles empêchent de conclure. Une petite tâche dans un petit dépôt ne représente ni une migration ni un travail de conception ; trois modèles et un harnais ne représentent pas les autres combinaisons ; vingt répétitions laissent des intervalles parfois larges.

Rappeler aussi les limites du protocole : le catalogue manuscrit était informé par la réponse, les niveaux de raisonnement diffèrent entre les modèles et les fournisseurs ont connu des incidents. Les résultats de qwen doivent être lus avec les timeouts et le plafond de sortie.

Les lignes sans chiffres restent sans chiffres : pas de campagne sur les hooks ou la délégation, et aucun modèle frontière sur NÉON. La réponse « oui, sous conditions » ne dépasse pas ce cadre. Les incidents, comme les explications des scores, sont devenus visibles en lisant les sessions.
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
Lancer les tests écrits par l’agent sur une autre correction que la sienne.
::
::Bullet{k="3" accent}
Répéter une exécution avant de conclure sur une configuration.
::
::Bullet{k="4" accent}
Mesurer un skill ou un réglage sur le modèle réellement utilisé, en relevant son coût.
::
:::

::Takeaway{.mt-5}
L’évaluation est la clé pour tendre vers un harnais fiable et autonome.
::

<!--
Temps écoulé : 1:49 → 1:52 en parcours débutant, 1:50 → 1:52 en parcours intermédiaire.

Plan n° 47.

Rattacher chaque recommandation à une observation : vérifier la lecture d’`ISSUES.md` puisque sa présence ne suffit pas ; donner dans un catalogue la condition et le résultat attendu pour éviter les tests vagues ; lancer les tests sur une autre correction puisque gemma n’en produit qu’un jeu sain sur vingt ; répéter une configuration puisque deux sessions identiques divergent ; mesurer sur le modèle visé en relevant la durée, les tokens et les arrêts.

Ajouter qu’en l’absence d’une seconde correction, on peut comparer les tests rouges du début aux tests verts de la fin et vérifier qu’ils testent encore le même symptôme.

Conclure sur la phrase encadrée : les quatre recommandations sont des façons d’évaluer. C’est l’évaluation, répétée et indépendante de l’agent, qui permet d’ajouter des briques au harnais et de lui confier plus de travail sans perdre le contrôle du résultat.

Sur un parcours débutant, commenter surtout les recommandations 1, 3 et 4. Les cinq figurent au verso du mémo pour être réutilisées sur un autre dépôt.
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
:::Card{variant=soft eyebrow="L’outil de mesure" title="trysquare" size=sm}
Nous l’utilisons pour répéter chaque configuration et comparer les résultats. Vous décrivez votre expérience dans un fichier TOML et le programme qui note le code produit.

::Detail
[ai-for-dev.github.io/trysquare](https://ai-for-dev.github.io/trysquare/)
::
:::
:::Card{variant=soft eyebrow="Sous-agents et workflows" title="combo" tone=teal size=sm}
Nous l’utilisons pour lancer `explorer`, `planner`, `coder` et `reviewer`, puis pour les enchaîner dans un workflow. Chaque agent est décrit en Markdown, avec ses outils et son modèle.

::Detail
[ai-for-dev.github.io/combo](https://ai-for-dev.github.io/combo/)
::
:::
::::

<!--
Temps écoulé : 1:52 → 1:53.

Plan n° 48.

Préciser à quoi sert chaque ressource : le cours pour reconstruire les briques, Zenodo pour reprendre les 1 140 exécutions et leurs données brutes, trysquare pour refaire les campagnes ou mesurer une configuration sur son propre dépôt, et combo pour lancer les quatre rôles vus dans l’atelier. Avec combo, on peut aussi lire la trace de chaque agent et relever sa durée et ses tokens. Les deux outils s’appuient sur Pi. Le mémo reprend ces adresses.

Ouvrir les questions. S’il reste du temps, demander à la salle quelle slide d’approfondissement elle souhaite reprendre, ou quelle session elle veut examiner plus précisément.
-->
