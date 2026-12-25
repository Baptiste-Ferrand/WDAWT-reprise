"""Le prototype en un seul fichier, à ouvrir d'un double-clic : ../prototype.html. Images et police comprises, sans réseau."""
import base64, json, pathlib, re
import build

ICI = pathlib.Path(__file__).parent


def donnee(chemin, genre):
    return f"data:{genre};base64,{base64.b64encode((ICI / chemin).read_bytes()).decode()}"


build.main()
apercu = ICI / "apercu"
# Main et tous les composants qu'il appelle, avec leurs images dedans
fichiers, a_lire = {}, ["Main"]
while a_lire:
    nom = a_lire.pop()
    if nom in fichiers: continue
    texte = (apercu / f"{nom}.dc.html").read_text()
    a_lire += re.findall(r'<dc-import name="(\w+)"', texte)
    fichiers[nom] = re.sub(r"<helmet>.*?</helmet>", "<helmet></helmet>", texte, flags=re.S)
images = {f"/images/{f.name}": donnee(f"images/{f.name}", "image/webp") for f in sorted((ICI / "images").glob("*.webp"))}
sources = json.dumps(fichiers, ensure_ascii=False).replace("</", "<\\/")
police = "".join(f"@font-face{{font-family:Figtree;src:url({donnee(f'police/figtree-{n}-wght-normal.woff2', 'font/woff2')});font-weight:300 900{plage}}}"
                 for n, plage in (("latin", ""), ("latin-ext", ";unicode-range:U+0100-02BA")))
moteur = (ICI / "support.js").read_text().replace('decodeURIComponent(location.pathname.split("/").pop().replace(".dc.html", ""))', '"Main"').replace("(await (await fetch(`./${nom}.dc.html`)).text())", "FICHIERS[nom]").replace('v === true ? "" : v)', 'v === true ? "" : IMAGES[v] ?? v)')
assert all(x in moteur for x in ('"Main"', "FICHIERS[nom]", "IMAGES[v]"))
page = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>WDAWT v0.2.0, prototype Full Diet</title>
<style>{police}
body{{margin:0}}
{(ICI.parent / "project/wdawt.css").read_text()}</style>
<script>const FICHIERS = {sources};
const IMAGES = {json.dumps(images)};</script>
<script>{moteur}</script>
</head>
<body><x-dc></x-dc></body>
</html>
"""
(ICI.parent / "prototype.html").write_text(page)
print(sorted(fichiers), f"{len(page) / 1024:.0f} ko")
