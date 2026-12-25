import json, pathlib
i = json.loads(pathlib.Path("infos.json").read_text()); L = ["| Name | Address | State | Theme | Size |", "|---|---|---|---|---|"]
for n, x in i.items():
    th = {"light": "light", "dark": "dark"}[x["theme"]]; L.append(f"| `{n}` | `{x['route']}` | {x['how']} | {th} | {x['w']} × {x['h']} |")
pathlib.Path("design/SPEC.md").write_text(pathlib.Path("SPEC.modele.md").read_text().replace("@@ECRANS@@", "\n".join(L)))
print(len(i), "écrans")
