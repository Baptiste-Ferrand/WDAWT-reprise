# WDAWT v0.2.0 : base de données à valider

25 décembre 2026 · copie du [document en ligne](https://claude.ai/artifact/TqVnYeDDiiNM2JEefLcmnR), révision 110

Full Diet demande six nouvelles tables et cinq colonnes facultatives sur les compléments. Aucune donnée de la v0.1 n’est modifiée ni supprimée. Les écrans sont dans [les maquettes](https://claude.ai/artifact/7RMWceYpWQ5NYAkgRsUh2P). Rien n’est commencé dans les dépôts : tout attend ta validation.

## Décisions à prendre

Cinq choix changent la base ou la façon dont le site se comporte. Le reste du document suit ma recommandation.

| Question | Ma recommandation | Sinon | Ta réponse |
| --- | --- | --- | --- |
| **D’où viennent les aliments ?** | D’un catalogue officiel déjà rempli (table Ciqual 2025 de l’Anses, 3 323 aliments, noms en français et en anglais), complété par les aliments que chacun ajoute. | Chacun saisit les valeurs de tous ses aliments à la main. | D'accord |
| **Un complément compte-t-il dans les calories et les protéines d’un repas ?** | Oui, si sa fiche a des valeurs nutritionnelles. Elles sont facultatives : utiles pour une whey, inutiles pour du zinc. | Jamais. Un repas avec une dose de whey affiche alors 24 g de protéines de moins que la réalité. | D'accord |
| **Un complément placé dans un repas change-t-il son stock ?** | Non. Le stock suit toujours la dose de la fiche ; le repas dit seulement quand le complément est pris. | Oui, mais il faut alors noter chaque jour ce qui a été mangé et pris. | D'accord |
| **Que se passe-t-il quand on supprime un repas, un aliment ou un complément utilisé ailleurs ?** | Il est retiré partout, après un avertissement qui nomme les repas ou les journées touchés. | La suppression est refusée tant qu’il est utilisé. | D'accord |
| **Où va « mot de passe oublié » ?** | En v0.3.0. Le `CLAUDE.md` du back l’annonce encore pour la v0.2.0 : il faudra corriger la ligne. | Dans la v0.2.0, en plus de Full Diet. | D'accord<br>pour le moment feature mis en pause car pas de smtp <br>la proposition de v0.3.0 serras une feature plus legere donc on ferras les deux en meme temps |

## Ce qui existe aujourd’hui

Full Diet reprend les règles déjà en place dans le back.

| La v0.1 | Full Diet |
| --- | --- |
| Architecture hexagonale : les règles métier ignorent l’API, la base et le stockage | Aliments, repas et journées suivent le même découpage. Le calcul des totaux est une règle métier |
| Six tables : `users`, `refresh_tokens`, `supplements`, `doses`, `restocks`, `notifications` | Elles restent toutes. Seule `supplements` gagne des colonnes |
| Tout appartient à un membre et part avec son compte (`ON DELETE CASCADE`) | Pareil pour les repas, les journées et les aliments perso |
| Le stock est calculé à chaque lecture, jamais enregistré | Les totaux nutritionnels aussi |
| Pendant un déploiement, l’ancienne version tourne encore un moment sur le nouveau schéma | Les migrations ne font qu’ajouter |

## Schéma relationnel complet

Un membre possède ses aliments, ses repas et ses journées, comme il possède déjà ses compléments. Un repas réunit des aliments et des compléments ; une journée réunit des repas, chacun avec son heure.

![Schéma relationnel complet de la v0.2.0 : 12 tables, dont 6 nouvelles](schema-v0.2.0.png)

Les futures fonctionnalités (entraînement, santé) suivront le même modèle : leurs propres tables, reliées à `users` par un `owner_id`, sans toucher aux autres.

## Nouvelles tables

Elles suivent les conventions de `docs/database.md` : identifiants UUID, aucune valeur par défaut, `CHECK` plutôt que des types `ENUM`, un index sur chaque clé étrangère.

### `foods` : les aliments

Une ligne sans propriétaire vient du catalogue et reste commune à tous. Une ligne avec un propriétaire est un aliment perso, que lui seul retrouve dans sa recherche.

| Colonne | Type | Contraintes | Rôle |
| --- | --- | --- | --- |
| `id` | `uuid` | clé primaire |  |
| `owner_id` | `uuid` | facultatif, vers `users`, index | Vide pour le catalogue |
| `ciqual_code` | `varchar(10)` | facultatif, unique | Code officiel, pour mettre le catalogue à jour sans doublon |
| `name` | `varchar(200)` | non vide | Le plus long nom du catalogue fait 191 caractères |
| `name_en` | `varchar(200)` | facultatif | Nom anglais, donné par le catalogue |
| `search_text` | `varchar(500)` |  | Les deux noms en minuscules et sans accents, pour la recherche |
| `unit` | `varchar(20)` | `gram` ou `milliliter` | Les valeurs sont pour 100 g ou pour 100 ml |
| `energy_kcal` | `numeric(10,3)` | de 0 à 900 | Calories. La limite repère une valeur recopiée en kJ |
| `carbs`, `protein`, `fat` | `numeric(10,3)` | de 0 à 100 | Glucides, protéines, lipides, en grammes |
| `fiber` | `numeric(10,3)` | facultatif, de 0 à 100 | Fibres. Les étiquettes ne les donnent pas toujours |
| `created_at`, `updated_at` | `timestamptz` |  |  |

Un `CHECK` impose exactement un des deux : `owner_id` ou `ciqual_code`.

### `meals` : les repas

| Colonne | Type | Contraintes | Rôle |
| --- | --- | --- | --- |
| `id` | `uuid` | clé primaire |  |
| `owner_id` | `uuid` | vers `users`, index |  |
| `name` | `varchar(100)` | non vide |  |
| `description` | `varchar(2000)` | facultatif | Recette ou préparation |
| `created_at`, `updated_at` | `timestamptz` |  |  |

### `meal_foods` et `meal_supplements` : ce que contient un repas

Ces deux tables ont la même forme. Un repas ne contient qu’une fois le même aliment ou le même complément : on change sa quantité.

| Colonne | Type | Contraintes | Rôle |
| --- | --- | --- | --- |
| `meal_id` | `uuid` | clé primaire avec la suivante, vers `meals` |  |
| `food_id` ou `supplement_id` | `uuid` | clé primaire avec la précédente, index |  |
| `position` | `smallint` | au moins 1 | Garde l’ordre choisi |
| `quantity` | `numeric(10,3)` | plus de 0 | Dans l’unité de l’aliment, ou dans le `dose_unit` du complément |

### `diet_days` : les journées

| Colonne | Type | Contraintes | Rôle |
| --- | --- | --- | --- |
| `id` | `uuid` | clé primaire |  |
| `owner_id` | `uuid` | vers `users`, index |  |
| `name` | `varchar(100)` | non vide | « Journée ON » |
| `description` | `varchar(2000)` | facultatif |  |
| `position` | `smallint` | au moins 1 | Permet de ranger ses journées dans l’ordre voulu |
| `created_at`, `updated_at` | `timestamptz` |  |  |

### `diet_day_meals` : les repas d’une journée

Le même repas peut revenir à deux heures différentes, et deux repas peuvent avoir la même heure.

| Colonne | Type | Contraintes | Rôle |
| --- | --- | --- | --- |
| `diet_day_id` | `uuid` | clé primaire à trois, vers `diet_days` |  |
| `meal_time` | `time` | clé primaire à trois | « 08:00 ». Les repas s’affichent dans l’ordre des heures |
| `meal_id` | `uuid` | clé primaire à trois, vers `meals`, index |  |

### `supplements` : cinq colonnes en plus

`energy_kcal`, `carbs`, `protein`, `fiber` et `fat`, toutes facultatives. Un `CHECK` impose les quatre valeurs principales ensemble ou aucune.

Trois règles restent dans l’application, avec des tests :

- un repas n’utilise que le catalogue, ses propres aliments et ses propres compléments ; une journée, que ses propres repas ;
- un repas contient au moins un aliment ou un complément ;
- l’unité d’un aliment ou d’un complément est bloquée dès qu’un repas l’utilise, comme elle l’est déjà après un premier achat.

## Valeurs nutritionnelles

Seules les valeurs des aliments et des compléments sont enregistrées. Les totaux d’un repas et d’une journée sont calculés à chaque lecture, comme le stock aujourd’hui. Si tu corriges un aliment, tous les repas qui l’utilisent sont justes aussitôt.

- **Aliment** : `valeur × quantité ÷ 100`.
- **Complément** compté en grammes ou en millilitres : même calcul. Compté en gélules, doses, sachets, comprimés ou gouttes : `valeur × quantité`, car sa fiche donne les valeurs d’une unité.
- **Repas** : la somme de ses aliments et des compléments qui ont des valeurs. **Journée** : la somme de ses repas.
- **Arrondi** : une seule fois, à la fin. Les calculs se font sur les valeurs exactes.
- **Fibres inconnues** : elles comptent pour 0 et le total s’affiche « ≥ 17 g », pour ne pas passer pour exact.

Ton exemple, avec les vraies valeurs du catalogue :

| Aliment | Quantité | Calories | Glucides | Protéines | Fibres | Lipides |
| --- | --- | --- | --- | --- | --- | --- |
| Riz blanc, cuit, sans sel ajouté | 200 g | 310 kcal | 66,4 g | 6,6 g | 2,8 g | 1,4 g |
| Poulet, filet sans peau grillé/poêlé, bio | 150 g | 216 kcal | 0 g | 46,7 g | 0 g | 2,7 g |
| Haricot vert, cuit | 350 g | 103 kcal | 10,5 g | 7 g | 14 g | 0,6 g |
| **Total du repas** |  | **629 kcal** | **77 g** | **60 g** | **17 g** | **4,7 g** |

### Le catalogue Ciqual

Le fichier de 2025 contient 3 484 aliments. J’en garde 3 323 : les autres n’ont pas leurs calories, glucides, protéines et lipides. Parmi ceux qui restent, 13 n’ont pas de fibres connues. « traces » devient 0, et « < 0,5 » devient 0,25. « Oeuf » et « Boeuf » reprennent leur « œ ».

La recherche compare le début des mots, sans tenir compte des accents ni du « œ ». Sinon, « œuf » ramène aussi tout ce qui contient « bœuf ». Un pluriel trouve aussi le singulier : « haricots » ramène « Haricot vert, cuit ».

Le catalogue contient des aliments simples, pas de marques. Un skyr ou une whey s’ajoutent donc à la main, comme aliment perso ou comme complément.

Sa licence ouverte, à confirmer pour l’édition 2025, demande de citer la source. Les maquettes affichent « Table Ciqual 2025, Anses » là où l’on choisit un aliment.

## Migration depuis la v0.1

Deux migrations Alembic suffisent, et elles ne font qu’ajouter :

1. **Les tables** : création des six tables, puis des cinq colonnes facultatives de `supplements`.
2. **Le catalogue** : remplissage de `foods` à partir d’un fichier CSV de 635 ko rangé avec les migrations.

Le job de migration qui existe déjà les lance toutes les deux. Tu n’as donc aucune étape à ajouter au déploiement.

J’ai essayé ces migrations sur une base PostgreSQL 18.7 jetable, remplie par ta vraie API v0.1 (4 comptes, 20 compléments, doses, achats et notifications), sans rien écrire dans tes dépôts :

| Étape | Résultat |
| --- | --- |
| Passage de la v0.1 à la v0.2.0 | Les six tables d’origine sont identiques, ligne par ligne. Moins de 2 secondes |
| Ton API v0.1 sur la nouvelle base | Lecture, ajout, modification, achat et suppression fonctionnent : les anciens pods tiennent pendant la bascule |
| Retour à la v0.1 | Données de la v0.1 toujours identiques. Les repas et les journées sont perdus |
| Nouveau passage à la v0.2.0 | Identique, 3 323 aliments |
| Modèles et migrations comparés | Aucune différence |

Si la v0.2.0 pose problème en prod, remets l’image v0.1.0 sans revenir en arrière dans la base : elle accepte le nouveau schéma, et les repas restent là.

La v0.1.0 est publiée dans les deux dépôts, et cette proposition part exactement de son contenu. Fais quand même une sauvegarde de la base de prod avant la migration.

## Cas oubliés et périmètre

Ces cas ne sont pas dans ton brief. Je les ai mis dans la v0.2.0 parce qu’on les rencontre dès les premiers jours et qu’ils coûtent peu :

- **Prise hors repas** : un repas peut ne contenir que des compléments, comme le magnésium et le zinc au coucher.
- **Boissons** : un aliment perso peut se compter en millilitres.
- **Mes aliments** : une liste pour corriger ou supprimer ceux qu’on a créés.
- **Dupliquer** un repas ou une journée : « Journée OFF » part souvent de « Journée ON ».
- **Ranger ses journées** dans l’ordre voulu.
- **Admin** : il peut supprimer un repas ou une journée, comme il le fait déjà pour un complément.
- **Public** : les repas et les journées se voient sans compte, comme les compléments. Le stock reste privé.

Ceux-ci attendent. Aucun n’oblige à refaire le schéma :

| Plus tard | Ce qu’il faudra ajouter |
| --- | --- |
| Journal daté de ce qui a vraiment été mangé | Une table qui recopie les valeurs du jour, pour que le passé ne bouge plus |
| Objectifs de calories et de protéines | Quelques colonnes facultatives sur `diet_days` |
| Journée prévue pour chaque jour de la semaine | Une colonne sur `diet_days` |
| Copier chez soi le repas d’un autre membre | Aucune table, mais une règle pour ses aliments perso et ses compléments |
| Photo d’un repas | Une colonne `image_key`, comme sur `supplements` |
| Portions : « 2 œufs », « 1 banane » | Le poids d’une pièce sur `foods` |
| Codes-barres et marques | Un autre catalogue, comme Open Food Facts |
| Mot de passe oublié | Un serveur SMTP. Prévu en v0.3.0, avec une fonctionnalité plus légère |

Une journée de la v0.2.0 est donc un modèle que l’on réutilise, pas un journal daté.

## Sources

- [Table Ciqual sur data.gouv.fr](https://www.data.gouv.fr/datasets/table-de-composition-nutritionnelle-des-aliments-ciqual/) : licence ouverte pour l’édition 2020. Elle renvoie vers [l’édition actuelle](https://doi.org/10.57745/RDMHWY), dont je n’ai pas pu ouvrir la page : sa licence reste à vérifier avant l’import.
- Fichiers Ciqual 2025 en français et en anglais, lus dans le [dépôt d’Open Food Facts](https://github.com/openfoodfacts/openfoodfacts-server/tree/main/external-data/ciqual/ciqual).
- `WDAWT/back` au commit `411617a` et `WDAWT/front` au commit `bca538b`, soit le contenu de la v0.1.0. La page de l’organisation GitHub ne s’est pas ouverte : si elle contient d’autres dépôts, je ne les ai pas vus.
