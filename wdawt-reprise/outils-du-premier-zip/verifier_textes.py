"""Chaque texte visible de la maquette, dans les deux langues, est-il dans les fichiers de traduction ? Et l'inverse ?"""
import http.server, json, os, pathlib, re, sys, threading
sys.path[:0] = ["/home/claude/maquette/atelier", "/home/claude/maquette/dossier"]; os.chdir("/home/claude/maquette/atelier")
import build; build.main()
from playwright.sync_api import sync_playwright
from ecrans_dossier import L, ETAPES
A = pathlib.Path("/home/claude/maquette/atelier"); D = pathlib.Path("/home/claude/maquette/dossier/design")
class S(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=str(A), **k)
    def translate_path(s, p): return super().translate_path('/apercu/figtree.css' if p.startswith('/figtree.css') else p)
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), S); threading.Thread(target=srv.serve_forever, daemon=True).start()
norme = lambda t: re.sub(r"\s+", " ", t.replace("\u00a0", " ").replace("\u2019", "'")).strip()
JS = """(lang) => { const app = document.querySelector('.app').cloneNode(true); app.querySelectorAll(`[lang]`).forEach(e => { if (e.getAttribute('lang') !== lang) e.remove(); else e.replaceWith(...e.childNodes); }); app.normalize();
 const out = []; const w = document.createTreeWalker(app, NodeFilter.SHOW_TEXT); while (w.nextNode()) out.push(w.currentNode.textContent);
 app.querySelectorAll('*').forEach(e => ['aria-label','placeholder','title'].forEach(a => { if (e.getAttribute(a)) out.push(e.getAttribute(a)); })); return out; }"""
vus = {"fr": {}, "en": {}}
with sync_playwright() as pw:
    nav = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for nom, comp, props, (w, h), *_ in L:
        for lang in ("fr", "en"):
            attrs = " ".join(f'{k}="{v}"' for k, v in {**props, "lang": lang}.items()); f = A/"apercu/_t.dc.html"
            f.write_text(build.page(nom, f'<div style="width: 100%"><dc-import name="{comp}" {attrs}></dc-import></div>', build.VIDE, {}, w, h).replace(build.POLICE, "/figtree.css"))
            pg = nav.new_page(viewport={"width": w, "height": h}); pg.goto(f"http://127.0.0.1:{srv.server_port}/apercu/_t.dc.html"); pg.wait_for_selector("body[data-pret]")
            for e in ETAPES.get(nom, []): pg.click(e)
            for t in pg.evaluate(JS, lang):
                if norme(t): vus[lang].setdefault(norme(t), nom)
            pg.close()
    nav.close(); (A/"apercu/_t.dc.html").unlink()
donnees = pathlib.Path("/home/claude/maquette/atelier/src/Profile.html").read_text()+pathlib.Path("/home/claude/maquette/atelier/src/Home.html").read_text()
donnees = norme(donnees.replace("\\u2019", "'"))
for lang in ("fr", "en"):
    loc = json.loads((D/f"locales/{lang}.json").read_text()); textes = {f"{n}.{k}": norme(v) for n, c in loc.items() for k, v in c.items()}
    motifs = {k: re.compile("^"+re.sub(r"\\\{\\\{\w+\\\}\\\}", "(.+)", re.escape(v))+"$") for k, v in textes.items()}
    utiles, absents = set(), []
    for t, ou in vus[lang].items():
        ks = [k for k, m in motifs.items() if m.match(t) and v_ok(k) ] if False else [k for k, m in motifs.items() if m.match(t)]
        if ks: utiles |= set(ks); continue
        if t in donnees or re.fullmatch(r"[\d ,.:/]+|[A-Z]|FR|EN|Français|English|What Drugs Are We Taking|WDAWT|camille@example\.com|[A-Z]+10|\d{1,2} \w+\.?( \d{4})?|\w+\.? \d{1,2}(, \d{4})?", t): continue
        absents.append((t, ou))
    print(lang, "textes vus", len(vus[lang]), "| absents des fichiers :", absents); print("   jamais vus dans la maquette :", sorted(set(textes)-utiles))
