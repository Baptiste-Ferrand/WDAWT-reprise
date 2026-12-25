"""Chaque texte visible, dans les deux langues, vient-il des fichiers de textes ou des données ? Et l'inverse ?"""
import json, pathlib, re, sys
from chemins import ATELIER, SORTIE as D
from playwright.sync_api import sync_playwright
import build, donnees
from outils import navigateur, servir
from ecrans_zip import L
from extraire_outils import ouvrir, jouer
norme = lambda t: re.sub(r"\s+", " ", t.replace("\u00a0", " ").replace("\u202f", " ").replace("\u2019", "'")).strip()
JS = """(lang) => { const app = document.querySelector('.app').cloneNode(true); app.querySelectorAll(`[lang]`).forEach(e => { if (e.getAttribute('lang') !== lang) e.remove(); else e.replaceWith(...e.childNodes); }); app.normalize();
 const out = []; const w = document.createTreeWalker(app, NodeFilter.SHOW_TEXT); while (w.nextNode()) out.push(w.currentNode.textContent);
 app.querySelectorAll('*').forEach(e => ['aria-label','placeholder','title'].forEach(a => { if (e.getAttribute(a)) out.push(e.getAttribute(a)); })); return out; }"""
build.main(); base = servir(); vus = {"fr": {}, "en": {}}
with sync_playwright() as pw:
    nav = navigateur(pw)
    for nom, comp, props, (w, h), route, comment, *suite in L:
        for lang in ("fr", "en"):
            pg = ouvrir(nav, base, "t", comp, {**props, "lang": lang}, w, h); jouer(pg, suite[0] if suite else [])
            for t in pg.evaluate(JS, lang):
                if norme(t): vus[lang].setdefault(norme(t), nom)
            pg.close()
    nav.close()
# ce qui vient des membres ou du catalogue
sources = norme((ATELIER / "src/_partage.js").read_text().replace("\\u2019", "'") + (ATELIER / "src/_donnees.js").read_text() + (ATELIER / "src/SupplementForm.html").read_text() + (ATELIER / "src/Navbar.html").read_text())
bouts = set()
for b in re.findall(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"", sources): bouts.add(norme((b[0] or b[1]).replace("\\'", "'")))
noms = {n for n in bouts if len(n) > 2}
CHIFFRES = re.compile(r"[\d ,.:/≥–?-]+( (g|ml|kcal|h|AM|PM|gélules?|comprimés?|doses?|gouttes?|sachets?|capsules?|tablets?|scoops?|drops?))?|[A-Z]|FR|EN|fr|en|Français|English|What Drugs Are We Taking|What Drugs|Are We Taking|WDAWT|camille@example\.com|[A-Z]+10|\d{1,2} [\w]+\.?( \d{4})?|\w+\.? \d{1,2}(, \d{4})?|boutique\.example")
bon = True
for lang in ("fr", "en"):
    loc = json.loads((D / f"locales/{lang}.json").read_text()); textes = {f"{n}.{k}": norme(v) for n, c in loc.items() for k, v in c.items()}
    motifs = {k: re.compile("^" + re.sub(r"\\\{\\\{\w+\\\}\\\}", "(.+)", re.escape(v)) + "$") for k, v in textes.items()}
    utiles, absents = set(), []
    for t, ou in vus[lang].items():
        exacts = [k for k, v in textes.items() if v == t]; ks = exacts or [k for k, m in motifs.items() if m.match(t) and not re.fullmatch(r"(\{\{\w+\}\}[ ,/]*)+", textes[k])]
        if ks: utiles |= set(ks); continue
        if t in noms or t.rstrip(",") in noms or CHIFFRES.fullmatch(t) or all(x.strip() in noms or CHIFFRES.fullmatch(x.strip()) for x in re.split(r", ", t)): continue
        absents.append((t, ou))
    print(f"== {lang} : {len(vus[lang])} textes vus, {len(absents)} absents des fichiers"); [print("   ", a) for a in absents]
    print("   jamais vus :", sorted(set(textes) - utiles))
