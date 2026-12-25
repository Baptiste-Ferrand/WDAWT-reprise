"""Les données des maquettes, sous la forme que l'API pourrait envoyer : sortie/demo.json."""
import json, pathlib, random, sys, uuid
from decimal import Decimal as D
from chemins import BASE, SORTIE
from donnees import ALIMENTS, JOURS, PAR, PERSO, REPAS, SUPP, lignes, somme
vieux = json.loads((BASE / "demo.json").read_text())
K = ("energy_kcal", "carbs", "protein", "fiber", "fat"); C = ("kcal", "carb", "prot", "fib", "fat")
ident = lambda cle: str(uuid.UUID(int=random.Random("wdawt " + cle).getrandbits(128), version=4))
f = lambda x: None if x is None else float(D(str(x)))
nutrition = lambda v: {k: f(v[c]) for k, c in zip(K, C)}
QUI = {u["username"].lower().replace("é", "e").replace("è", "e"): u["id"] for u in vieux["users"]["items"]}
NOMS = dict(magnesium="Magnésium bisglycinate", d3="Vitamine D3", creatine="Créatine monohydrate", omega="Oméga-3", whey="Whey native vanille", electrolytes="Électrolytes", zinc="Zinc",
            wheyTheo="Whey native chocolat", spiruline="Spiruline", vitamineC="Vitamine C", collagene="Collagène marin", probiotiques="Probiotiques")
VALEURS = {NOMS[k]: nutrition(v) for k, v in SUPP.items()} | {"Whey native vanille": nutrition(SUPP["whey"])}
CREE = {"on": "2026-12-08", "off": "2026-12-08", "dimanche": "2026-12-13", "muscu": "2026-12-21", "repos": "2026-12-15", "vege": "2026-12-23", "course": "2026-12-19"}

def apres(objet, cle, neuf):
    """Ajoute des champs après un autre, pour garder un ordre lisible."""
    out = {}
    for k, v in objet.items():
        out[k] = v
        if k == cle: out |= neuf
    return out

def compte(qui): return {"supplements_count": len(vieux["supplements"][qui]), "meals_count": sum(QUI[r[0]] == qui for r in REPAS.values()), "diet_days_count": sum(QUI[j[0]] == qui for j in JOURS.values())}
def complement(s): return s | {"nutrition": VALEURS.get(s["name"])}
def aliment(cle):
    if cle in PERSO:
        nom, _, *v = PERSO[cle]; return {"id": ident("food " + cle), "owner_id": QUI["camille"], "name": nom, "name_en": None, "unit": "gram", "nutrition": nutrition(dict(zip(C, v)))}
    a = PAR[ALIMENTS[cle]]; return {"id": ident("food " + a["code"]), "owner_id": None, "name": a["fr"], "name_en": a["en"], "unit": "gram", "nutrition": nutrition(a)}
def total(L):
    t = somme(L); return {k: float(t[c]) for k, c in zip(K, C)} | {"has_unknown_fiber": any(x["fib"] is None for x in L)}
def pris(cle, qui):
    s = next(s for s in vieux["supplements"][qui] if s["name"] == NOMS[cle]); return {k: s[k] for k in ("id", "name", "image_url", "dose_unit")} | {"nutrition": VALEURS.get(s["name"])}
def repas(cle):
    qui, nom, a, s, texte = REPAS[cle]; qui = QUI[qui]
    return {"id": ident("meal " + cle), "owner_id": qui, "name": nom, "description": texte or None, "foods": [{"quantity": float(q), "food": aliment(x)} for x, q in a],
            "supplements": [{"quantity": float(q), "supplement": pris(x, qui)} for x, q in s], "totals": total(lignes(cle))}
def journee(cle):
    qui, nom, r, texte = JOURS[cle]
    return {"id": ident("day " + cle), "owner_id": QUI[qui], "name": nom, "description": texte or None, "created_at": CREE[cle] + "T18:00:00Z",
            "meals": [{"time": h, "meal": repas(x)} for h, x in r], "totals": total([l for _, x in r for l in lignes(x)])}

resume = {u["id"]: u for u in vieux["users"]["items"]}
recents = sorted((j for j in JOURS if JOURS[j][0] != "camille"), key=CREE.get, reverse=True)
demo = {
 "about": "Fictional data, on a fictional Christmas Eve, at 14:30 in Paris. People, products and shops are invented. Foods come from the Ciqual table 2025, Anses. "
          "What v0.1 already had is a real answer of the API. What is new (counts, nutrition, foods, meals, diet days) has the shapes proposed in SPEC.md, section 7: the real API will be right. Serve images/ as /demo.",
 "today": vieux["today"], "now": "14:30",
 "me": vieux["me"] | compte(vieux["me"]["id"]),
 "users": {"items": [u | compte(u["id"]) for u in vieux["users"]["items"]], "total": vieux["users"]["total"]},
 "profiles": {k: v | compte(k) for k, v in vieux["profiles"].items()},
 "supplements": {k: [complement(s) for s in v] for k, v in vieux["supplements"].items()},
 "mySupplements": [complement(s) for s in vieux["mySupplements"]],
 "restocks": vieux["restocks"], "notifications": vieux["notifications"],
 "foodSearch": {"poulet filet": [aliment(x) for x in ("pouletCru", "pouletCruBio", "pouletGrille", "pouletRouge", "poulet")], "kéfir": []},
 "myFoods": [aliment(x) for x in PERSO],
 "meals": {q: [repas(r) for r in REPAS if QUI[REPAS[r][0]] == q] for q in resume},
 "dietDays": {q: [journee(j) for j in JOURS if QUI[JOURS[j][0]] == q] for q in resume},
 "latestDietDays": [journee(j) | {"owner": {k: resume[QUI[JOURS[j][0]]][k] for k in ("id", "username", "avatar_url")}} for j in recents[:3]],
}

def ecrire(x, marge=0):
    """Une ligne tant que ça tient, sinon un élément par ligne."""
    court = json.dumps(x, ensure_ascii=False)
    if len(court) + marge <= 150 or not isinstance(x, (dict, list)) or not x: return court
    pas = " " * (marge + 1); fin = "\n" + " " * marge
    if isinstance(x, list): return "[\n" + ",\n".join(pas + ecrire(v, marge + 1) for v in x) + fin + "]"
    return "{\n" + ",\n".join(f"{pas}{json.dumps(k, ensure_ascii=False)}: {ecrire(v, marge + 1)}" for k, v in x.items()) + fin + "}"

if __name__ == "__main__":
    t = ecrire(demo) + "\n"; assert json.loads(t) == json.loads(json.dumps(demo))
    (SORTIE / "demo.json").write_text(t); print(len(t) // 1000, "ko,", t.count("\n"), "lignes")
    for q, n in (("camille", 3), ("theo", 2)): print(q, [(j["name"], round(j["totals"]["energy_kcal"])) for j in demo["dietDays"][QUI[q]]], compte(QUI[q]))
    print([(j["owner"]["username"], j["name"], round(j["totals"]["energy_kcal"])) for j in demo["latestDietDays"]])
