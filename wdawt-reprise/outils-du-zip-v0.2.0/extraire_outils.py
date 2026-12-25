from chemins import ATELIER as A
import build


def ouvrir(nav, base, nom, comp, props, w, h):
    attrs = " ".join(f'{k}="{v}"' for k, v in props.items()); f = A / f"apercu/_{nom}.dc.html"
    corps = f'<div style="width: 100%"><dc-import name="{comp}" {attrs} hint-size="100%,{h}px"></dc-import></div>'
    f.write_text(build.page(nom, corps, build.VIDE, {}, w, h).replace(build.POLICE.replace("&", "&amp;"), "/figtree.css"))
    pg = nav.new_page(viewport={"width": w, "height": h}, device_scale_factor=1, locale="fr-FR"); pg.set_default_timeout(5000)
    pg.goto(f"{base}/apercu/_{nom}.dc.html"); pg.wait_for_selector("body[data-pret]"); f.unlink(); return pg


def jouer(pg, etapes):
    for geste, cible, *texte in etapes:
        pg.click(cible) if geste == "click" else pg.fill(cible, *texte)
        pg.wait_for_timeout(60)
