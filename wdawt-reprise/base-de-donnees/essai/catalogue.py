"""Refait ../back/migrations/data/ciqual-2025.csv à partir des deux fichiers officiels.

python3 catalogue.py <dossier> [sortie.csv] ; le dossier contient CIQUAL2025_FR_2025_11_03.csv et CIQUAL2025_ENG_2025_11_03.csv,
que l'on trouve dans external-data/ciqual/ciqual du dépôt openfoodfacts/openfoodfacts-server."""
import csv, pathlib, re, sys, unicodedata
from decimal import Decimal
D = pathlib.Path(sys.argv[1]); SORTIE = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path(__file__).parent.parent / "back/migrations/data/ciqual-2025.csv"


def lire(nom):
    with open(D / nom, encoding="utf-8-sig", newline="") as f:
        lignes = list(csv.reader(f, delimiter="\t"))
    return [re.sub(r"\s+", " ", c).strip() for c in lignes[0]], lignes[1:]


titres, francais = lire("CIQUAL2025_FR_2025_11_03.csv")
_, anglais = lire("CIQUAL2025_ENG_2025_11_03.csv")


def colonne(*mots):
    return next(i for i, t in enumerate(titres) if all(m.lower() in t.lower() for m in mots))


COLONNES = [colonne("Règlement", "kcal"), colonne("Glucides"), colonne("Protéines", "6.25"), colonne("Fibres", "alimentaires"), colonne("Lipides")]


def valeur(texte):
    """« - » : inconnu. « traces » : 0. « < 0,5 » : la moitié, 0,25."""
    texte = texte.replace(",", ".").strip()
    if texte in ("-", ""):
        return None
    if "trace" in texte:
        return Decimal(0)
    return Decimal(texte.replace("<", "").strip()) / 2 if "<" in texte else Decimal(texte)


def cherchable(texte):
    texte = texte.lower().replace("œ", "oe").replace("æ", "ae").replace("ß", "ss")
    texte = "".join(c for c in unicodedata.normalize("NFD", texte) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", texte).strip()


def ecrit(v):
    """Trois décimales, comme les colonnes numeric(10,3)."""
    return "" if v is None else format(v.quantize(Decimal("0.001")).normalize(), "f")


noms_anglais = {l[6]: re.sub(r"\s+", " ", l[7]).strip() for l in anglais}
lignes = []
for l in francais:
    v = [valeur(l[c]) for c in COLONNES]
    if any(v[i] is None for i in (0, 1, 2, 4)):  # seules les fibres peuvent manquer
        continue
    nom, nom_anglais = re.sub(r"\s+", " ", l[7]).strip(), noms_anglais[l[6]]
    lignes.append([l[6], nom.replace("oeu", "œu").replace("Oeu", "Œu"), nom_anglais, cherchable(f"{nom} {nom_anglais}"), *map(ecrit, v)])
lignes.sort(key=lambda l: int(l[0]))
with open(SORTIE, "w", encoding="utf-8", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows([["ciqual_code", "name", "name_en", "search_text", "energy_kcal", "carbs", "protein", "fiber", "fat"], *lignes])
print(len(lignes), "aliments")
