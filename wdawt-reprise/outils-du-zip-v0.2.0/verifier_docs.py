"""Tout ce que citent les documents existe-t-il ? Et les données redonnent-elles les textes des images ?"""
import html, json, pathlib, re, sys
from decimal import Decimal as Dc, ROUND_HALF_UP
from chemins import SORTIE as D
DEPOT = {"../SPEC.md", "../theme.css", "design/SPEC.md", "../../CLAUDE.md", "CLAUDE.md"}  # dans le dépôt front, autour de design/v0.2.0
docs = {n: (D / n).read_text() for n in ("SPEC.md", "README.md")}
fr, en = (json.loads((D / f"locales/{l}.json").read_text()) for l in ("fr", "en")); cles = {f"{n}.{k}" for n, c in fr.items() for k in c}
theme = (D / "theme.css").read_text(); demo = json.loads((D / "demo.json").read_text()); pb = 0
def dire(*x):
    global pb; pb += 1; print("  !", *x)
ecrans = {p.stem for p in (D / "screens").glob("*.png")}; assert ecrans == {p.stem for p in (D / "html").glob("*.html")}, "captures et pages"
for nom, t in docs.items():
    for x in set(re.findall(r"`([^`\n]+)`", t)):
        if re.fullmatch(r"(\.\./)?((design|screens|html|locales|images)/)*[\w.-]+\.(css|json|md|svg|html)", x):
            if x not in DEPOT and not any(p.exists() for p in (D / x, D / "html" / x, D / "locales" / x)): dire(nom, "fichier absent :", x)
        ns = x.split(".")[0]
        if "." in x and ns in fr and " " not in x and x not in cles and not any(k.startswith(x.rstrip("…") + "_") for k in cles) and not re.search(r"\.(json|md|css)$", x): dire(nom, "texte absent :", x)
        if re.fullmatch(r"(mobile-)?[a-z]+(-[a-z]+)*-(light|dark)", x) and x not in ecrans: dire(nom, "écran absent :", x)
    for lien in re.findall(r"\]\(([^)#]*)(?:#[\w-]*)?\)", t):
        if lien and not lien.startswith("http") and lien not in DEPOT and not (D / lien).exists(): dire(nom, "lien mort :", lien)
    for ancre in re.findall(r"\]\(#([\w-]+)\)", t):
        if ancre not in [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in re.findall(r"^## (.+)$", t, re.M)]: dire(nom, "ancre morte :", ancre)
    for cl in set(re.findall(r"(?<![\w-])(?:text|font|bg|rounded|shadow)-[a-z0-9-]+", t)):
        g, v = cl.split("-", 1); m = {"text": [f"--text-{v}:", f"--color-{v}:"], "bg": [f"--color-{v}:"], "rounded": [f"--radius-{v}:"], "shadow": [f"--shadow-{v}:"], "font": [f"--font-weight-{v}:"]}[g]
        if not any(z in theme for z in m) and v not in ("bold", "semibold", "medium", "normal"): dire(nom, "classe inconnue :", cl)
    for mot in ("/home/claude", "sk-", "ghp_", "claude.ai", "’"):
        if mot in t: dire(nom, "à ne pas publier :", mot)
# Les textes entre « » d'une seule traite viennent-ils des fichiers de textes ou des pages ?
pages = {n: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", (D / f"html/{n}.html").read_text())).replace("\u00a0", " ").replace("\u202f", " ")) for n in ecrans}
tout = " ".join(pages.values()) + " " + " ".join(re.sub(r"\s+", " ", x.read_text().replace("\u00a0", " ")) for x in (D / "html").glob("*.html")) + " " + " ".join(v.replace("\u00a0", " ") for c in (fr, en) for x in c.values() for v in x.values())
for x in sorted(set(re.findall(r"« ([^«»]+) »", docs["SPEC.md"]))):
    if x.replace("**", "") not in tout: print("  ? cité, absent des images et des textes :", x)

# Données contre images
Q = lambda x, n: Dc(repr(x)).quantize(Dc(1).scaleb(-n), ROUND_HALF_UP)
def dit(x, n):
    x = Q(x, n); e, _, d = f"{x:f}".partition("."); e = re.sub(r"(?<=\d)(?=(\d{3})+$)", " ", e); d = d.rstrip("0"); return e + ("," + d if d else "")
kcal = lambda t: dit(t["energy_kcal"], 0) + " kcal"
gram = lambda x, inc=False: ("≥ " if inc else "") + dit(x, 0 if x >= 10 else 1) + " g"
macros = lambda t: [f"Glucides {gram(t['carbs'])}", f"Protéines {gram(t['protein'])}", f"Fibres {gram(t['fiber'], t['has_unknown_fiber'])}", f"Lipides {gram(t['fat'])}"]
court = lambda noms: ", ".join((n := re.split(r"[,(]", x)[0].strip()) if i == 0 else n[:1].lower() + n[1:] if (n := re.split(r"[,(]", x)[0].strip()) else "" for i, x in enumerate(noms))
qui = {u["username"]: u["id"] for u in demo["users"]["items"]}; controles = 0
def dans(ecran, *mots):
    global controles
    for m in mots:
        controles += 1
        if m not in pages[ecran]: dire(ecran, "ne montre pas :", m)
for ecran, membre in (("my-meals-light", "Camille"), ("public-meals-light", "Théo"), ("mobile-my-meals-light", "Camille")):
    for m in demo["meals"][qui[membre]]:
        dans(ecran, m["name"], *([court([x["food"]["name"] for x in m["foods"]])] if m["foods"] else ["Seulement des compléments"]))
        if m["totals"]["energy_kcal"]: dans(ecran, m["name"] + " " + kcal(m["totals"]), *macros(m["totals"]))
for ecran, membre in (("my-days-light", "Camille"), ("public-days-light", "Théo"), ("mobile-my-days-dark", "Camille")):
    for j in demo["dietDays"][qui[membre]]:
        r = j["meals"]; dans(ecran, f"{j['name']} {kcal(j['totals'])} {len(r)} repas, de {r[0]['time']} à {r[-1]['time']}", *macros(j["totals"]))
        for x in r: dans(ecran, f"{x['time']} {x['meal']['name']}" + (f" {dit(x['meal']['totals']['energy_kcal'], 0)}" if x["meal"]["totals"]["energy_kcal"] else ""))
for j in demo["latestDietDays"]: dans("home-light", j["owner"]["username"], f"{j['name']} {kcal(j['totals'])}", *macros(j["totals"]))
for x in demo["dietDays"][qui["Camille"]][0]["meals"]: dans("home-light", x["time"], x["meal"]["name"])
for a in demo["foodSearch"]["poulet filet"]: dans("meal-search-light", f"{a['name']} {dit(a['nutrition']['energy_kcal'], 0)} kcal")
un = lambda x: "–" if x is None else dit(x, 1) + " g"
for a in demo["myFoods"]: v = a["nutrition"]; dans("foods-light", f"{a['name']} {dit(v['energy_kcal'], 0)} kcal {un(v['carbs'])} {un(v['protein'])} {un(v['fiber'])} {un(v['fat'])}")
def lignes(m): return [f"{x['food']['name']} {dit(x['quantity'], 3)} g {dit(x['food']['nutrition']['energy_kcal'] * x['quantity'] / 100, 0)} " + " ".join(un(None if x['food']['nutrition'][k] is None else x['food']['nutrition'][k] * x['quantity'] / 100) for k in ("carbs", "protein", "fiber", "fat")) for x in m["foods"]]
M = {m["name"]: m for l in demo["meals"].values() for m in l}
dans("meal-mine-dark", *lignes(M["Poulet, riz et haricots verts"])); dans("meal-public-light", *lignes(M["Bol d'avoine au yaourt grec"]))
for u in demo["users"]["items"]:
    n = [str(u["supplements_count"])] + [f"{u[k]}" for k in ("meals_count", "diet_days_count") if u[k]]; mots = ["compléments", "repas", "journées"]
    dans("home-light", u["username"] + (" Toi" if u["username"] == "Camille" else "") + " " + " ".join(f"{a} {b}" for a, b in zip(n, mots)))
print(len(cles), "textes,", len(ecrans), "écrans,", controles, "valeurs comparées aux images,", pb, "problèmes")
