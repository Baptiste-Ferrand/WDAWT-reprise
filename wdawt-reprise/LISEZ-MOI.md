# Reprendre WDAWT dans une nouvelle session

Ce dossier contient tout ce qu'on a fait : le contexte, tes décisions, le schéma de la base, les migrations testées et les maquettes.

## Avant de changer de session

Ajoute les maquettes validées au dépôt `front` : le dossier `v0.2.0` de `wdawt-maquettes-v0.2.0.zip` va dans `front/design/`. Une session dans le cloud ne voit que ce qui est sur GitHub.

## Avec Claude Code dans le cloud

1. Ouvre https://claude.ai/code, ou l'onglet Code de l'application avec l'environnement Cloud.
2. Choisis les deux dépôts, `WDAWT/back` et `WDAWT/front`, dans la même session.
3. Joins `wdawt-reprise.zip` avec le bouton « + » du message.
4. Colle ce message :

> Décompresse wdawt-reprise.zip dans un dossier à part, hors des dépôts. Lis son CLAUDE.md en entier, puis dis-moi où on en est et ce que tu attends de moi.

Si le schéma de la base te va aussi, ajoute :

> Je valide le schéma de la base. Prépare le prompt pour Claude Code et la liste des issues.

Si le bouton refuse le ZIP, mets ce dossier dans un dépôt GitHub **privé** et ajoute-le comme troisième dépôt de la session. Il ne contient aucun mot de passe, mais il contient tes messages : ne le mets pas dans `back` ni dans `front`, qui sont publics.

## À regarder toi-même

- `maquettes/prototype.html` : un double-clic ouvre le site à parcourir, même sans connexion.
- `maquettes/captures/` : une image par écran.
- `base-de-donnees/schema-v0.2.0.pdf` : le document avec tes réponses.

## Ce qui n'y est pas

- La conversation mot à mot : elle est résumée, avec tes messages.
- Le code de `back` et de `front` : il reste sur GitHub.
