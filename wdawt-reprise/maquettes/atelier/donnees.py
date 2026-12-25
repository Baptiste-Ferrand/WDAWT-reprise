"""Aliments, repas et journées des maquettes, avec les vraies valeurs de la table Ciqual 2025.

Vérifie aussi que les totaux affichés tombent juste une fois arrondis. Écrit src/_donnees.js."""
import csv, json, pathlib
from decimal import Decimal as D, ROUND_HALF_UP
ICI = pathlib.Path(__file__).parent
CSV = ICI / "../../base-de-donnees/back/migrations/data/ciqual-2025.csv"
v = lambda x: D(x) if x else None
PAR = {l["ciqual_code"]: dict(code=l["ciqual_code"], fr=l["name"], en=l["name_en"], kcal=v(l["energy_kcal"]), carb=v(l["carbs"]), prot=v(l["protein"]), fib=v(l["fiber"]), fat=v(l["fat"])) for l in csv.DictReader(CSV.open(encoding="utf-8", newline=""))}
# clé -> code Ciqual
ALIMENTS = dict(
    riz="9104", rizComplet="9103", rizCru="9100", basmati="9125", poulet="36041", pouletGrille="36018", pouletCru="36017", pouletCruBio="36039", pouletRouge="36040", haricot="20030", haricotSurgele="20071", haricotRouge="20503",
    avoine="32140", lait="19041", banane="13005", myrtille="13028", amande="15000", saumon="26229", patate="4102", brocoli="20304", huile="17270",
    oeuf="22010", oeufCru="22000", pain="7110", avocat="13004", pates="9811", patesCompletes="9870", boeuf="6251", boeuf10="6253", quinoa="9341", epinard="20027", epinardCru="20059",
    dinde="36306", lentille="20587", lentilleCorail="20589", grec="19860", fromageBlanc="19644", thon="26039", tofu="20904", tofuFume="20912", poisChiche="20507", boulgour="9691", semoule="9683",
    pomme="13039", orange="13034", fraise="13014", cacahuete="15202", noix="15005", courgette="20313", carotte="20009", tomate="20276", concombre="20019", emmental="12115", feta="12066", mozzarella="19590",
    cabillaud="26023", crevette="10007", jambon="28910", pommeTerre="4003", soja="18900", miel="31008", chocolat="31074", houmous="25621", baguette="7001", beurre="16400", champignon="20010", salade="20295", semiComplet="9113")
PERSO = dict(  # Camille les a recopiés de l'étiquette ; la sauce n'indique pas ses fibres
    skyr=("Skyr nature", None, 62, 4, 11, 0, D("0.2")),
    sauce=("Sauce tomate maison", None, 43, 6, D("1.3"), None, D("1.5")),
    pancake=("Pancake protéiné", None, 214, 24, 18, D("2.5"), 5))
WHEY = dict(kcal=113, carb=D("1.5"), prot=24, fib=0, fat=D("1.2"))
SUPP = dict(whey=WHEY, wheyTheo=WHEY, collagene=dict(kcal=36, carb=0, prot=9, fib=0, fat=0))
REPAS = {
  # Camille
  "porridge": ("camille", "Porridge banane", [("avoine",60),("lait",200),("banane",100),("myrtille",50)], [("d3",2)], "Laisser gonfler les flocons 5 minutes dans le lait chaud, puis ajouter les fruits."),
  "poulet": ("camille", "Poulet, riz et haricots verts", [("riz",200),("poulet",150),("haricot",350)], [("creatine",5),("omega",1)], "Je cuis le riz et le poulet le dimanche pour trois jours."),
  "collation": ("camille", "Skyr, amandes et whey", [("skyr",150),("amande",20)], [("whey",1)], ""),
  "saumon": ("camille", "Saumon, patate douce et brocoli", [("saumon",140),("patate",250),("brocoli",200),("huile",10)], [("omega",1)], ""),
  "coucher": ("camille", "Avant de dormir", [], [("magnesium",2),("zinc",1)], ""),
  "oeufs": ("camille", "Œufs, pain complet et avocat", [("oeuf",120),("pain",80),("avocat",70)], [("d3",2)], ""),
  "pates": ("camille", "Pâtes bolognaise", [("pates",240),("boeuf",120),("sauce",100)], [("omega",1)], ""),
  # Théo
  "reveil": ("theo", "Au réveil", [], [("probiotiques",1),("wheyTheo",1)], ""),
  "avoineTheo": ("theo", "Bol d'avoine au yaourt grec", [("avoine",80),("grec",140),("fraise",100),("miel",15)], [("spiruline",6),("vitamineC",1)], "Je le prépare la veille et je le laisse au frais toute la nuit."),
  "boeuf": ("theo", "Bœuf, quinoa et avocat", [("quinoa",200),("boeuf",140),("avocat",80),("epinardCru",60)], [], ""),
  "shaker": ("theo", "Shaker et banane", [("lait",300),("banane",100)], [("wheyTheo",1),("creatine",5)], ""),
  "dinde": ("theo", "Dinde, lentilles et épinards", [("dinde",165),("lentille",200),("epinard",150),("huile",10)], [("collagene",1)], ""),
  "thon": ("theo", "Pâtes au thon", [("pates",260),("thon",120),("tomate",150),("huile",10)], [], ""),
  "nuit": ("theo", "Au coucher", [], [("magnesium",2)], ""),
  # Nadia, Sarah
  "tofuN": ("nadia", "Tofu, boulgour et courgettes", [("tofu",160),("boulgour",200),("courgette",200),("huile",10)], [("omega",1)], ""),
  "matinN": ("nadia", "Tartines d'houmous", [("pain",80),("houmous",60),("orange",150)], [("vitamineC",1),("d3",2)], ""),
  "soirN": ("nadia", "Pois chiches, semoule et carottes", [("poisChiche",170),("semoule",180),("carotte",150),("huile",10)], [("zinc",1)], ""),
  "matinS": ("sarah", "Pain, beurre et miel", [("baguette",100),("beurre",15),("miel",25)], [("spiruline",6)], ""),
  "midiS": ("sarah", "Cabillaud et pommes de terre", [("cabillaud",180),("pommeTerre",300),("huile",10)], [], ""),
  "gouterS": ("sarah", "Banane et amandes", [("banane",120),("amande",20)], [("electrolytes",1)], ""),
  "soirS": ("sarah", "Grande assiette de pâtes", [("pates",340),("jambon",80),("emmental",30)], [("magnesium",2)], ""),
}
JOURS = {
  "on": ("camille", "Journée ON", [("08:00","porridge"),("12:00","poulet"),("16:00","collation"),("20:00","saumon"),("22:30","coucher")], "Les jours de musculation : lundi, mercredi, vendredi et samedi."),
  "off": ("camille", "Journée OFF", [("09:30","oeufs"),("13:00","poulet"),("20:00","saumon"),("22:30","coucher")], "Sans entraînement, donc sans collation."),
  "dimanche": ("camille", "Dimanche en famille", [("10:30","oeufs"),("13:30","pates"),("20:00","poulet")], ""),
  "muscu": ("theo", "Jour de muscu", [("07:00","reveil"),("08:00","avoineTheo"),("12:30","boeuf"),("18:00","shaker"),("20:30","dinde"),("23:00","nuit")], "Cinq jours sur sept. Le shaker se prend juste après la séance."),
  "repos": ("theo", "Jour de repos", [("08:30","avoineTheo"),("13:00","thon"),("20:00","dinde"),("23:00","nuit")], ""),
  "vege": ("nadia", "Journée sans viande", [("08:00","matinN"),("12:30","tofuN"),("20:00","soirN")], ""),
  "course": ("sarah", "Veille de course", [("08:30","matinS"),("12:30","midiS"),("17:00","gouterS"),("20:00","soirS")], ""),
}
K = ("kcal", "carb", "prot", "fib", "fat")
def valeurs(a):
    if a in PERSO: n, _, *v = PERSO[a]; return dict(zip(K, [None if x is None else D(str(x)) for x in v]))
    return {k: PAR[ALIMENTS[a]][k] for k in K}
def lignes(r):
    L = [{k: None if v is None else v * q / 100 for k, v in valeurs(a).items()} for a, q in REPAS[r][2]]
    return L + [{k: D(str(v)) * q for k, v in SUPP[s].items()} for s, q in REPAS[r][3] if s in SUPP]
def somme(L): return {k: sum((x[k] or 0) for x in L) + D(0) for k in K}
def rond(x, n): return x.quantize(D(1).scaleb(-n), ROUND_HALF_UP)
if __name__ == "__main__":
    pb = 0
    for r, (qui, nom, *_ ) in REPAS.items():
        L, t = lignes(r), somme(lignes(r))
        e = {k: sum(rond(x[k] or D(0), 0 if k == "kcal" else 1) for x in L) - rond(t[k], 0 if k == "kcal" else 1) for k in K}
        mal = {k: str(v) for k, v in e.items() if v}; pb += bool(mal)
        print(f"{nom:36}", *(str(rond(t[k], 0 if k == 'kcal' else 1)) for k in K), "ÉCART "+str(mal) if mal else "")
    print()
    for j, (qui, nom, reps, _) in JOURS.items():
        L = [somme(lignes(r)) for _, r in reps]; t = somme(L)
        e = {k: sum(rond(x[k], 0 if k == "kcal" else 1) for x in L) - rond(t[k], 0 if k == "kcal" else 1) for k in K}
        mal = {k: str(v) for k, v in e.items() if v}; pb += bool(mal)
        print(f"{nom:36}", *(str(rond(t[k], 0 if k == 'kcal' else 1)) for k in K), "ÉCART "+str(mal) if mal else "")
    print("écarts :", pb)
    # Pour les composants : const foods, meals, days
    f2 = lambda x: None if x is None else float(round(D(str(x)), 3))
    n = lambda x: int(x) if x is not None and x == int(x) else x
    foods = [[a, PAR[k]["fr"].replace("oeu", "œu").replace("Oeu", "Œu"), PAR[k]["en"], *(n(f2(PAR[k][z])) for z in K)] for a, k in ALIMENTS.items()]
    foods += [[a, v[0], None, *(n(f2(x)) for x in v[2:]), 1] for a, v in PERSO.items()]
    j = lambda x: json.dumps(x, ensure_ascii=False)
    ligne = lambda L: "[\n" + "".join(f"      {j(x)},\n" for x in L) + "    ]"
    js = (f"// [id, French name, English name, then for 100 g: kcal, carbs, protein, fibre, fat, and 1 for a personal food]. Ciqual table 2025, Anses.\n    const foods = {ligne(foods)};\n"
          f"    // [id, owner, name, foods in grams, supplements in their unit, notes]\n    const meals = {ligne([[r, q, nom, a, s, t] for r, (q, nom, a, s, t) in REPAS.items()])};\n"
          f"    // [id, owner, name, times and meals, notes]\n    const days = {ligne([[d, q, nom, r, t] for d, (q, nom, r, t) in JOURS.items()])};")
    (ICI / "src/_donnees.js").write_text(js + "\n"); print(len(js), "caractères de données")
