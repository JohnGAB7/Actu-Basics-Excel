"""Miniature YouTube 1280 x 720 de la vidéo longue « Excel, simulation et calculs financiers » (Niveau 9), FR et EN.

Miniature-type de la chaîne (DEC-067) : un personnage, trois mots, un gros chiffre.
L histogramme des mille années vient d une image de la vidéo elle-même (leçon 6) (tracé par le moteur, jamais dessiné à la main) ;
logo officiel, variante sombre sur fond sombre, sans déformation.
Usage : python3 miniature.py LANGUE --image IMAGE_DE_LA_LECON_6_EXEMPLE_3.png --sortie FICHIER.jpg
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ICI = Path(__file__).resolve().parent
N1 = ICI.parent.parent / "level-1"
NUIT, TURQUOISE, OR, BLANC = "#0B1F33", "#13B8B0", "#D6A94A", "#FFFFFF"
INTER = "/usr/share/fonts/opentype/inter/"
TEXTES = {
    "fr": {"tag": "EXCEL · NIVEAU 9", "mots": ["Emprunter.", "Simuler.", "Optimiser."], "chiffre": "9"},
    "en": {"tag": "EXCEL · LEVEL 9", "mots": ["Borrow.", "Simulate.", "Optimize."], "chiffre": "9"},
}
ZONE_GRAPHIQUE = (736, 163, 1754, 814)   # histogramme (cadre blanc) dans l'image 1920 x 1080 de la leçon 6, exemple 3


def police(nom, taille):
    return ImageFont.truetype(INTER + nom, taille)


def miniature(langue, image):
    t = TEXTES[langue]
    im = Image.new("RGB", (1280, 720), NUIT)
    d = ImageDraw.Draw(im)
    # graphique de la vidéo, proportions conservées, dans un cadre turquoise à droite
    g = Image.open(image).convert("RGB").crop(ZONE_GRAPHIQUE)
    s = 600 / g.width
    g = g.resize((600, round(g.height * s)), Image.LANCZOS)
    x0, y0 = 1280 - 40 - g.width, 120
    d.rounded_rectangle([x0 - 8, y0 - 8, x0 + g.width + 8, y0 + g.height + 8], 14, fill=TURQUOISE)
    im.paste(g, (x0, y0))
    # gros chiffre derrière les mots
    d.text((40, 40), t["chiffre"], font=police("Inter-Black.otf", 560), fill="#1A4168")
    d.text((60, 60), t["tag"], font=police("Inter-Bold.otf", 34), fill=TURQUOISE)
    taille = 96            # réduite si le mot le plus long toucherait la tête du personnage
    while max(d.textlength(m, font=police("Inter-ExtraBold.otf", taille)) for m in t["mots"]) > 430:
        taille -= 2
    f = police("Inter-ExtraBold.otf", taille)
    y = 130
    for i, mot in enumerate(t["mots"]):
        d.text((60, y), mot, font=f, fill=OR if i == len(t["mots"]) - 1 else BLANC)
        y += 108
    # personnage (John en enseignant), sans miroir
    perso = Image.open(N1 / "personnages/john-prof-montre.png").convert("RGBA")
    perso.thumbnail((330, 330), Image.LANCZOS)
    im.paste(perso, (x0 - perso.width + 70, 720 - perso.height), perso)
    # logo officiel
    logo = Image.open(N1 / f"brand/logo-dark-{langue}.png").convert("RGBA")
    logo.thumbnail((140, 140), Image.LANCZOS)
    im.paste(logo, (52, 720 - 36 - logo.height), logo)
    return im


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("langue", choices=["fr", "en"])
    ap.add_argument("--image", type=Path, required=True)
    ap.add_argument("--sortie", type=Path, required=True)
    a = ap.parse_args()
    miniature(a.langue, a.image).save(a.sortie, quality=92)
    print(a.sortie)
