"""Place les plans de travail : canevas.py <canvas.json en ligne> -> project/canvas.json. Ne touche pas à ce que je n'ai pas créé."""
import json, pathlib, sys
from ecrans import PAGES
ICI = pathlib.Path(__file__).parent
index = json.loads(pathlib.Path(sys.argv[1]).read_text())
ancien = dict(index["boards"]); miens = {p["fichier"] + ".dc.html" for _, r in PAGES.values() for _, ps in r for p in ps}
autres = {k: v for k, v in ancien.items() if k not in miens}
boards, order, notes = {}, [], {k: v for k, v in index["notes"].items() if v.get("page") not in PAGES}
for pid, (nom, rangees) in PAGES.items():
    y = 0
    for k, (titre, plans) in enumerate(rangees):
        x, larg = 0, sum(p["w"] for p in plans) + 80 * (len(plans) - 1)
        if titre and len(plans) > 1:  # un plan seul porte déjà son titre
            notes[f"{pid}-{k}"] = {"x": 0, "y": y - 250, "text": titre, "kind": "title1", "maxW": max(larg, 1400), "page": pid}
        for p in plans:
            cle = p["fichier"] + ".dc.html"
            b = {**ancien.get(cle, {}), "x": x, "y": y, "w": p["w"], "h": p["h"], "title": p["titre"], "page": pid}
            for drapeau, oui, valeur in (("expand", not p.get("fixe"), "fill"), ("is_interactive", p.get("clic"), True)):
                if oui: b[drapeau] = valeur
                else: b.pop(drapeau, None)
            boards[cle] = b; order.append(cle); x += p["w"] + 80
        suivante = rangees[k + 1][0] if k + 1 < len(rangees) else ""
        y += max(p["h"] for p in plans) + (460 if suivante else 160)
index["boards"] = {**boards, **autres}
index["order"] = order + [k for k in index["order"] if k in autres]
index["notes"] = notes
gardees = [p for p in index["pages"] if p["id"] not in PAGES]
index["pages"] = [{"id": i, "name": n} for i, (n, _) in PAGES.items()] + gardees
index["launch"] = {**index["launch"], "view": "canvas", "page": "full-diet"}
assert set(index["order"]) == set(index["boards"]) and len(index["order"]) == len(index["boards"])
# aucun cadre n'en couvre un autre
for a in index["boards"].values():
    for b in index["boards"].values():
        if a is not b and a.get("page") == b.get("page"): assert a["x"] >= b["x"] + b["w"] or b["x"] >= a["x"] + a["w"] or a["y"] >= b["y"] + b["h"] or b["y"] >= a["y"] + a["h"], (a, b)
(ICI.parent / "project/canvas.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))
print(len(boards), "plans à moi,", len(autres), "à toi,", len(notes), "titres,", [p["name"] for p in index["pages"]])
