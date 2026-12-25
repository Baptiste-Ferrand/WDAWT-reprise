# Reprise du projet WDAWT

Ce dossier remplace la mémoire d'une conversation entre Baptiste et Claude, des 24 et 25 décembre 2026. Lis ce fichier en entier avant de répondre. Ouvre les autres quand tu en as besoin : la carte est à la fin.

## Où on en est

Phase de **conception** de la v0.2.0 « Full Diet » : les repas et les journées alimentaires.

**Baptiste a validé les maquettes** le 25 décembre 2026, et leur ZIP lui a été livré. **Il n'a pas encore validé le schéma de la base.** La dernière question posée attend sa réponse :

> Est-ce que tu valides aussi le schéma de la base, pour que je prépare le prompt pour Claude Code et la liste des issues GitHub ?

Ses mots, toujours en vigueur :

> Pour le moment, nous restons dans une phase de conception et de validation. Ne commence pas l'implémentation et ne modifie pas les dépôts avant ma validation.

Si son premier message ne donne pas cette validation, dis-lui en quelques lignes où on en est et repose la question. Ne fais ni prompt, ni issue, ni code avant.

| Étape de son brief | État |
| --- | --- |
| 1. Analyser les dépôts | fait |
| 2. Proposer le schéma et la migration | fait. Il a répondu « D'accord » aux cinq décisions du document |
| 3. Mettre à jour les maquettes | fait et **validé** |
| 4. Soumettre l'ensemble pour validation | maquettes validées, **schéma en attente de sa réponse** |
| 5. ZIP des maquettes, comme pour la v0.1 | fait : `wdawt-maquettes-v0.2.0.zip`. Il l'ajoute lui-même au dépôt `front`, dans `design/v0.2.0/` |
| 6. Prompt complet pour Claude Code, back et front | après la validation du schéma |
| 7. Liste des issues GitHub : description, objectifs, critères d'acceptation, dépendances | après la validation du schéma |

`contexte/suite.md` rassemble les notes pour les étapes 6 et 7.

**Les maquettes de référence sont dans le dépôt `front`, dans `design/v0.2.0/`** : commence par son `README.md`, puis son `SPEC.md`. Si le dossier n'est pas encore sur `develop`, regarde les branches et les pull requests ouvertes, puis demande à Baptiste de l'ajouter : il a le ZIP. `outils-du-zip-v0.2.0/` sait aussi le refaire.

## Baptiste

- Il parle français et tutoie. Réponds en français, court et simple, avec « tu ».
- Il est débutant en front, plus à l'aise avec le back et le déploiement. Il ne code pas lui-même : Claude Code écrit, lui relit, teste et fusionne. Dans les dépôts, il est « the maintainer ».
- Explique un terme technique la première fois qu'il apparaît.

## Le projet

WDAWT, « What Drugs Are We Taking » : un site pour montrer et suivre ses **compléments alimentaires**. Le nom est une blague : dans le code, on écrit `supplement`, jamais `drug`.

| | Dépôt | Technique | État au 25 décembre 2026 |
| --- | --- | --- | --- |
| Back | https://github.com/WDAWT/back | FastAPI, Python 3.15, architecture hexagonale, SQLAlchemy, Alembic, PostgreSQL 18, images sur S3 | v0.1.0 publiée, `develop` à `411617a` |
| Front | https://github.com/WDAWT/front | Vite, React, TypeScript, Tailwind 4, shadcn/ui | v0.1.0 publiée, `develop` à `bca538b` |

Dans chaque dépôt, `develop` et `v0.1.0` ont le même contenu. Les deux dépôts sont publics. Lis leurs `CLAUDE.md` et leurs `docs/` : ils fixent la façon de travailler. Une ligne du back est périmée : « Forgotten passwords are handled in v0.2.0 ». Baptiste l'a repoussée à la v0.3.0.

## Règles à respecter

- Aucun changement dans les dépôts avant sa validation. Ensuite, jamais de fusion, de push sur `develop` ou `main`, de changement de réglage ni de suppression sans son accord.
- Il approuve chaque changement du schéma de la base avant qu'une table existe.
- Code, commits, issues, pull requests et documentation des dépôts en anglais. Réponses à Baptiste en français.
- Jamais de secret dans un dépôt.
- Ce dossier n'a rien à faire dans `back` ni dans `front` : garde-le à côté. Il contient ses messages.

## Ce qui est décidé

Le détail et l'auteur de chaque choix sont dans `contexte/decisions.md`. L'essentiel :

- **Aspect** : structure de la direction B, palette émeraude de la direction C, shadcn/ui, approche sobre.
- **Base** : six nouvelles tables (`foods`, `meals`, `meal_foods`, `meal_supplements`, `diet_days`, `diet_day_meals`) et cinq colonnes facultatives sur `supplements`. Les totaux sont calculés à chaque lecture, jamais enregistrés.
- **Aliments** : le catalogue officiel Ciqual 2025, plus les aliments que chacun ajoute.
- **Journée** : un modèle qu'on réutilise, pas un journal daté.
- **Mot de passe oublié** : v0.3.0, car il n'y a pas encore de serveur SMTP.

## En ligne

| | Adresse | Pour les outils |
| --- | --- | --- |
| Document du schéma | https://claude.ai/artifact/TqVnYeDDiiNM2JEefLcmnR | `d9530bb1-1f35-48d7-8707-c175f509f0a2`, révision 110 |
| Maquettes | https://claude.ai/artifact/7RMWceYpWQ5NYAkgRsUh2P | `33fd5292-42f9-45e5-8a6b-d07140c50e88`, version `1798208814-c113` |

Les deux sont privés : seul le compte de Baptiste les ouvre. Les copies de ce dossier datent du 25 décembre 2026, vers 16 h. Les écrans de `design/v0.2.0/` sont ceux du canevas, à un détail près : leurs apostrophes sont droites, comme dans les textes du site. S'il les a changés depuis, c'est la version en ligne qui compte. Regarde aussi les commentaires : le document en a un, qui lui demande la licence de la table Ciqual 2025.

## Carte du dossier

| Chemin | Contenu |
| --- | --- |
| `LISEZ-MOI.md` | Pour Baptiste : comment reprendre avec ce dossier |
| `contexte/brief-v0.2.0.md` | Son brief, mot pour mot |
| `contexte/messages.md` | Ses autres messages |
| `contexte/decisions.md` | Qui a décidé quoi, et ce qui reste à confirmer |
| `contexte/verifications.md` | Ce qui a été testé, ce qui ne l'a pas été, les pièges rencontrés |
| `contexte/suite.md` | Notes pour le prompt et les issues |
| `contexte/images-de-reference/` | Les captures qu'il a envoyées au début |
| `base-de-donnees/` | Le schéma, en Markdown, PDF et image, puis les migrations et leurs tests |
| `maquettes/` | Le prototype à ouvrir d'un double-clic, les captures, les fichiers du canevas et l'atelier qui les fabrique |
| `outils-du-zip-v0.2.0/` | Les scripts qui ont fait `design/v0.2.0/`, pour le refaire si les maquettes changent |
| `outils-du-premier-zip/` | Ceux du ZIP de la v0.1. Le nouvel outil en reprend une partie |
