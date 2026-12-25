# Ce qui a été vérifié

## Base de données

Essais du 25 décembre 2026, sur une base PostgreSQL 18.7 jetable, remplie par la vraie API de la v0.1.0 : 4 comptes, 20 compléments, doses, achats et notifications. Ils se relancent avec `base-de-donnees/essai/`.

| Essai | Résultat |
| --- | --- |
| Passage de la v0.1 à la v0.2.0 | Les six tables d'origine sont identiques, ligne par ligne. Moins de 2 secondes |
| API v0.1.0 sur la nouvelle base | Lecture, ajout, modification, achat et suppression fonctionnent |
| Retour à la v0.1 | Données de la v0.1 identiques. Les repas et les journées sont perdus |
| Nouveau passage à la v0.2.0 | Identique, 3 323 aliments |
| Modèles et migrations comparés | Aucune différence, 26 contraintes `CHECK` identiques |
| Doublon, quantité nulle, valeur en kJ, 120 g de protéines pour 100 g, complément à moitié rempli, unité inconnue | Tous refusés par la base |
| Suppression d'un complément, d'un aliment, d'un repas, d'un compte | Retirés partout où il faut. Le catalogue reste entier |
| Total d'un repas avec aliments, aliment perso et whey | Exact |

## Maquettes

| Essai | Résultat |
| --- | --- |
| Les 85 plans de travail dessinés par le moteur du canevas, comparés à mes captures | Identiques |
| Parcours du prototype, une cinquantaine d'étapes : créer, dupliquer, modifier, supprimer, ranger, chercher, profil public, anglais, sombre | Aucune étape ratée, aucune erreur |
| Contraste des textes de 19 nouveaux écrans | Au moins 4,5, ou 3 pour les grands textes |
| Totaux affichés | Les calories s'additionnent juste partout. Les grammes diffèrent au plus de 0,1, à cause de l'arrondi |

## ZIP des maquettes

| Essai | Résultat |
| --- | --- |
| 80 captures refaites à partir des pages HTML figées | Au plus 46 pixels d'écart, au bord des photos |
| `demo.json` comparé aux images : noms, totaux, heures, nombres | 261 valeurs, aucune différence |
| Chaque texte affiché, dans les deux langues | Présent dans `locales`, sauf ce que les membres écrivent, les dates et les phrases composées |
| `design/v0.2.0/` ajouté à une copie du dépôt `front` : format, lint, types, tests, construction, comparaison des 41 écrans | Tout passe. Le site construit est identique au fichier près |
| Prototype et pages ouverts depuis le ZIP, sans réseau | Aucune erreur, aucun appel |

## Pas vérifié

- La licence de la table Ciqual **2025** et les autres dépôts de l'organisation GitHub : les pages ne se sont pas ouvertes.
- La migration sur la vraie base de production.
- Les maquettes sur un vrai téléphone ou dans Safari : seulement dans Chrome, à 390 pixels de large.

## Pièges rencontrés

- **Canevas** : relire `canvas.json` en ligne juste avant de l'envoyer, et ne changer que ses propres cadres. La page « Page 5 » et son cadre `Artboard-v1r7.dc.html` sont à Baptiste : les garder.
- **Canevas** : quand la page a été ouverte, elle réenregistre l'index. L'envoi suivant est alors refusé, même si rien n'a bougé. Comparer d'abord les deux versions.
- **Canevas** : un `{{trou}}` est une simple lecture, jamais un calcul. Pas de trou dans le `style` d'un tableau ou d'une cellule d'en-tête.
- **Canevas** : une espace insécable dans un trou peut passer à la ligne. Ajouter `white-space: nowrap`.
- **Téléphone** : un texte réservé aux lecteurs d'écran, en position absolue dans une zone qui défile, élargit la page. Son parent doit être en `position: relative`.
- **Base** : `argon2` ne s'installe pas toujours avec Python 3.15. L'essai utilise le faux du dépôt, `FakePasswordHasher`.
