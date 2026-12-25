"""Assemble les écrans : src/*.html -> project/*.dc.html, plus une copie locale pour mes captures.

Raccourcis dans les sources :
  [[t:Français|English]]  les deux langues côte à côte, le thème cache celle qui ne sert pas
  [[i:bell]]              une icône
  @@produit-zinc@@        une image d'exemple
"""

import json
import pathlib
import re
import shutil

ICI = pathlib.Path(__file__).parent
SRC, PROJET, APERCU = ICI / "src", ICI.parent / "project", ICI / "apercu"
POLICE = "https://fonts.googleapis.com/css2?family=Figtree:wght@400..800&display=swap"

ICONES = {
    "bell": '<path d="M10.27 21a2 2 0 0 0 3.46 0"/><path d="M3.26 15.33A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.67C19.41 13.96 18 12.5 18 8A6 6 0 0 0 6 8c0 4.5-1.41 5.96-2.74 7.33"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>',
    "moon": '<path d="M20.99 12.49a9 9 0 1 1-9.48-9.48c.41-.02.62.46.4.8a6 6 0 0 0 8.27 8.27c.35-.21.83 0 .81.41"/>',
    "monitor": '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "plus": '<path d="M5 12h14M12 5v14"/>',
    "minus": '<path d="M5 12h14"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "pencil": '<path d="M21.17 6.81a2.82 2.82 0 0 0-3.98-3.98L3.84 16.17a2 2 0 0 0-.5.83l-1.32 4.35a.5.5 0 0 0 .62.62l4.35-1.32a2 2 0 0 0 .83-.5zM15 5l4 4"/>',
    "trash": '<path d="M3 6h18M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M10 11v6M14 11v6"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "out": '<path d="m16 17 5-5-5-5M21 12H9M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>',
    "languages": '<path d="m5 8 6 6M4 14l6-6 2-3M2 5h12M7 2h1M22 22l-5-10-5 10M14 18h6"/>',
    "copy": '<rect width="14" height="14" x="8" y="8" rx="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "external": '<path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    "calendar": '<path d="M8 2v4M16 2v4M3 10h18"/><rect width="18" height="18" x="3" y="4" rx="2"/>',
    "camera": '<path d="M14 4a2 2 0 0 1 1.76 1.05l.49.9A2 2 0 0 0 18 7h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2h2a2 2 0 0 0 1.76-1.05l.49-.9A2 2 0 0 1 10 4z"/><circle cx="12" cy="13" r="3"/>',
    "image": '<path d="M16 5h6M19 2v6M21 11.5V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7.5"/><path d="m21 15-3.09-3.09a2 2 0 0 0-2.82 0L6 21"/><circle cx="9" cy="9" r="2"/>',
    "eye": '<path d="M2.06 12.35a1 1 0 0 1 0-.7 10.75 10.75 0 0 1 19.88 0 1 1 0 0 1 0 .7 10.75 10.75 0 0 1-19.88 0"/><circle cx="12" cy="12" r="3"/>',
    "pill": '<path d="m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7ZM8.5 8.5l7 7"/>',
    "alert": '<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>',
    "utensils": '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2zm0 0v7"/>',
    "days": '<path d="M8 2v3"/><path d="M16 2v3"/><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/><path d="M8 13h.01"/><path d="M12 13h.01"/><path d="M16 13h.01"/><path d="M8 17h.01"/><path d="M12 17h.01"/><path d="M16 17h.01"/>',
    "search": '<path d="m21 21-4.34-4.34"/><circle cx="11" cy="11" r="8"/>',
    "back": '<path d="m12 19-7-7 7-7"/><path d="M19 12H5"/>',
    "up": '<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>',
    "low": '<path d="M12 5v14"/><path d="m19 12-7 7-7-7"/>',
    "sort": '<path d="m21 16-4 4-4-4"/><path d="M17 20V4"/><path d="m3 8 4-4 4 4"/><path d="M7 4v16"/>',
    "apple": '<path d="M12 6.528V3a1 1 0 0 1 1-1"/><path d="M18.237 21A15 15 0 0 0 22 11a6 6 0 0 0-10-4.472A6 6 0 0 0 2 11a15.1 15.1 0 0 0 3.763 10 3 3 0 0 0 3.648.648 5.5 5.5 0 0 1 5.178 0A3 3 0 0 0 18.237 21"/>',
    "dumbbell": '<path d="M17.596 12.768a2 2 0 1 0 2.829-2.829l-1.768-1.767a2 2 0 0 0 2.828-2.829l-2.828-2.828a2 2 0 0 0-2.829 2.828l-1.767-1.768a2 2 0 1 0-2.829 2.829z"/><path d="m2.5 21.5 1.4-1.4"/><path d="m20.1 3.9 1.4-1.4"/><path d="M5.343 21.485a2 2 0 1 0 2.829-2.828l1.767 1.768a2 2 0 1 0 2.829-2.829l-6.364-6.364a2 2 0 1 0-2.829 2.829l1.768 1.767a2 2 0 0 0-2.828 2.829z"/><path d="m9.6 14.4 4.8-4.8"/>',
    "health": '<path d="M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5"/><path d="M3.22 13H9.5l.5-1 2 4.5 2-7 1.5 3.5h5.27"/>',
    "sachet": '<path d="M7 3h10v3.5L18.5 9v10a2 2 0 0 1-2 2h-9a2 2 0 0 1-2-2V9L7 6.5zM7 6.5h10M9 13h6"/>',
}
LOGO = (
    '<svg viewBox="0 0 24 24" aria-hidden="true"><g transform="rotate(45 12 12)">'
    '<path d="M6.6 11.3V7a5.4 5.4 0 0 1 10.8 0v4.3z" style="fill: var(--primary)"/>'
    '<path d="M6.6 12.7V17a5.4 5.4 0 0 0 10.8 0v-4.3z" style="fill: var(--pill-soft)"/></g></svg>'
)


def raccourcis(texte):
    # [[inc:meal-card m]] : le fragment src/_meal-card.html, où § devient m
    while "[[inc:" in texte:
        texte = re.sub(r"\[\[inc:([\w-]+) ([\w.]+)\]\]", lambda m: (SRC / f"_{m[1]}.html").read_text().strip().replace("§", m[2]), texte)
    texte = texte.replace("/*PARTAGE*/", (SRC / "_partage.js").read_text().strip()).replace("/*DONNEES*/", (SRC / "_donnees.js").read_text().strip())
    texte = re.sub(r"\[\[t:(.*?)\|(.*?)\]\]", r'<span lang="fr">\1</span><span lang="en">\2</span>', texte, flags=re.S)
    texte = re.sub(r"\[\[i:(\w+)\]\]", lambda m: f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICONES[m[1]]}</svg>', texte)
    return texte.replace("[[logo]]", LOGO)


def page(titre, corps, script, props, w, h):
    props = {**props, "$preview": {"width": w, "height": h}}
    attr = json.dumps(props, ensure_ascii=False).replace("&", "&amp;").replace("'", "&#39;")
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="./wdawt.css">
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{POLICE.replace("&", "&amp;")}">
<style>body{{margin:0}}</style>
</helmet>
{corps.strip()}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{attr}'>
{script.strip()}
</script>
</body>
</html>
"""


VIDE = "class Component extends DCLogic {\n  renderVals() { return {}; }\n}"


def composants():
    for f in sorted(SRC.glob("[!_]*.html")):
        entete, corps, script = re.split(r"^---$", f.read_text(), maxsplit=2, flags=re.M)
        meta = json.loads(entete)
        yield f.stem, page(meta["title"], raccourcis(corps), raccourcis(script), meta.get("props", {}), *meta["size"])


def variantes():
    from ecrans import ECRANS
    for e in ECRANS:
        if "image" in e:
            yield e["fichier"], page(e["titre"], f'<img src="/_blob/{e["image"]}" alt="Direction {e["titre"]}" style="display: block; width: {e["w"]}px; height: {e["h"]}px">', VIDE, {}, e["w"], e["h"])
        if "de" not in e:
            continue
        attrs = " ".join(f'{k}="{v}"' for k, v in e.get("props", {}).items())
        w, h = e["w"], e["h"]
        boite = f"width: {w}px; height: {h}px; overflow: hidden" if e.get("fixe") else "width: 100%"
        corps = f'<div style="{boite}"><dc-import name="{e["de"]}" {attrs} hint-size="100%,{h}px"></dc-import></div>'
        yield e["fichier"], page(e["titre"], corps, VIDE, {}, w, h)


def main():
    (PROJET / "wdawt.css").write_text((ICI / "base.css").read_text() + (ICI / "plein.css").read_text())
    ids = json.loads((ICI / "assets.json").read_text()) if (ICI / "assets.json").exists() else {}
    APERCU.mkdir(exist_ok=True)
    shutil.copy(PROJET / "wdawt.css", APERCU)
    shutil.copy(ICI / "support.js", APERCU)
    noms = []
    for nom, html in [*composants(), *variantes()]:
        noms.append(nom)
        local = re.sub(r"@@([\w-]+)@@", r"/images/\1.webp", html).replace(POLICE.replace("&", "&amp;"), "/figtree.css")
        local = re.sub(r'/_blob/\w+" alt="Direction', f'/directions/{nom}.webp" alt="Direction', local)
        (APERCU / f"{nom}.dc.html").write_text(local)
        manquantes = [m for m in re.findall(r"@@([\w-]+)@@", html) if m not in ids]
        final = re.sub(r"@@([\w-]+)@@", lambda m: ids.get(m[1], f"/_blob/{m[1]}"), html)
        (PROJET / f"{nom}.dc.html").write_text(final)
        if ids and manquantes:
            print("images sans adresse :", nom, sorted(set(manquantes)))
    print(len(noms), "fichiers")


if __name__ == "__main__":
    main()
