"""mockup.css, theme.css, police et images du dossier, à partir de ceux du dépôt."""
import shutil
from chemins import ATELIER, BASE as F, SORTIE as D
neuf = (ATELIER / "plein.css").read_text().replace('.app[data-lang="en"]', ".app:lang(en)")
assert "data-lang" not in neuf
(D / "html/mockup.css").write_text((F / "html/mockup.css").read_text().rstrip() + "\n\n" + neuf.strip() + "\n")
for f in ("figtree-latin.woff2", "figtree-LICENSE.txt"): shutil.copy(F / "html" / f, D / "html")
shutil.rmtree(D / "images", ignore_errors=True); shutil.copytree(F / "images", D / "images")
t = (F / "theme.css").read_text()
def apres(t, repere, ajout, fois=1):
    assert t.count(repere) == fois, (repere, t.count(repere)); return t.replace(repere, repere + ajout)
t = apres(t, "  --color-pill-soft: var(--pill-soft);\n", "  /* What brings the calories of a meal or of a day. */\n  --color-carbs: var(--carbs);\n  --color-protein: var(--protein);\n  --color-fat: var(--fat);\n")
t = apres(t, "  --pill-soft: #93dcc0;\n", "  --carbs: #93dcc0;\n  --protein: #10a877;\n  --fat: #0b3b2e;\n")
t = apres(t, "  --pill-soft: #1f6b51;\n", "  --carbs: #1f6b51;\n  --protein: #34d399;\n  --fat: #d7f7ea;\n")
(D / "theme.css").write_text(t); print("ok")
