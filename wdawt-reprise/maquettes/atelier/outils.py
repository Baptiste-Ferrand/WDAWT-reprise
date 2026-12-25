"""Ce que partagent les scripts de vérification : un petit serveur local et un navigateur.

Il faut Playwright pour Python et un Chrome ou un Chromium. CHROME=/chemin/vers/chrome choisit le navigateur."""
import http.server, os, pathlib, shutil, threading

ICI = pathlib.Path(__file__).parent


class Serveur(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=str(ICI), **k)
    def translate_path(self, p): return super().translate_path("/police/figtree.css" if p.startswith("/figtree.css") else p)
    def log_message(self, *a): pass


def servir():
    """L'adresse du dossier atelier/ servi en local."""
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Serveur)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{s.server_port}"


def navigateur(pw):
    chrome = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
    return pw.chromium.launch(executable_path=chrome, args=["--no-sandbox", "--lang=fr-FR"], env={**os.environ, "LANGUAGE": "fr_FR", "LANG": "fr_FR.UTF-8"})


def moteur(vrai):
    """Le dossier à ouvrir : apercu/ avec mon petit moteur, ou apercu-vrai/ avec celui du canevas (vrai/dc-runtime.js)."""
    if not vrai:
        return "apercu"
    source = ICI / "vrai/dc-runtime.js"
    if not source.exists():
        raise SystemExit("Il manque vrai/dc-runtime.js : le lire dans le canevas (artifact-type/dc-runtime.js), sans l'envoyer nulle part.")
    shutil.rmtree(ICI / "apercu-vrai", ignore_errors=True); shutil.copytree(ICI / "apercu", ICI / "apercu-vrai"); shutil.copy(source, ICI / "apercu-vrai/support.js")
    return "apercu-vrai"


def pret(page, vrai):
    if vrai:
        page.wait_for_function("()=>{const t=document.body.innerText;return !t.includes('{{')&&(t.trim().length>20||document.querySelector('img'))}")
        page.wait_for_load_state("networkidle"); page.wait_for_timeout(350)
    else:
        page.wait_for_selector("body[data-pret]")
