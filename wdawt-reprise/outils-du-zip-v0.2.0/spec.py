"""Écrit v0.2.0/SPEC.md et v0.2.0/README.md à partir des modèles, de la liste des écrans et des textes."""
import json, pathlib, re, sys
from chemins import ICI, SORTIE as D
import textes
infos = json.loads((ICI / "infos.json").read_text()); noms = list(infos)

# Comparé aux captures de la v0.1.0, à plus de 60 pixels près. Un écran absent d'ici est nouveau.
DEPUIS = {n: "New" for n in noms} | json.loads((ICI / "depuis.json").read_text())
table = ["| Name | Address | State | Since v0.1 | Theme | Size |", "|---|---|---|---|---|---|"]
for n, i in infos.items(): table.append(f"| `{n}` | `{i['route']}` | {i['how']} | {DEPUIS[n]} | {i['theme']} | {i['w']} × {i['h']} |")

LOTS = {
 "LOT1": "`my-profile-*` but not `my-profile-english-*`, `public-profile-*`, `public-meals-*`, `public-days-*`, `my-meals-*`, `my-days-*`, `meal-mine-*`, `meal-public-*`, `day-mine-*`, `day-public-*`, `supplement-stock-*`, `supplement-added-toast-*`",
 "LOT2": "`home-*`, `profile-menu-*`, `notifications-*`, `my-profile-english-*`, `login-*`, `register-*`, `settings-*`, `account-delete-*`",
 "LOT3": "`supplement-mine-*`, `supplement-nutrition-*`, `supplement-public-*`, `supplement-add-*`, `supplement-edit-*`, `supplement-delete-*`",
 "LOT4": "`meal-search-*`, `meal-errors-*`, `meal-edit-*`, `meal-delete-*`, `meal-added-toast-*`, `food-*`, `foods-*`",
 "LOT5": "`day-errors-*`, `day-edit-*`, `day-delete-*`, `days-reorder-*`",
}
def du_lot(texte):
    dans, sauf = texte.split(" but not ")[0::1] if False else (texte, "")
    m = re.search(r"but not `([^`]+)-\*`", texte); sauf = m[1] if m else None
    prefixes = [x for x in re.findall(r"`([a-z-]+)-\*`", texte) if x != sauf]
    ok = lambda n: any(re.fullmatch(rf"(mobile-)?{p}(-[a-z-]+)?-(light|dark)", n) or re.fullmatch(rf"(mobile-)?{p}-(light|dark)", n) for p in prefixes)
    return {n for n in noms if ok(n) and not (sauf and n.startswith(sauf))}
vus = {}
for l, t in LOTS.items():
    for n in du_lot(t): vus.setdefault(n, []).append(l)
print("sans lot :", [n for n in noms if n not in vus]); print("deux lots :", {n: l for n, l in vus.items() if len(l) > 1})

spec = (ICI / "SPEC.modele.md").read_text().replace("[[TABLE]]", "\n".join(table))
for l, t in LOTS.items(): spec = spec.replace(f"[[{l}]]", t)
lis = (ICI / "README.modele.md").read_text()
for k, v in {"NEUFS": sum(len(c) for c in textes.NOUVEAUX.values()), "CHANGES": len(textes.CHANGES), "RETIRES": len(textes.RETIRES)}.items(): lis = lis.replace(f"[[{k}]]", str(v))
assert "[[" not in spec + lis
(D / "SPEC.md").write_text(spec); (D / "README.md").write_text(lis)
import collections; print(collections.Counter(DEPUIS.values()), [n for n, d in DEPUIS.items() if d == "Same"], len(spec), "caractères")
