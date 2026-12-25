Nous allons commencer à définir la prochaine fonctionnalité majeure de la **v0.2.0 : Full Diet**.

L'objectif est d'enrichir l'application avec la gestion des repas et des journées alimentaires, tout en conservant une architecture évolutive pour les futures fonctionnalités.

## 1. Création et gestion des repas

Un repas est composé d'un ensemble d'aliments, avec leurs quantités et leurs valeurs nutritionnelles associées.

Par exemple, un repas du midi pourrait contenir :
- 200 g de riz.
- 150 g de poulet.
- 350 g de haricots.

Les valeurs nutritionnelles totales du repas doivent être calculées automatiquement :
- Calories.
- Glucides.
- Protéines.
- Fibres.
- Lipides.

Un repas peut également contenir des compléments alimentaires, dans une section facultative.

Par exemple :
- 3 g de créatine.
- 2 gélules d'oméga-3.

Il faudra s'appuyer sur le système de gestion des compléments alimentaires déjà existant.

L'utilisateur doit pouvoir ajouter autant d'aliments et de compléments qu'il le souhaite à un repas. Le fonctionnement doit rester simple et intuitif, sans complexifier inutilement cette fonctionnalité.

## 2. Création et gestion des journées alimentaires

Une journée alimentaire est composée d'un ensemble de repas associés à des horaires.

Par exemple, une journée nommée « Journée ON » pourrait contenir :

- 08 h 00 : petit-déjeuner.
- 12 h 00 : déjeuner.
- 16 h 00 : collation.
- 20 h 00 : dîner.

Chaque entrée doit faire référence à un repas précédemment créé par l'utilisateur.

Une journée doit également permettre de visualiser les valeurs nutritionnelles cumulées de l'ensemble de ses repas.

L'utilisateur doit pouvoir créer plusieurs journées alimentaires et les organiser librement.

## 3. Évolution des profils utilisateurs

Les autres utilisateurs doivent pouvoir consulter les repas et les journées alimentaires depuis les profils publics.

Il faudra donc repenser la structure des profils utilisateurs en introduisant un système d'onglets :

- Compléments alimentaires.
- Repas.
- Journées alimentaires.

Cette organisation devra être évolutive afin de pouvoir accueillir de futures fonctionnalités, notamment :
- Entraînement.
- Santé.
- Autres fonctionnalités à venir.

Il faudra adapter aussi bien la consultation de son propre profil que celle du profil des autres utilisateurs, en distinguant les actions de gestion des actions de consultation.

## 4. Analyse du backend et évolution de la base de données

Voici l'organisation GitHub du projet : https://github.com/WDAWT

Analyse les dépôts existants afin de comprendre :
- L'architecture actuelle du backend.
- La structure de la base de données.
- Les relations entre les entités existantes.
- Les conventions de développement déjà mises en place.

À partir de cette analyse, propose :
- Les nouvelles tables nécessaires.
- Les relations entre les repas, les aliments, les compléments, les journées et les utilisateurs.
- La stratégie de gestion des valeurs nutritionnelles.
- Les migrations nécessaires pour passer à la v0.2.0 sans perdre les données existantes.
- Un schéma relationnel complet de la nouvelle base de données.

Ce schéma devra être soumis à ma validation avant toute implémentation.

## 5. Mise à jour des maquettes

Mets à jour les maquettes existantes en conservant la direction artistique précédemment validée :

- **Direction B** : structure, mise en forme, bordures et organisation des composants.
- **Direction C — Émeraude** : palette de couleurs.

Les nouvelles maquettes devront notamment présenter :
- La nouvelle page d'accueil, intégrant les fonctionnalités de repas et de journées alimentaires, tout en laissant de la place aux futures fonctionnalités.
- Le profil de l'utilisateur connecté.
- Le profil public des autres utilisateurs.
- La consultation et la création d'un repas.
- La consultation et la création d'une journée alimentaire.
- Les différentes interactions nécessaires à la gestion de ces nouvelles fonctionnalités.

Conserve l'utilisation de shadcn/ui ainsi que l'approche sobre, moderne et épurée déjà validée.

## 6. Validation et préparation du développement

Nous avancerons dans l'ordre suivant :

1. Analyser l'architecture et les dépôts existants.
2. Proposer le nouveau schéma de base de données et la stratégie de migration.
3. Mettre à jour les maquettes avec les nouvelles fonctionnalités.
4. Me soumettre l'ensemble pour validation.
5. Une fois la validation obtenue, générer une archive ZIP des maquettes, comme lors de la précédente étape.
6. Rédiger un prompt complet destiné à Claude Code pour lancer le développement du backend et du frontend.
7. Préparer la liste des nouvelles issues GitHub à créer, avec leur description, leurs objectifs, leurs critères d'acceptation et leurs éventuelles dépendances.

N'hésite pas à identifier les fonctionnalités ou les cas d'utilisation que j'aurais pu oublier, en t'appuyant sur l'architecture existante. Cependant, garde un périmètre raisonnable pour cette v0.2.0.

**Pour le moment, nous restons dans une phase de conception et de validation. Ne commence pas l'implémentation et ne modifie pas les dépôts avant ma validation.**