"""Le HTML figé redonne-t-il exactement la capture ?"""
import json, pathlib, sys, cv2, numpy as np
from playwright.sync_api import sync_playwright
D = pathlib.Path("/home/claude/maquette/dossier/design"); infos = json.loads(pathlib.Path("/home/claude/maquette/dossier/infos.json").read_text()); pire = []
with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for nom, i in infos.items():
        pg = nav.new_page(viewport={"width": i["w"], "height": i["h"]}); rate = []; pg.on("requestfailed", lambda r: rate.append(r.url[-50:]))
        pg.goto((D/f"html/{nom}.html").as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(120)
        a = cv2.imdecode(np.frombuffer(pg.screenshot(), np.uint8), 1); b = cv2.imread(str(D/f"screens/{nom}.png"))
        e = (cv2.absdiff(a, b).max(axis=2) > 24).mean()*100 if a.shape == b.shape else 100
        pire.append((e, nom, rate)); pg.close()
    nav.close()
for e, n, r in sorted(pire, reverse=True)[:12]: print(f"{e:6.3f} % {n} {r or ''}")
print("écrans", len(pire), "| au pire", round(max(p[0] for p in pire), 3), "%")
