"""Où sont les choses. Tout se lit dans le dossier de reprise : aucun dépôt n'est nécessaire."""
import pathlib, sys
ICI = pathlib.Path(__file__).resolve().parent
ATELIER = ICI.parent / "maquettes/atelier"
PREMIER = ICI.parent / "outils-du-premier-zip"
BASE = ICI / "base-v0.1"  # ce que la v0.1.0 du dépôt front contenait
SORTIE = ICI / "v0.2.0"
sys.path.insert(0, str(ATELIER))
