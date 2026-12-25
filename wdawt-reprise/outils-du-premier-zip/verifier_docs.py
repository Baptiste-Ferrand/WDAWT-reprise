import json, pathlib, re
R=pathlib.Path("."); D=R/"design"; docs={"CLAUDE.md":(R/"CLAUDE.md").read_text(),"SPEC.md":(D/"SPEC.md").read_text()}
fr,en=(json.loads((D/f"locales/{l}.json").read_text()) for l in ("fr","en")); cles={f"{n}.{k}" for n,c in fr.items() for k in c}
assert cles=={f"{n}.{k}" for n,c in en.items() for k in c}
for n,c in fr.items():
    for k,v in c.items(): assert set(re.findall(r"\{\{\w+\}\}",v))==set(re.findall(r"\{\{\w+\}\}",en[n][k])) or (n=="dose"), (n,k)
theme=(D/"theme.css").read_text(); mk=(D/"html/mockup.css").read_text()
for nom,t in docs.items():
    for x in set(re.findall(r"`([^`\n]+)`",t)):
        if re.fullmatch(r"(design/)?(screens|html|locales|images)?/?[\w.-]+\.(css|json|md|svg)",x):
            c=[R/x,D/x,D/"html"/x,D/"locales"/x]
            if not any(p.exists() for p in c): print(nom,"fichier absent :",x)
        ns=x.split(".")[0]
        if "." in x and ns in fr and not x.endswith("…"):
            if x not in cles and not any(k.startswith(x+"_") for k in cles): print(nom,"texte absent :",x)
    for cl in set(re.findall(r"(?:text|font|bg|rounded|shadow)-[\w-]+",t)):
        g,v=cl.split("-",1); m={"text":[f"--text-{v}:",f"--color-{v}:"],"bg":[f"--color-{v}:"],"rounded":[f"--radius-{v}:"],"shadow":[f"--shadow-{v}:"],"font":[f"--font-weight-{v}:"]}[g]
        if not any(z in theme for z in m) and v not in ("bold","semibold","medium","indigo-600"): print(nom,"classe inconnue :",cl)
ecrans={p.stem for p in (D/"screens").glob("*.png")}; assert ecrans=={p.stem for p in (D/"html").glob("*.html")}
for m in set(re.findall(r"`((?:mobile-)?[a-z-]+)-\*`",docs["SPEC.md"])):
    if not [e for e in ecrans if e.startswith(m) or e.startswith("mobile-"+m)]: print("aucune image pour",m)
lots=[m for m in re.findall(r"`((?:mobile-)?[a-z-]+)-\*`",docs["SPEC.md"])]; print("images sans lot :",[e for e in sorted(ecrans) if not any(e.startswith(m) or e.startswith("mobile-"+m) for m in lots)])
for lien in re.findall(r"\]\(#([\w-]+)\)",docs["SPEC.md"]):
    titres=[re.sub(r"[^\w -]","",h.lower()).replace(" ","-") for h in re.findall(r"^## (.+)$",docs["SPEC.md"],re.M)]
    if lien not in titres: print("lien mort",lien)
code=pathlib.Path("/home/claude/wdawt/back/src/domain/exceptions.py").read_text(); codes=set(re.findall(r'code(?:: ClassVar\[str\])? = "(\w+)"',code))
print("codes d'erreur sans texte :",sorted(c for c in codes if c not in fr["errors"]))
print("ok", len(cles), "textes", len(ecrans), "écrans")
