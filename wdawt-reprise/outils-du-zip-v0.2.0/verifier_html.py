"""Le HTML figé redonne-t-il exactement la capture ?"""
import json, pathlib, sys
from chemins import ICI, SORTIE as D
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
from outils import navigateur
infos = json.loads((ICI / "infos.json").read_text()); pire = []
with sync_playwright() as pw:
    nav = navigateur(pw)
    for nom, i in infos.items():
        pg = nav.new_page(viewport={"width": i["w"], "height": i["h"]}, locale="fr-FR"); rate = []; pg.on("requestfailed", lambda r: rate.append(r.url[-50:]))
        pg.goto((D / f"html/{nom}.html").as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(120); pg.screenshot(path="/tmp/h.png"); pg.close()
        a, b = Image.open("/tmp/h.png").convert("RGB"), Image.open(D / f"screens/{nom}.png").convert("RGB")
        n = sum(ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 24 else 0).histogram()[1:]) if a.size == b.size else a.width * a.height
        pire.append((100 * n / (a.width * a.height), n, nom, rate))
    nav.close()
for e, n, nom, r in sorted(pire, reverse=True)[:12]: print(f"{e:7.4f} % {n:6} px {nom} {r or ''}")
print(len(pire), "écrans")
