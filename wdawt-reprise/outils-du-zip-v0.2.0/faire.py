"""Refait tout le ZIP des maquettes de la v0.2.0, dans l'ordre : python3 faire.py. Compter trois à cinq minutes."""
import shutil, subprocess, sys, zipfile
from chemins import ATELIER, ICI, SORTIE as D

def lancer(script, ou=ICI, obligatoire=True):
    print("==", script, flush=True); r = subprocess.run([sys.executable, script], cwd=ou)
    if r.returncode and obligatoire: raise SystemExit(f"{script} a échoué.")

lancer("donnees.py", ATELIER); lancer("extraire.py"); lancer("feuille.py"); lancer("textes.py"); lancer("donnees_zip.py")
lancer("prototype.py", ATELIER); shutil.copy(ATELIER.parent / "prototype.html", D / "prototype.html")
lancer("spec.py"); lancer("compresser.py", obligatoire=False); lancer("verifier_html.py"); lancer("verifier_docs.py"); lancer("parcours.py", ATELIER)
Z = ICI / "wdawt-maquettes-v0.2.0.zip"; Z.unlink(missing_ok=True)
with zipfile.ZipFile(Z, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p in sorted(D.rglob("*")):
        if p.is_file(): z.write(p, "v0.2.0/" + p.relative_to(D).as_posix())
print(Z.name, Z.stat().st_size // 1000, "ko")
