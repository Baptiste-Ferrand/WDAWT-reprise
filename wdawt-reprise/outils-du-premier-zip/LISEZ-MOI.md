# Les outils du premier ZIP

Ces scripts ont fait le ZIP des maquettes de la v0.1, qui est devenu `front/design/`. Ils servent de **modèles** pour celui de la v0.2.0. Ils ne se lancent pas tels quels : leurs chemins et leurs écrans sont ceux du 24 décembre 2026.

| Fichier | Rôle |
| --- | --- |
| `ecrans_dossier.py` | Les écrans du ZIP : nom, composant, état, adresse, taille |
| `extraire.py` | Captures et HTML figé de chaque écran, vers `screens/` et `html/` |
| `feuille.py` | `mockup.css`, réduit à la direction choisie, et les images |
| `textes.py` | Textes des deux langues, vers `locales/` |
| `spec.py`, `SPEC.modele.md` | La spécification, avec le tableau des écrans |
| `verifier_docs.py`, `verifier_html.py`, `verifier_textes.py` | Contrôles avant l'envoi |
| `regles-livrees-avec-le-zip.md` | Le `CLAUDE.md` livré avec le ZIP. Celui du dépôt `front` l'a remplacé |
