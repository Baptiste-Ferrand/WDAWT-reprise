"""Photographie les écrans : python3 voir.py [--vrai] [Nom...] ; sans nom, tous.

Écrit vues/Nom.png, puis la hauteur utile, les textes coupés et les erreurs. Avec --vrai, le moteur du canevas les dessine
dans vues-vrai/ et chaque image est comparée à celle de vues/."""
import sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
import build
from ecrans import ECRANS
from outils import ICI, moteur, navigateur, pret, servir

vrai = "--vrai" in sys.argv; veut = [a for a in sys.argv[1:] if not a.startswith("--")]
build.main(); base = f"{servir()}/{moteur(vrai)}/"; sortie = ICI / ("vues-vrai" if vrai else "vues"); sortie.mkdir(exist_ok=True)
MESURE = """()=>{const r=[];document.querySelectorAll('.app *').forEach(e=>{const s=getComputedStyle(e);if(e.children.length===0&&e.textContent.trim()&&s.display!=='none'&&!e.closest('.sr')&&e.scrollWidth>e.clientWidth+1&&s.overflow==='hidden')r.push(e.textContent.trim().slice(0,40))});
const a=document.querySelector('.app');if(a&&a.scrollWidth>a.clientWidth+1)r.push('DÉBORDE '+a.scrollWidth);
return [Math.max(...[...document.querySelectorAll('.app')].map(e=>e.classList.contains('shell')?0:e.scrollHeight),0),r.slice(0,6)]}"""
with sync_playwright() as pw:
    nav = navigateur(pw)
    for x in ECRANS:
        nom = x["fichier"]
        if veut and nom not in veut: continue
        pg = nav.new_page(viewport={"width": x["w"], "height": x["h"]}, device_scale_factor=2 if x["w"] < 500 else 1, locale="fr-FR"); err = []
        pg.on("pageerror", lambda e: err.append(str(e)[:300])); pg.on("console", lambda m: m.type == "error" and "404" not in m.text and err.append(m.text[:200]))
        pg.goto(f"{base}{nom}.dc.html")
        try: pret(pg, vrai)
        except Exception: err.append("pas prêt")
        f = sortie / f"{nom}.png"; pg.screenshot(path=str(f)); haut, trop = pg.evaluate(MESURE); pg.close()
        ecart = ""
        if vrai and (ICI / f"vues/{nom}.png").exists():
            a, b = Image.open(f).convert("RGB"), Image.open(ICI / f"vues/{nom}.png").convert("RGB")
            if a.size == b.size:
                n = sum(ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 24 else 0).histogram()[1:]); ecart = f"écart {100 * n / (a.width * a.height):.2f} %"
        print(f"{nom:20} {x['w']}x{x['h']} contenu {haut} {ecart}", f"coupés {trop}" if trop else "", err or "")
    nav.close()
