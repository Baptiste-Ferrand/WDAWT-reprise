"""Images d'exemple des maquettes : produits, avatars et couvertures. Rien ici ne reprend une marque."""

import base64
import io
import math
import pathlib

from PIL import Image
from playwright.sync_api import sync_playwright

ICI = pathlib.Path(__file__).parent
SORTIE = ICI / "images"
SORTIE.mkdir(exist_ok=True)
POLICE = "data:font/woff2;base64," + base64.b64encode((ICI / "package/files/figtree-latin-wght-normal.woff2").read_bytes()).decode()

W, H = 800, 600


def volume(ident):
    """Ombre et reflet d'un cylindre, posés par-dessus sa couleur."""
    return f"""<linearGradient id="{ident}" x1="0" x2="1" y1="0" y2="0">
<stop offset="0" stop-color="#000" stop-opacity=".30"/><stop offset=".10" stop-color="#000" stop-opacity=".10"/>
<stop offset=".22" stop-color="#fff" stop-opacity=".30"/><stop offset=".34" stop-color="#fff" stop-opacity=".10"/>
<stop offset=".62" stop-color="#000" stop-opacity=".02"/><stop offset=".86" stop-color="#000" stop-opacity=".14"/>
<stop offset="1" stop-color="#000" stop-opacity=".34"/></linearGradient>"""


DEFS = f"""<defs>{volume('vol')}
<filter id="flou" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="flou2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter></defs>"""


def fond(haut, bas, table):
    return f"""<defs><linearGradient id="mur" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{haut}"/><stop offset="1" stop-color="{bas}"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#mur)"/><rect y="440" width="{W}" height="160" fill="{table}"/>"""


def ombre(cx, y, rx, force=0.28):
    return (
        f'<ellipse cx="{cx + 26}" cy="{y}" rx="{rx * 1.12}" ry="20" fill="#0b1030" opacity="{force * .75}" filter="url(#flou)"/>'
        f'<ellipse cx="{cx + 4}" cy="{y}" rx="{rx * .96}" ry="8" fill="#0b1030" opacity="{force}" filter="url(#flou2)"/>'
    )


def texte(x, y, mot, taille, couleur, graisse=800):
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Figtree" font-weight="{graisse}" '
        f'font-size="{taille}" letter-spacing="-2" fill="{couleur}">{mot}</text>'
    )


def couvercle(x, y, w, h, couleur, rayures=22):
    lignes = "".join(
        f'<rect x="{x + 6 + i * (w - 12) / rayures:.1f}" y="{y + 8}" width="2" height="{h - 16}" fill="#000" opacity=".13"/>'
        for i in range(rayures + 1)
    )
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{couleur}"/>{lignes}<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="url(#vol)"/>'


def pot(cx, sol, w, h, corps, capot, etiquette, mot, encre, taille=92, bande=None):
    x, y = cx - w / 2, sol - h
    lh = h * 0.56
    ly = y + h * 0.25
    trait = f'<rect x="{x}" y="{ly + lh - 26}" width="{w}" height="26" fill="{bande}"/>' if bande else ""
    return f"""{ombre(cx, sol, w / 2)}
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="{corps}"/>
<rect x="{x}" y="{ly}" width="{w}" height="{lh}" fill="{etiquette}"/>{trait}
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="url(#vol)"/>
{couvercle(x + w * .06, y - 62, w * .88, 70, capot)}
{texte(cx, ly + lh * .5 + taille * .30 - (10 if bande else 0), mot, taille, encre)}"""


def gelule(x, y, angle, a, b, l=74, d=30):
    return f"""<g transform="translate({x} {y}) rotate({angle})"><rect x="{-l / 2 + 3}" y="{-d / 2 + 9}" width="{l}" height="{d}" rx="{d / 2}" fill="#0b1030" opacity=".22" filter="url(#flou2)"/>
<path d="M{-l / 2 + d / 2} {-d / 2}H0V{d / 2}H{-l / 2 + d / 2}A{d / 2} {d / 2} 0 0 1 {-l / 2 + d / 2} {-d / 2}Z" fill="{a}"/>
<path d="M{l / 2 - d / 2} {-d / 2}H0V{d / 2}H{l / 2 - d / 2}A{d / 2} {d / 2} 0 0 0 {l / 2 - d / 2} {-d / 2}Z" fill="{b}"/>
<rect x="{-l / 2 + 12}" y="{-d / 2 + 5}" width="{l - 24}" height="5" rx="2.5" fill="#fff" opacity=".45"/></g>"""


def comprime(x, y, couleur, r=24):
    return f"""<ellipse cx="{x + 4}" cy="{y + 12}" rx="{r}" ry="{r * .42}" fill="#0b1030" opacity=".22" filter="url(#flou2)"/>
<ellipse cx="{x}" cy="{y + 7}" rx="{r}" ry="{r * .5}" fill="{couleur}"/><ellipse cx="{x}" cy="{y + 7}" rx="{r}" ry="{r * .5}" fill="#000" opacity=".16"/>
<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5}" fill="{couleur}"/><path d="M{x - r * .6} {y}L{x + r * .6} {y}" stroke="#000" stroke-opacity=".14" stroke-width="2.5"/>"""


def flacon_goutte(cx, sol, verre, etiquette, mot, encre):
    w, h = 176, 230
    x, y = cx - w / 2, sol - h
    return f"""{ombre(cx, sol, w / 2)}
<path d="M{cx - 30} {y - 34}h60v30c0 10 {w / 2 - 30} 14 {w / 2 - 30} 44V{sol - 26}a26 26 0 0 1 -26 26H{x + 26}a26 26 0 0 1 -26 -26V{y + 40}c0 -30 {w / 2 - 30} -34 {w / 2 - 30} -44Z" fill="{verre}"/>
<rect x="{x}" y="{y + 76}" width="{w}" height="112" fill="{etiquette}"/>
<path d="M{cx - 30} {y - 34}h60v30c0 10 {w / 2 - 30} 14 {w / 2 - 30} 44V{sol - 26}a26 26 0 0 1 -26 26H{x + 26}a26 26 0 0 1 -26 -26V{y + 40}c0 -30 {w / 2 - 30} -34 {w / 2 - 30} -44Z" fill="url(#vol)"/>
{couvercle(cx - 40, y - 84, 80, 56, '#1d1d24', 10)}
<path d="M{cx - 22} {y - 82}v-52a22 26 0 0 1 44 0v52Z" fill="#26262f"/><path d="M{cx - 22} {y - 82}v-52a22 26 0 0 1 44 0v52Z" fill="url(#vol)"/>
{texte(cx, y + 158, mot, 80, encre)}"""


def seau(cx, sol, corps, capot, etiquette, mot, encre, taille=78):
    w, h = 300, 262
    x, y = cx - w / 2, sol - h
    return f"""{ombre(cx, sol, w / 2)}
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{corps}"/>
<rect x="{x}" y="{y + 60}" width="{w}" height="136" fill="{etiquette}"/>
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="url(#vol)"/>
{couvercle(x - 8, y - 58, w + 16, 72, capot, 34)}
{texte(cx, y + 128 + taille * .30, mot, taille, encre)}"""


def sachet_debout(cx, sol, couleur, clair, mot, encre):
    w, h = 268, 356
    x, y = cx - w / 2, sol - h
    forme = f"M{x + 14} {y}H{x + w - 14}C{x + w - 8} {y + 80} {x + w + 10} {y + 210} {x + w} {sol - 16}Q{cx} {sol + 14} {x} {sol - 16}C{x - 10} {y + 210} {x + 8} {y + 80} {x + 14} {y}Z"
    return f"""{ombre(cx, sol, w / 2)}
<path d="{forme}" fill="{couleur}"/>
<rect x="{x + 13}" y="{y}" width="{w - 26}" height="34" fill="#000" opacity=".16"/><rect x="{x + 13}" y="{y + 44}" width="{w - 26}" height="3" fill="#fff" opacity=".35"/>
<path d="M{x + 4} {y + 150}Q{cx} {y + 136} {x + w - 4} {y + 150}V{y + 268}Q{cx} {y + 282} {x + 4} {y + 268}Z" fill="{clair}"/>
<path d="{forme}" fill="url(#vol)" opacity=".7"/>
{texte(cx, y + 232, mot, 70, encre)}"""


def stick(cx, sol, angle, couleur, clair, mot, encre):
    w, h = 74, 300
    return f"""<g transform="rotate({angle} {cx} {sol})">{ombre(cx, sol, w / 2, .2)}
<rect x="{cx - w / 2}" y="{sol - h}" width="{w}" height="{h}" rx="5" fill="{couleur}"/>
<rect x="{cx - w / 2}" y="{sol - h + 92}" width="{w}" height="128" fill="{clair}"/>
<rect x="{cx - w / 2}" y="{sol - h}" width="{w}" height="22" fill="#000" opacity=".14"/><rect x="{cx - w / 2}" y="{sol - 22}" width="{w}" height="22" fill="#000" opacity=".14"/>
<rect x="{cx - w / 2}" y="{sol - h}" width="{w}" height="{h}" rx="5" fill="url(#vol)" opacity=".65"/>
{texte(cx, sol - h + 168, mot, 34, encre)}</g>"""


def tube(cx, sol, corps, capot, mot, encre):
    w, h = 116, 320
    x, y = cx - w / 2, sol - h
    return f"""{ombre(cx, sol, w / 2)}
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{corps}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="url(#vol)"/>
{couvercle(x - 4, y - 46, w + 8, 58, capot, 12)}
{texte(cx, y + 176, mot, 76, encre)}"""


SOL = 494
PRODUITS = {
    "magnesium": fond("#DEDCF4", "#CFCCEE", "#C3BFE8")
    + pot(372, SOL, 236, 262, "#F7F7FB", "#3B34B8", "#4F46E5", "Mg", "#fff", 104)
    + gelule(560, 500, -14, "#4F46E5", "#F7F7FB") + gelule(618, 528, 22, "#4F46E5", "#F7F7FB") + gelule(538, 548, 6, "#4F46E5", "#F7F7FB"),
    "vitamine-d3": fond("#F3E7CF", "#ECDBB9", "#E3CC9F") + flacon_goutte(400, SOL + 6, "#8A4B12", "#FBF4E4", "D3", "#8A4B12"),
    "creatine": fond("#DCE3EE", "#CBD5E5", "#BCC8DC") + seau(400, SOL + 4, "#1C1E27", "#2A2D3A", "#F4F6FA", "Créatine", "#1C1E27", 62),
    "omega-3": fond("#D3E7EB", "#BFDBE1", "#AECFD7")
    + pot(380, SOL, 226, 256, "#D98A1F", "#F4F6F8", "#0F5E6E", "Ω3", "#fff", 100)
    + gelule(566, 510, 18, "#E9A23B", "#F0B75C", 66, 34) + gelule(612, 546, -10, "#E9A23B", "#F0B75C", 66, 34),
    "whey": fond("#F0DFDC", "#E7CFCB", "#DDBFBA") + sachet_debout(400, SOL + 4, "#7A2436", "#F9EDEA", "Whey", "#7A2436"),
    "zinc": fond("#DAE7DF", "#C8DACF", "#B9CEC1")
    + tube(370, SOL, "#2F6B55", "#F3F6F4", "Zn", "#fff") + comprime(496, 502, "#F3F6F4") + comprime(552, 530, "#F3F6F4") + comprime(478, 548, "#F3F6F4"),
    "spiruline": fond("#D9E8D3", "#C6DBBE", "#B5CDAB")
    + pot(386, SOL, 230, 258, "#1F5A3A", "#D9C08C", "#EAF3E4", "Spiru", "#1F5A3A", 72)
    + comprime(562, 512, "#1F5A3A", 20) + comprime(602, 538, "#1F5A3A", 20) + comprime(546, 552, "#1F5A3A", 20),
    "vitamine-c": fond("#FAE3CD", "#F4D0AE", "#ECBF94")
    + tube(404, SOL, "#F07A1C", "#FFF5EA", "C", "#fff") + comprime(530, 516, "#F7A451", 28) + comprime(300, 540, "#F7A451", 28),
    "collagene": fond("#EEDFEB", "#E2CADD", "#D6B8D0")
    + stick(452, SOL + 14, 9, "#B0508F", "#FBF1F8", "Coll", "#8D3A71") + stick(346, SOL + 14, -7, "#B0508F", "#FBF1F8", "Coll", "#8D3A71"),
    "probiotiques": fond("#D9E4F6", "#C6D6F0", "#B5C8E8")
    + pot(376, SOL, 222, 250, "#F6F8FC", "#1F4E9C", "#2D68C8", "Pro", "#fff", 86)
    + gelule(556, 504, 12, "#2D68C8", "#F6F8FC") + gelule(604, 540, -18, "#2D68C8", "#F6F8FC"),
}


# ---- Avatars : portraits sans visage, à plat ---------------------------------------------------

def portrait(fond_, peau, cou, habit, derriere, devant, extra=""):
    return f"""<rect width="200" height="200" fill="{fond_}"/>{derriere}
<path d="M22 204C24 160 58 146 100 146S176 160 178 204Z" fill="{habit}"/>
<path d="M83 112h34v34c0 12-34 12-34 0Z" fill="{cou}"/>
<path d="M66 84c0-26 14-42 34-42s34 16 34 42c0 28-16 48-34 48S66 112 66 84Z" fill="{peau}"/>{devant}{extra}"""


AVATARS = {
    # carré long, frange
    "camille": portrait("#C9CDF8", "#F2C7A5", "#DDA982", "#3B34B8",
        '<path d="M52 92c0-42 20-62 48-62s48 20 48 62v44c0 8-6 12-14 12H66c-8 0-14-4-14-12Z" fill="#5A2E1C"/>',
        '<path d="M64 88c0-32 14-48 36-48s36 16 36 48c-6-12-14-18-22-20-10 10-32 14-50 20Z" fill="#5A2E1C"/>'),
    # cheveux courts, barbe
    "theo": portrait("#BFD9D2", "#E8B78F", "#CF9A72", "#20343B", "",
        '<path d="M64 80c-4-32 14-46 38-46 26 0 38 16 33 46-3-10-6-16-12-20-14 4-34 4-46-2-6 5-10 12-13 22Z" fill="#23181A"/>'
        '<path d="M66 88c2 32 18 48 34 48s32-16 34-48c-3 10-8 16-14 17-10-5-30-5-40 0-6-1-11-7-14-17Z" fill="#23181A"/>'),
    # chignon
    "alice": portrait("#F6D9B8", "#F5D3B8", "#E2B493", "#B4532A",
        '<circle cx="100" cy="28" r="20" fill="#C77A2B"/>',
        '<path d="M62 86c0-34 16-50 38-50s38 16 38 50c-4-18-14-28-38-28S66 68 62 86Z" fill="#C77A2B"/>'),
    # afro
    "nadia": portrait("#EBC9D6", "#8D5637", "#74432A", "#F4F1F6",
        '<circle cx="100" cy="76" r="58" fill="#1F1416"/>',
        '<path d="M64 84c0-30 15-44 36-44s36 14 36 44c-5-14-17-22-36-22S69 70 64 84Z" fill="#1F1416"/>'),
    # casquette
    "hugo": portrait("#C6D8F2", "#EFC3A0", "#D7A47E", "#D9A441", "",
        '<path d="M62 74c0-26 16-40 38-40s38 14 38 40Z" fill="#1F4E9C"/><path d="M96 74h58c4 0 4 8-2 9-18 3-38 2-56-1Z" fill="#183E7D"/>'),
    # voile
    "ines": portrait("#D7E4CF", "#E3AF86", "#CB9468", "#2F6B55",
        '<path d="M48 96c0-42 22-64 52-64s52 22 52 64c0 34 10 66 14 108H34c4-42 14-74 14-108Z" fill="#3D8468"/>',
        '<path d="M60 90c0-32 16-50 40-50s40 18 40 50c0 24-12 46-22 58 10-16 16-36 14-56-2-22-14-34-32-34S70 70 68 92c-2 20 4 40 14 56-10-12-22-34-22-58Z" fill="#3D8468"/>'
        '<path d="M70 128c10 14 50 14 60 0l22 76H48Z" fill="#37775E"/>'),
    # boucles courtes, lunettes
    "maxime": portrait("#E2DDD3", "#B97A50", "#9C6340", "#6B6FD8",
        "",
        '<g fill="#2A1A14"><circle cx="72" cy="58" r="16"/><circle cx="88" cy="44" r="17"/><circle cx="108" cy="42" r="17"/><circle cx="126" cy="54" r="16"/><circle cx="100" cy="56" r="18"/></g>',
        '<g fill="none" stroke="#1C1E27" stroke-width="4.5"><circle cx="85" cy="90" r="13"/><circle cx="115" cy="90" r="13"/><path d="M98 88q2-3 4 0"/></g>'),
    # longs cheveux clairs
    "sarah": portrait("#CFE3EA", "#F6D8C2", "#E5BA9C", "#0F5E6E",
        '<path d="M50 90c0-42 20-62 50-62s50 20 50 62c0 40 8 60 10 84-40 14-80 14-120 0 2-24 10-44 10-84Z" fill="#E3B95B"/>',
        '<path d="M64 90c0-36 14-52 36-52s36 16 36 52c-4-18-18-30-36-34-18 4-32 16-36 34Z" fill="#E3B95B"/>'),
}


# ---- Couvertures -------------------------------------------------------------------------------

def vague(y, ampl, phase, n=1.6, larg=1600, haut=420):
    pts = [f"{x},{y + ampl * math.sin(phase + x / larg * math.tau * n) + ampl * .4 * math.sin(phase * 2.3 + x / larg * math.tau * n * 2.7):.1f}" for x in range(0, larg + 1, 20)]
    return f"0,{haut} " + " ".join(pts) + f" {larg},{haut}"


COUVERTURES = {
    "collines": '<defs><linearGradient id="c" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#C9CCF6"/><stop offset=".7" stop-color="#F1DDE6"/></linearGradient></defs>'
    '<rect width="1600" height="420" fill="url(#c)"/><circle cx="1130" cy="168" r="64" fill="#FFF3E2"/>'
    + "".join(f'<polygon points="{vague(y, a, p, n)}" fill="{c}"/>' for y, a, p, n, c in [
        (212, 34, .4, 1.7, "#B4B5EE"), (252, 32, 2.1, 1.4, "#8F8FE2"), (296, 30, 4.0, 1.9, "#6A66D3"), (340, 26, 5.6, 1.3, "#463FB0"), (384, 20, 1.2, 1.8, "#2B2678")]),
    "mer": '<defs><linearGradient id="c" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#F6D8B6"/><stop offset=".62" stop-color="#F9EBD8"/></linearGradient></defs>'
    '<rect width="1600" height="420" fill="url(#c)"/><circle cx="430" cy="196" r="70" fill="#EE8A4A"/>'
    + "".join(f'<polygon points="{vague(y, a, p, n)}" fill="{c}"/>' for y, a, p, n, c in [
        (236, 5, .4, 3.7, "#8CC3C6"), (268, 8, 2.1, 3.1, "#5BA3AB"), (306, 11, 4.0, 2.6, "#34808C"), (350, 13, 5.6, 2.2, "#1C5C6A"), (394, 12, 1.2, 1.9, "#0F3F4B")]),
}


def main():
    jobs = [(f"produit-{n}", W, H, DEFS + s) for n, s in PRODUITS.items()]
    jobs += [(f"avatar-{n}", 200, 200, s) for n, s in AVATARS.items()]
    jobs += [(f"couverture-{n}", 1600, 420, s) for n, s in COUVERTURES.items()]
    with sync_playwright() as pw:
        nav = pw.chromium.launch(executable_path=__import__("shutil").which("google-chrome") or __import__("shutil").which("chromium"), args=["--no-sandbox"])
        for nom, w, h, corps in jobs:
            echelle = {200: 1.6, 800: 1.0, 1600: 1.2}[w]
            page = nav.new_page(viewport={"width": w, "height": h}, device_scale_factor=echelle)
            page.set_content(f"<style>@font-face{{font-family:Figtree;src:url({POLICE});font-weight:300 900}}body{{margin:0}}svg{{display:block}}</style><svg xmlns='http://www.w3.org/2000/svg' viewBox='{"92 100 624 468" if w == 800 else f"0 0 {w} {h}"}' width='{w}' height='{h}'>{corps}</svg>")
            page.evaluate("document.fonts.load('800 20px Figtree').then(() => document.fonts.ready).then(() => 1)")
            brut = page.screenshot()
            Image.open(io.BytesIO(brut)).convert("RGB").save(SORTIE / f"{nom}.webp", quality=88, method=4)
            page.close()
        nav.close()
    for f in sorted(SORTIE.glob("*.webp")):
        print(f.name, f.stat().st_size // 1024, "Ko")


main()
