# Maquettes

| Chemin | Contenu |
| --- | --- |
| `prototype.html` | Le site à parcourir. Un double-clic suffit, même sans réseau |
| `captures/` | Une image par écran |
| `ecrans.md` | La liste des écrans : nom, contenu, taille |
| `project/` | Les fichiers du canevas, tels qu'ils sont en ligne. `build.py` les refait, avec des apostrophes droites et une correction : la ligne d'un complément compté en grammes, dans le formulaire d'un repas, donne ses valeurs pour 100 g |
| `atelier/` | Les sources et les scripts qui fabriquent tout le reste |

En ligne : https://claude.ai/artifact/7RMWceYpWQ5NYAkgRsUh2P. Une page s'ouvre avec `#page-full-diet`, un écran avec `#artboard-Nom`, le prototype avec `#play-Main`.

## Pages du canevas

`full-diet`, `full-diet-mobile`, `ecrans` et `mobile` (v0.1 dans le nouveau style), `etats` (états et composants), `directions` (les trois directions d'origine, en images), puis `page-o4z4xa` « Page 5 », ajoutée par Baptiste.

## Atelier

- `src/*.html` : un composant par fichier, soit un en-tête JSON, le gabarit, puis le script, séparés par `---`. Les fichiers en `_` sont des morceaux partagés.
- `base.css` : le style de la v0.1, celui de `front/design/html/mockup.css`. `plein.css` : ce que la v0.2.0 ajoute.
- `ecrans.py` : tous les plans de travail, leur page, leur taille.
- `donnees.py` : aliments, repas et journées d'exemple, avec les valeurs du catalogue. Vérifie les totaux et écrit `src/_donnees.js`.
- Raccourcis des sources : `[[t:Français|English]]`, `[[i:icône]]`, `[[inc:morceau variable]]`, `@@image@@`.

```bash
cd atelier
python3 build.py            # src/ -> ../project/ et apercu/
python3 voir.py Home Meal   # captures dans vues/ ; sans nom, tous les écrans
python3 parcours.py         # parcourt le prototype ; doit finir sur « ratés : 0 »
python3 contraste.py        # contraste des textes
python3 prototype.py        # refait ../prototype.html
```

Il faut Python 3, Playwright, Pillow et un Chrome ou un Chromium. `voir.py --vrai` et `parcours.py --vrai` utilisent le moteur du canevas : lire `artifact-type/dc-runtime.js` dans le canevas en ligne et le poser dans `atelier/vrai/`. Il ne fait pas partie de ce dossier.

## Mettre le canevas à jour

1. Lire `project/canvas.json` en ligne, puis `python3 canevas.py <copie lue>` : il replace mes cadres et garde ceux de Baptiste.
2. Envoyer seulement les fichiers changés, à partir de la dernière version en ligne.
3. Regarder le résultat dans le canevas.

Les pièges connus sont dans `../contexte/verifications.md`.
