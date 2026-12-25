"""Captures à la taille exacte et HTML figé de chaque écran, dans design/."""
import http.server, json, pathlib, re, shutil, sys, threading
sys.path.insert(0, "/home/claude/maquette/atelier")
import os; os.chdir("/home/claude/maquette/atelier")
import build; build.main()
from playwright.sync_api import sync_playwright
sys.path.insert(0, "/home/claude/maquette/dossier")
from ecrans_dossier import L, ETAPES
A = pathlib.Path("/home/claude/maquette/atelier"); D = pathlib.Path("/home/claude/maquette/dossier/design")
seuls = set(sys.argv[1:])
if not seuls and D.exists(): [shutil.rmtree(D/x, ignore_errors=True) for x in ("screens", "html")]
for x in ("screens", "html", "images"): (D/x).mkdir(parents=True, exist_ok=True)
LUCIDE = {"bell": "bell", "sun": "sun", "moon": "moon", "monitor": "monitor", "down": "chevron-down", "plus": "plus", "minus": "minus", "x": "x", "pencil": "pencil", "trash": "trash-2", "user": "user", "out": "log-out", "languages": "languages", "copy": "copy", "check": "check", "external": "external-link", "calendar": "calendar", "camera": "camera", "image": "image-plus", "eye": "eye", "alert": "circle-alert", "sachet": "pill-bottle", "pill": "pill"}
class S(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=str(A), **k)
    def translate_path(s, p): return super().translate_path('/apercu/figtree.css' if p.startswith('/figtree.css') else p)
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), S); threading.Thread(target=srv.serve_forever, daemon=True).start()
PROPRE = """(icones) => {
  const app = document.querySelector('.app').cloneNode(true), vrai = document.querySelector('.app');
  const champs = [...app.querySelectorAll('input,textarea,select')], vrais = [...vrai.querySelectorAll('input,textarea,select')];
  champs.forEach((c, i) => { const v = vrais[i].value; if (c.tagName === 'TEXTAREA') c.textContent = v; else if (c.tagName === 'SELECT') [...c.options].forEach(o => o.toggleAttribute('selected', o.value === v)); else c.setAttribute('value', v); c.toggleAttribute('disabled', vrais[i].disabled); });
  const lang = app.dataset.lang; delete app.dataset.lang;
  app.querySelectorAll('[lang]').forEach(e => { if (e.getAttribute('lang') !== lang) e.remove(); else e.replaceWith(...e.childNodes); });
  app.querySelectorAll('.nested').forEach(e => e.replaceWith(...e.childNodes));
  app.querySelectorAll('.short,.long').forEach(() => {});
  const temoin = document.createElement('div');
  const table = Object.entries(icones).map(([n, p]) => { temoin.innerHTML = `<svg>${p}</svg>`; return [temoin.firstChild.innerHTML, n]; });
  app.querySelectorAll('svg.i').forEach(s => { const t = table.find(([h]) => h === s.innerHTML); if (t) s.setAttribute('data-lucide', t[1]); else s.setAttribute('data-lucide', '?'); });
  app.querySelectorAll('img').forEach(i => i.setAttribute('src', i.getAttribute('src').replace(/^\\/images\\//, '../images/')));
  app.querySelectorAll('[aria-expanded=""]').forEach(e => e.setAttribute('aria-expanded', 'true'));
  app.normalize();
  const c = document.createTreeWalker(app, NodeFilter.SHOW_COMMENT); const m = []; while (c.nextNode()) m.push(c.currentNode); m.forEach(x => x.remove());
  return { lang, html: app.outerHTML };
}"""
VIDES = {"img", "input", "br", "hr", "meta", "link"}
def indente(html):
    lignes, prof = [], 0
    for ligne in html.split("\n"):
        l = ligne.strip()
        if not l: continue
        tags = [(m[1], m[2].lower(), m[0].endswith("/>")) for m in re.finditer(r"<(/?)([a-zA-Z][\w-]*)[^>]*>", l)]
        ferme = 0
        if l.startswith("</"):
            for f, *_ in tags:
                if f: ferme += 1
                else: break
        lignes.append("  "*max(prof-ferme, 0)+l)
        prof += sum(-1 if f else (0 if n in VIDES or auto else 1) for f, n, auto in tags)
    assert prof == 0, prof
    return "\n".join(lignes)
infos = {}
with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for nom, comp, props, (w, h), route, comment in L:
        if seuls and nom not in seuls: continue
        attrs = " ".join(f'{k}="{v}"' for k, v in props.items())
        corps = f'<div style="width: 100%"><dc-import name="{comp}" {attrs} hint-size="100%,{h}px"></dc-import></div>'
        f = A/f"apercu/_{nom}.dc.html"
        f.write_text(build.page(nom, corps, build.VIDE, {}, w, h).replace(build.POLICE, "/figtree.css"))
        pg = nav.new_page(viewport={"width": w, "height": h}, device_scale_factor=1); err = []
        pg.on("pageerror", lambda e: err.append(str(e)[:200]))
        pg.goto(f"http://127.0.0.1:{srv.server_port}/apercu/_{nom}.dc.html"); pg.wait_for_selector("body[data-pret]", timeout=8000)
        for e in ETAPES.get(nom, []): pg.click(e)
        pg.mouse.move(0, 0); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
        pg.screenshot(path=str(D/f"screens/{nom}.png"))
        r = pg.evaluate(PROPRE, {LUCIDE[k]: v for k, v in build.ICONES.items()})
        titre = nom.replace("-", " ").capitalize()
        (D/f"html/{nom}.html").write_text(f'<!doctype html>\n<html lang="{r["lang"]}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width">\n<title>{titre}</title>\n<link rel="stylesheet" href="mockup.css">\n</head>\n<body>\n{indente(r["html"])}\n</body>\n</html>\n')
        if 'data-lucide="?"' in r["html"]: err.append("icône inconnue")
        infos[nom] = dict(lang=r["lang"], theme=props.get("theme", "light"), w=w, h=h, route=route, how=comment)
        print(nom, w, h, r["lang"], err or ""); pg.close(); f.unlink()
    nav.close()
if not seuls: pathlib.Path("/home/claude/maquette/dossier/infos.json").write_text(json.dumps(infos, ensure_ascii=False, indent=1))
