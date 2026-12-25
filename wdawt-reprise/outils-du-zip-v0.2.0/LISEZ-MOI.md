# Le ZIP des maquettes de la v0.2.0

Ces scripts ont fabriqué `wdawt-maquettes-v0.2.0.zip`, livré à Baptiste le 25 décembre 2026. Il l'ajoute lui-même au dépôt `front`, dans `design/v0.2.0/`.

**Dans le dépôt, c'est le dossier `design/v0.2.0/` qui compte.** Ces outils ne servent qu'à le refaire si Baptiste demande un changement des maquettes avant le développement.

```bash
python3 faire.py                 # tout, puis le ZIP
python3 extraire.py home-light   # un seul écran
python3 verifier_textes.py       # chaque texte affiché a-t-il sa traduction ?
```

| Fichier | Rôle |
| --- | --- |
| `ecrans_zip.py` | Les 80 écrans : nom, composant, taille, adresse, étapes à jouer |
| `extraire.py`, `extraire_outils.py` | Captures et pages HTML figées |
| `feuille.py` | `mockup.css`, `theme.css`, police, images |
| `textes.py` | Les textes des deux langues : ceux de la v0.1.0, plus les nouveaux |
| `donnees_zip.py` | `demo.json`, sous la forme proposée pour l'API |
| `SPEC.modele.md`, `README.modele.md`, `spec.py` | Les deux documents, en anglais |
| `verifier_*.py` | Pages contre captures, textes, documents, données contre images |
| `base-v0.1/` | Ce que le dépôt `front` contenait en v0.1.0 et que ces scripts complètent |

Ajouter ou retirer un écran : `ecrans_zip.py`, puis le lot où il va dans `spec.py`. Un écran nouveau se dit « New » tout seul ; `depuis.json` ne garde que ceux de la v0.1.

Il faut Python 3, Playwright, Pillow et un Chrome ou un Chromium, comme pour `maquettes/atelier/`.
