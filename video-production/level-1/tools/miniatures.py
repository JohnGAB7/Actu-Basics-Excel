"""Miniatures YouTube 1280 x 720 des vidéos Excel Niveau 1 (FR et EN).

Fond bleu nuit, titre court, extrait d'une prise réelle d'Excel (mise à l'échelle seulement), logo officiel.
Usage : python3 tools/miniatures.py --sortie DOSSIER
"""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ICI = Path(__file__).resolve().parent.parent          # video-production/level-1
RACINE = ICI.parent.parent
NUIT, TURQUOISE, OR, BLANC = "#0B1F33", "#13B8B0", "#D6A94A", "#FFFFFF"
INTER = "/usr/share/fonts/opentype/inter/"

# leçon : (image, zone à extraire dans l'image 1456 x 819 (ou une zone par langue), titre FR, accent FR, titre EN, accent EN)
LECONS = {
    1: ("prises/{L}/f01-01-b3.jpg", (0, 0, 620, 420), "L'écran\nd'Excel", "expliqué", "The Excel\nscreen", "explained"),
    2: ("prises/{L}/f01-02-a1g10.jpg", (0, 250, 520, 580), "Classeur,\nfeuille, cellule,\nplage", "4 mots clés", "Workbook,\nsheet, cell,\nrange", "4 key words"),
    3: ("prises/{L}/f01-03-saisie.jpg", (0, 250, 380, 420), "Saisir,\ncorriger,", "annuler", "Enter,\nedit,", "undo"),
    4: ("prises/{L}/f01-04-500pct.jpg", (0, 250, 400, 470), "5 % ou\n500 % ?", "Les formats", "5% or\n500%?", "Number formats"),
    5: ("prises/{L}/f01-05-h2h6.jpg", {"fr": (740, 300, 1060, 500), "en": (480, 300, 800, 500)}, "Une feuille\nclaire", "en 4 gestes", "A clean\nworksheet", "in 4 moves"),
    6: ("prises/{L}/f01-06-f2.jpg", {"fr": (180, 250, 720, 450), "en": (180, 250, 620, 450)}, "Ta première\nformule", "et le $", "Your first\nformula", "and the $"),
    7: ("ASSET/excel-{L}/07-enregistrer-sous.png", (0, 0, 520, 560), "Enregistrer\net imprimer", "sans erreur", "Save\nand print", "the right way"),
}


def police(nom, taille):
    return ImageFont.truetype(INTER + nom, taille)


def miniature(n, L):
    img_path, zone, tfr, afr, ten, aen = LECONS[n]
    chemin = img_path.replace("{L}", L).replace("ASSET", str(RACINE / "assets/screenshots"))
    chemin = Path(chemin) if chemin.startswith("/") else ICI / chemin
    im = Image.new("RGB", (1280, 720), NUIT)
    d = ImageDraw.Draw(im)
    # extrait de la prise réelle, proportions conservées, dans un cadre turquoise à droite
    ext = Image.open(chemin).convert("RGB").crop(zone[L] if isinstance(zone, dict) else zone)
    bw, bh = 660, 560
    s = min(bw / ext.width, bh / ext.height)
    ext = ext.resize((round(ext.width * s), round(ext.height * s)), Image.LANCZOS)
    x0, y0 = 1280 - 40 - ext.width, (720 - ext.height) // 2
    d.rounded_rectangle([x0 - 8, y0 - 8, x0 + ext.width + 8, y0 + ext.height + 8], 14, fill=TURQUOISE)
    im.paste(ext, (x0, y0))
    # textes
    titre, accent = (tfr, afr) if L == "fr" else (ten, aen)
    tag = f"EXCEL · NIVEAU 1 · {n}/7" if L == "fr" else f"EXCEL · LEVEL 1 · {n}/7"
    d.text((60, 70), tag, font=police("Inter-Bold.otf", 30), fill=TURQUOISE)
    zone_txt = x0 - 60 - 40
    taille = 92
    while True:
        f = police("InterDisplay-Bold.otf", taille)
        larg = max(d.textlength(l, font=f) for l in titre.split("\n") + [accent])
        haut = 130 + int(taille * 1.08) * (titre.count("\n") + 2)
        if (larg <= zone_txt and haut <= 720 - 40 - 150 - 20) or taille <= 44:
            break
        taille -= 4
    y = 130
    for ligne in titre.split("\n"):
        d.text((60, y), ligne, font=f, fill=BLANC)
        y += int(taille * 1.08)
    d.text((60, y + 6), accent, font=f, fill=OR)
    # logo officiel, variante sombre (fond sombre), sans déformation
    logo = Image.open(ICI / f"brand/logo-dark-{L}.png").convert("RGBA")
    logo.thumbnail((150, 150), Image.LANCZOS)
    im.paste(logo, (52, 720 - 40 - logo.height), logo)
    return im


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sortie", type=Path, required=True)
    a = ap.parse_args()
    a.sortie.mkdir(parents=True, exist_ok=True)
    for n in LECONS:
        for L in ("fr", "en"):
            miniature(n, L).save(a.sortie / f"actu-basics-f01-0{n}-{L}-miniature.jpg", quality=90)
            print(a.sortie / f"actu-basics-f01-0{n}-{L}-miniature.jpg")
