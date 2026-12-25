# Base de données de la v0.2.0

| Fichier | Contenu |
| --- | --- |
| `schema-v0.2.0.md`, `.pdf` et `.png` | Le document soumis à Baptiste, avec ses réponses, et le schéma relationnel seul |
| `back/` | Les fichiers à poser sur `WDAWT/back` v0.1.0 : modèles, deux migrations, catalogue |
| `essai/` | Les tests, sur une base jetable |

**Rien n'est à copier dans le dépôt avant la validation de Baptiste.** Après, `back/` sert de point de départ : les migrations y sont datées et testées, mais ni la documentation, ni l'API, ni les tests du dépôt ne sont écrits.

## Relancer les essais

Il faut Linux, git, uv et npm. Rien n'est écrit dans les dépôts : tout va dans `essai/.travail/` et `/var/tmp/wdawt-pg/`.

```bash
cd essai
bash preparer.sh                        # back v0.1.0, Python 3.15, PostgreSQL 18 sur le port 55432
.travail/venv/bin/python essai.py      # v0.1 remplie, migration, comparaison, retour, nouvelle migration
.travail/venv/bin/python regles.py     # contraintes, suppressions en cascade, totaux ; après essai.py
.travail/venv/bin/python modeles.py    # contraintes des modèles et des migrations ; après essai.py
bash pg.sh stop
```

## Refaire le catalogue

`catalogue.py` refait `ciqual-2025.csv` à l'identique, à partir des deux fichiers officiels. Ils sont dans `external-data/ciqual/ciqual` du dépôt https://github.com/openfoodfacts/openfoodfacts-server.

La licence de l'édition 2025 reste à vérifier avant l'import : https://doi.org/10.57745/RDMHWY.
