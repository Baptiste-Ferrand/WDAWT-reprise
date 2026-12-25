"""Captures à la taille exacte et HTML figé de chaque écran, vers v0.2.0/. python3 extraire.py [nom...]"""
import json, pathlib, re, shutil, sys
from chemins import ATELIER as A, ICI, PREMIER, SORTIE as D
from playwright.sync_api import sync_playwright
import build
from outils import navigateur, servir
from ecrans_zip import L, PLUS_TARD
from extraire_outils import jouer, ouvrir

seuls = set(sys.argv[1:])
vieux = (PREMIER / "extraire.py").read_text()
PROPRE = eval('"""' + re.search(r'PROPRE = """(.*?)"""', vieux, re.S)[1] + '"""')  # le script qui nettoie une page
exec(re.search(r'VIDES = .*?return "\\n"\.join\(lignes\)', vieux, re.S)[0])  # indente()
LUCIDE = dict(bell='bell', sun='sun', moon='moon', monitor='monitor', down='chevron-down', plus='plus', minus='minus', x='x', pencil='pencil', trash='trash-2', user='user', out='log-out', languages='languages', copy='copy', check='check', external='external-link', calendar='calendar', camera='camera', image='image-plus', eye='eye', pill='pill', alert='circle-alert', utensils='utensils', days='calendar-days', search='search', back='arrow-left', up='arrow-up', low='arrow-down', sort='arrow-up-down', apple='apple', dumbbell='dumbbell', health='heart-pulse', sachet='pill-bottle')
if not seuls: shutil.rmtree(D / "screens", ignore_errors=True); shutil.rmtree(D / "html", ignore_errors=True)
for x in ("screens", "html", "later"): (D / x).mkdir(parents=True, exist_ok=True)
build.main(); base = servir(); infos = {}

with sync_playwright() as pw:
    nav = navigateur(pw)
    for nom, comp, props, (w, h), route, comment, *suite in L:
        if seuls and nom not in seuls: continue
        pg = ouvrir(nav, base, nom, comp, props, w, h); err = []; pg.on("pageerror", lambda e: err.append(str(e)[:200]))
        jouer(pg, suite[0] if suite else [])
        pg.evaluate("document.activeElement && document.activeElement.blur()"); pg.mouse.move(0, 0); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
        pg.screenshot(path=str(D / f"screens/{nom}.png"))
        r = pg.evaluate(PROPRE, {LUCIDE[k]: v for k, v in build.ICONES.items()})
        if 'data-lucide="?"' in r["html"]: err.append("icône inconnue")
        titre = nom.replace("-", " ").capitalize()
        (D / f"html/{nom}.html").write_text(f'<!doctype html>\n<html lang="{r["lang"]}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width">\n<title>{titre}</title>\n<link rel="stylesheet" href="mockup.css">\n</head>\n<body>\n{indente(r["html"])}\n</body>\n</html>\n')
        haut = pg.evaluate("Math.max(...[...document.querySelectorAll('.app')].map(e=>e.classList.contains('shell')?0:e.scrollHeight),0)")
        infos[nom] = dict(lang=r["lang"], theme=props.get("theme", "light"), w=w, h=h, route=route, how=comment)
        if err or haut > h: print(nom, w, h, f"contenu {haut}" if haut > h else "", err or "")
        pg.close()
    for nom, comp, props, (w, h) in PLUS_TARD:
        if seuls: continue
        pg = ouvrir(nav, base, nom, comp, props, w, h); pg.wait_for_timeout(200); pg.screenshot(path=str(D / f"later/{nom}.png")); pg.close()
    nav.close()
if not seuls: (ICI / "infos.json").write_text(json.dumps(infos, ensure_ascii=False, indent=1))
print(len(infos), "écrans")
