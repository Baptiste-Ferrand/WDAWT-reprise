# Notes pour la suite

**Le prompt et les issues attendent la validation du schéma.** Ce sont des notes de travail : il n'a pas réagi à ces détails.

## Étape 5 : le ZIP des maquettes, fait

Livré le 25 décembre 2026, à ajouter dans `front/design/v0.2.0/`. Il est à côté des maquettes de la v0.1 et ne les remplace pas : `npm run screens` compare le site actuel avec `design/screens`, donc les écraser ferait échouer la CI. Chaque lot déplacera les siennes, comme l'explique le `README.md` du dossier.

## Étape 6 : le prompt pour Claude Code

### Adresses et API

Tout est dans `front/design/v0.2.0/SPEC.md` : les adresses en section 2, les formes, les appels et les erreurs en section 7. `demo.json` donne un exemple de chaque forme. Le prompt doit dire au back de partir de là, et de signaler ce qu'il change.

### Règles du back

- Un repas n'utilise que le catalogue, les aliments et les compléments de son propriétaire. Une journée n'utilise que ses propres repas.
- Un repas a au moins un aliment ou un complément.
- L'unité d'un aliment ou d'un complément est bloquée dès qu'un repas l'utilise : étendre l'erreur `dose_unit_in_use` pour un complément, ajouter `food_unit_in_use` pour un aliment.
- Si l'unité d'un complément change, ses valeurs nutritionnelles sont effacées ou redonnées : elles valaient pour l'ancienne unité.
- Ordre des verrous : utilisateur, complément, achat, aliment, repas, journée. C'est l'ordre dans lequel PostgreSQL vide les tables d'un compte supprimé, vérifié sur la base d'essai.
- Limite technique d'environ 100 lignes par repas.
- Un admin peut supprimer un repas ou une journée.

### Recherche d'un aliment

- Début de chaque mot, sans accents, « œ » lu « oe », à partir de 2 lettres.
- Un mot d'au moins 5 lettres qui finit par « s » ou « x » trouve aussi le singulier. En dessous, « maïs » ramènerait « maigre », et « noix » ramènerait « noisette ».
- Ordre : ses propres aliments, puis les noms qui commencent par le mot, puis les plus courts.
- Aucun index à ajouter : 4 ms sur les 3 323 aliments.

### Règles du front

- Le total affiché pendant la saisie est calculé dans le navigateur, seulement dans les formulaires. Partout ailleurs, il vient de l'API.
- « Prochain » se calcule avec l'heure locale du navigateur.
- L'accueil ouvre toujours la première journée de l'ordre choisi. Les maquettes le disent : « La première s'ouvre à l'accueil. »

### Documentation à mettre à jour

- `docs/database.md` : le nouveau schéma.
- `CLAUDE.md` du back : la ligne sur les mots de passe oubliés, puis les décisions de la v0.2.0.

## Étape 7 : les issues

Les dépôts découpent le travail en lots : une issue ou plus par lot, une pull request par lot, un jalon par version, un tableau commun (https://github.com/orgs/WDAWT/projects/1). Reprendre cette forme, en anglais.

Découpage possible, à confirmer :

1. Back : tables, catalogue, migrations.
2. Back : aliments et recherche. Dépend de 1.
3. Back : valeurs nutritionnelles des compléments. Dépend de 1.
4. Back : repas. Dépend de 2 et 3.
5. Back : journées, ordre, dernières journées, nombres dans les profils. Dépend de 4.
6. Front : les profils. Couleurs, règles de calcul, onglets, cartes et fiches des repas et des journées, en lecture. Dépend de 5.
7. Front : l'accueil et le menu. Dépend de 6.
8. Front : valeurs d'un complément. Dépend de 6.
9. Front : aliments et repas, en écriture. Dépend de 6.
10. Front : journées, en écriture. Dépend de 9.

Pour le front, lire vient avant écrire, parce que les onglets se voient derrière chaque fenêtre : la section 9 de `SPEC.md` dit quelles images vont avec quel lot.

## À vérifier avant de développer

- La licence de la table Ciqual 2025 : https://doi.org/10.57745/RDMHWY. L'édition 2020 est sous Licence Ouverte. La page de l'édition 2025 ne s'est pas ouverte.
- S'il existe d'autres dépôts que `back` et `front` dans https://github.com/WDAWT : la page ne s'est pas ouverte non plus.
- Une sauvegarde de la base de production avant la migration.
