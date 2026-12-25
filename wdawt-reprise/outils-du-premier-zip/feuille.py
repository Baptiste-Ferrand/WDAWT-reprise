"""mockup.css : la feuille de la maquette, réduite à la direction choisie."""
import re, pathlib, shutil
src = pathlib.Path("/home/claude/maquette/project/wdawt.css").read_text()
D = pathlib.Path("design/html")
def blocs(t):
    """Découpe en règles de premier niveau, commentaires compris."""
    i = 0
    while i < len(t):
        if t[i].isspace(): j = i+1; yield t[i:j]; i = j; continue
        if t.startswith("/*", i): j = t.index("*/", i)+2; yield t[i:j]; i = j; continue
        j = t.index("{", i); p = 1; k = j+1
        while p: p += {"{": 1, "}": -1}.get(t[k], 0); k += 1
        yield t[i:k]; i = k
def garde(regle):
    sel = regle.split("{", 1)[0]
    parts = [s for s in re.split(r",(?![^()]*\))", sel) if ".dir-" not in s and "[lang=" not in s]
    if not parts: return ""
    return ",".join(parts).strip()+" {"+regle.split("{", 1)[1] if len(parts) != len(sel.split(",")) and "(" not in sel else (regle if ".dir-" not in sel and "[lang=" not in sel else ",".join(parts).strip()+" {"+regle.split("{", 1)[1])
out = []
for b in blocs(src):
    if b.startswith("@container"):
        tete, corps = b.split("{", 1); corps = corps.rsplit("}", 1)[0]
        out.append(tete+"{"+"".join(garde(x) if not x.isspace() and not x.startswith("/*") else x for x in blocs(corps))+"}")
    elif b.isspace() or b.startswith("/*"): out.append(b)
    else: out.append(garde(b))
css = "".join(out)
css = re.sub(r"/\* ---- Direction [BC][^*]*\*/\s*", "", css)
css = css.replace("/* WDAWT design tokens and components.\n   Variable names are the ones shadcn/ui reads: copy the two blocks of direction A into src/index.css. */",
 "/* Style sheet of the mockups: every size, spacing and weight is here. Read it, do not import it in the app.\n   The colours are the same as in ../theme.css. */\n@font-face { font-family: Figtree; src: url(figtree-latin.woff2) format(\"woff2\"); font-weight: 300 900; }\nbody { margin: 0; }")
css = css.replace("/* ---- Direction A, light ---- */", "/* ---- Light ---- */").replace("/* ---- Direction A, dark ---- */", "/* ---- Dark ---- */")
css = re.sub(r"\n{3,}", "\n\n", css); css = re.sub(r"(\n  )\n+(?=  )", r"\1", css)
assert ".dir-" not in css and "[lang=" not in css, [l for l in css.splitlines() if ".dir-" in l or "[lang=" in l]
(D/"mockup.css").write_text(css)
P = pathlib.Path("/home/claude/maquette/atelier")
shutil.copy(P/"package/files/figtree-latin-wght-normal.woff2", D/"figtree-latin.woff2"); shutil.copy(P/"package/LICENSE", D/"figtree-LICENSE.txt")
I = D.parent/"images"; I.mkdir(exist_ok=True)
for f in (P/"images").glob("*.webp"): shutil.copy(f, I)
shutil.rmtree(D/"images", ignore_errors=True)
(I/"logo.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g transform="rotate(45 12 12)"><path fill="#4f46e5" d="M6.6 11.3V7a5.4 5.4 0 0 1 10.8 0v4.3z"/><path fill="#b9b8f7" d="M6.6 12.7V17a5.4 5.4 0 0 0 10.8 0v-4.3z"/></g></svg>\n')
print(len(src), "->", len(css), "octets")
