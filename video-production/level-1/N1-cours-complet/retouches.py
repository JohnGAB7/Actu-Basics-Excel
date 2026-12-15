#!/usr/bin/env python3
"""Retouches des leçons dans la vidéo longue du Niveau 1 (retours de JG du 15/12/2026).

    python3 retouches.py VIDEO_LECON TIMELINE SORTIE [--pastille]

1. « Il faut enlever les gros logos qui apparaissent chaque fois : une fois au début ça suffit » : les 5,35 premières
   secondes de chaque leçon (carton titre de 5 s, puis fondu de 0,35 s vers l'accueil) sont redessinées par
   montage.py, à l'identique mais sans le logo. Le reste de la leçon, voix comprise, n'est pas touché.
2. « Le numéro 7 pour préciser la barre d'état est allé un peu trop en bas » (leçon 1, récapitulatif) : dans les
   vidéos validées, la pastille 7 est sous la capture. --pastille l'efface (fond bleu nuit) et la redessine au milieu
   de la barre d'état, avec la même transparence image par image. Les timelines sont corrigées pour les rendus à
   venir ; cette retouche ne sert qu'aux vidéos déjà rendues (leçons anglaises validées).
Aucune capture d'Excel n'est modifiée : la pastille d'origine était entièrement hors de la capture.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "tools"))
import montage  # noqa: E402

W, H, FPS = montage.W, montage.H, montage.FPS
NAVY = (11, 31, 51)
GOLD = (214, 169, 74)
ANCIEN_Y, NOUVEAU_Y = 1162, 1122      # pastille 7, coordonnées de la capture (barre d'état : y 1110 → 1135)


def image_rgb(surf) -> np.ndarray:
    a = np.ndarray((H, surf.get_stride() // 4, 4), dtype=np.uint8, buffer=surf.get_data())[:, :W]
    return a[:, :, [2, 1, 0]].copy()         # cairo ARGB32 (petit-boutiste : B, G, R, A) → RGB


def police(taille: float):
    r = subprocess.run(["fc-match", "-f", "%{file}", "Inter:bold"], capture_output=True, text=True)
    return ImageFont.truetype(r.stdout.strip(), max(8, int(round(taille))))


class Pastille:
    """Pastille 7 du récapitulatif de la leçon 1 : position écran ancienne et nouvelle."""

    def __init__(self, m: montage.Montage):
        s = next(x for x in m.segs if x.data["id"] == "f01-01-15-recap")
        an = next(a for a in s.data["annotations"] if a.get("type") == "pastille" and str(a.get("texte")) == "7")
        img = m.sources[s.data["source"]]
        cam = m.camera_at(s, s.dur, img.get_width(), img.get_height())
        cw, ch = cam[2] - cam[0], cam[3] - cam[1]
        sc = min(W / cw, H / ch)
        ox, oy = W / 2 - (cam[0] + cw / 2) * sc, H / 2 - (cam[1] + ch / 2) * sc
        x = an["point"][0]
        self.r = float(an.get("rayon", 30)) * sc
        self.ancien = (ox + x * sc, oy + ANCIEN_Y * sc)
        self.nouveau = (ox + x * sc, oy + NOUVEAU_Y * sc)
        self.texte = str(an["texte"])

    def alpha(self, fr: np.ndarray) -> float:
        """Opacité de l'ancienne pastille, lue à gauche de son chiffre (0 si absente)."""
        x, y = int(self.ancien[0] - 0.6 * self.r), int(self.ancien[1])
        if y + self.r + 4 >= H:
            return 0.0
        px = fr[y - 2:y + 3, x - 2:x + 3].reshape(-1, 3).mean(0)
        fond = fr[y, int(self.ancien[0] - self.r - 8)].astype(float)
        if np.abs(fond - NAVY).max() > 14:
            return 0.0
        a = float((px[0] - NAVY[0]) / (GOLD[0] - NAVY[0]))
        attendu = np.array(NAVY) + a * (np.array(GOLD) - np.array(NAVY))
        if a < 0.04 or np.abs(px - attendu).max() > 20:
            return 0.0
        return min(1.0, a)

    def corriger(self, fr: np.ndarray, a: float) -> np.ndarray:
        im = Image.fromarray(fr)
        d = ImageDraw.Draw(im)
        x, y = self.ancien
        R = self.r + 3
        d.ellipse([x - R, y - R, x + R, y + R], fill=NAVY)           # efface l'ancienne (hors capture)
        calque = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(calque)
        x, y = self.nouveau
        r = self.r * (0.6 + 0.4 * a)
        al = int(round(255 * a))
        dc.ellipse([x - r, y - r, x + r, y + r], fill=GOLD + (al,))
        f = police(r * 1.05)
        dc.text((x, y), self.texte, font=f, fill=NAVY + (al,), anchor="mm")
        im = Image.alpha_composite(im.convert("RGBA"), calque).convert("RGB")
        return np.asarray(im)


def retoucher(video: Path, timeline: Path, sortie: Path, pastille: bool = False) -> dict:
    m = montage.Montage(timeline, None)
    m.titre_sans_logo = True
    s0, s1 = m.segs[0], m.segs[1]
    assert s0.data["type"] == "titre" and abs(s1.start - 5.0) < 1e-6, "la leçon doit commencer par un titre de 5 s"
    n_titre = int(np.floor((s1.start + float(s1.data.get("fondu", 0.35))) * FPS)) + 1    # 161 images : 0 → 5,333 s
    p = Pastille(m) if pastille else None
    fin_s = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                           "-of", "csv=p=0", str(video)]))
    lire = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(video), "-f", "rawvideo",
                             "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    ecrire = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                               "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(video), "-map", "0:v",
                               "-map", "1:a", "-c:a", "copy", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
                               "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                               "-colorspace", "bt709", str(sortie)], stdin=subprocess.PIPE)
    taille = W * H * 3
    i, ecart_max, corrigees = 0, 0.0, 0
    while True:
        b = lire.stdout.read(taille)
        if len(b) < taille:
            break
        fr = np.frombuffer(b, dtype=np.uint8).reshape(H, W, 3)
        if i < n_titre:
            fr = image_rgb(m.frame(i))
        elif i < n_titre + 6:            # contrôle de calage : juste après, l'image redessinée doit être identique
            neuf = image_rgb(m.frame(i))
            ecart_max = max(ecart_max, float(np.abs(neuf.astype(int) - fr.astype(int)).mean()))
        elif p and i / FPS >= fin_s - 40:      # récapitulatif : fin de la leçon (minutage réel inconnu ici)
            a = p.alpha(fr)
            if a > 0:
                fr = p.corriger(fr.copy(), a)
                corrigees += 1
        ecrire.stdin.write(np.ascontiguousarray(fr).tobytes())
        i += 1
    ecrire.stdin.close()
    if ecrire.wait() or lire.wait():
        raise SystemExit(f"ffmpeg a échoué pour {video}")
    if ecart_max > 6:
        raise SystemExit(f"{video.name} : titre redessiné mal calé (écart moyen {ecart_max:.1f})")
    if pastille and corrigees < FPS:
        raise SystemExit(f"{video.name} : pastille 7 introuvable ({corrigees} images)")
    return {"images": i, "titre": n_titre, "ecart_titre": round(ecart_max, 2), "pastille": corrigees}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", type=Path)
    ap.add_argument("timeline", type=Path)
    ap.add_argument("sortie", type=Path)
    ap.add_argument("--pastille", action="store_true")
    a = ap.parse_args()
    print(retoucher(a.video, a.timeline.resolve(), a.sortie, a.pastille))


if __name__ == "__main__":
    main()
