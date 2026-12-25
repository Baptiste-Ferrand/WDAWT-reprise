# Décisions

## Prises par Baptiste

### Pour tout le projet

- **Technique du front** : Vite, React, TypeScript, Tailwind et shadcn/ui. Pas de Next.js, trop pénible à empaqueter et à déployer.
- **Nom** : What Drugs Are We Taking.
- **Aspect**, choisi parmi trois directions : direction B pour la structure, la mise en forme, les bordures et l'organisation des composants ; direction C, émeraude, pour les couleurs.
- **Pas de graphiques** en v0.1.
- **Langues** : français et anglais. Thème clair et sombre. Ordinateur et téléphone.
- **Méthode** : le front se construit comme le back, avec des issues, des branches et des pull requests.

Ses autres choix pour le front (adresse de l'API, photos, versions) sont dans le `CLAUDE.md` du dépôt `front`.

### Pour la v0.2.0

**Il a validé les maquettes** le 25 décembre 2026 (« la nouvelle maquette que tu a produite et que jai valider »). Le schéma de la base attend encore sa validation.

Le brief, mot pour mot, est dans `brief-v0.2.0.md`. Dans le document du schéma, il a répondu aux cinq questions le 25 décembre 2026 :

| Question | Sa réponse |
| --- | --- |
| D'où viennent les aliments ? | D'accord : catalogue Ciqual 2025 déjà rempli, plus les aliments de chacun |
| Un complément compte-t-il dans les calories et les protéines d'un repas ? | D'accord : oui, si sa fiche a des valeurs nutritionnelles, qui sont facultatives |
| Un complément placé dans un repas change-t-il son stock ? | D'accord : non, le stock suit toujours la dose de la fiche |
| Que se passe-t-il quand on supprime un repas, un aliment ou un complément utilisé ailleurs ? | D'accord : il est retiré partout, après un avertissement qui nomme les repas ou les journées touchés |
| Où va « mot de passe oublié » ? | D'accord pour la v0.3.0. Il a ajouté : « pour le moment feature mis en pause car pas de smtp / la proposition de v0.3.0 serras une feature plus legere donc on ferras les deux en meme temps » |

## Proposées par Claude

Baptiste ne les a pas commentées une par une. Ce qui se voit dans les maquettes est validé avec elles. Le reste est à confirmer avec le schéma ou dans les issues.

**Précisées en écrivant `design/v0.2.0/SPEC.md`,** sans image pour les montrer : les dernières journées de l'accueil sont celles des autres membres ; l'accueil ouvre toujours la première journée, sans se souvenir de la dernière choisie ; un repas ouvert depuis une journée revient à la journée quand on le ferme ; un repas qui a tout perdu dit « Plus rien dedans » ; les noms des appels et des erreurs de l'API.

**Cas ajoutés à son brief :**

- un repas peut ne contenir que des compléments ;
- un aliment perso peut se compter en millilitres ;
- « Mes aliments » : une liste pour corriger ou supprimer ceux qu'on a créés ;
- dupliquer un repas ou une journée ;
- ranger ses journées ; la première s'ouvre à l'accueil ;
- un admin peut supprimer un repas ou une journée ;
- les repas et les journées se voient sans compte, comme les compléments.

**Reporté :** journal daté de ce qui a vraiment été mangé, objectifs de calories, journée prévue pour chaque jour de la semaine, copie du repas d'un autre membre, photo d'un repas, portions (« 2 œufs »), codes-barres et marques.

**Accueil :** « Ma journée » avec ses repas et leurs heures, le total du jour, les compléments à racheter, les dernières journées des membres, puis la liste des membres. `Home-later` montre où iront Entraînement et Santé.

**Signature visuelle :** la capsule. Sept capsules pour la semaine d'un complément, une capsule coupée en trois pour les glucides, protéines et lipides d'un repas (parts en calories : 4, 4 et 9 kcal par gramme), vingt-quatre capsules pour les heures d'une journée. Un pilulier vide sert d'état vide.

**Couleurs ajoutées**, tirées de la palette existante :

| Jeton | Clair | Sombre |
| --- | --- | --- |
| `--carbs` | `#93dcc0` | `#1f6b51` |
| `--protein` | `#10a877` | `#34d399` |
| `--fat` | `#0b3b2e` | `#d7f7ea` |

**Ordre des valeurs**, partout : calories, glucides, protéines, fibres, lipides. C'est celui du brief.

## Règles de calcul et d'affichage retenues

- Aliment : `valeur × quantité ÷ 100`. Complément en grammes ou en millilitres : pareil. Complément en gélules, doses, sachets, comprimés ou gouttes : `valeur × quantité`.
- Un seul arrondi, à la fin. Calories sans décimale ; grammes sans décimale à partir de 10, une en dessous.
- Fibres inconnues : elles comptent pour 0 et le total s'affiche « ≥ 17 g ».
- Une énergie au-dessus de 900 kcal pour 100 g est refusée, avec le message « Tu as peut-être recopié les kJ ».
- Nom court d'un aliment, sur les cartes : ce qui précède la première virgule ou la première parenthèse.
