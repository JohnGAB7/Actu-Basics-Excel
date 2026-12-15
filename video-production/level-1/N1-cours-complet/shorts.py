#!/usr/bin/env python3
"""Shorts verticaux (TikTok, YouTube Shorts) du cours complet Niveau 1 : un par leçon, puis les exercices résolus.

    python3 shorts.py LANGUE --cours DOSSIER_VIDEO_LONGUE --exercices DOSSIER_RENDU --sortie DOSSIER [--config shorts.yaml]

Short de leçon (JG, 15/12/2026 : « chaque leçon forme un short ») : la leçon telle qu'elle est dans la vidéo longue
sans son carton titre (le titre du Short est en haut), bornée par ses chapitres ; moins de 3 min, carte de fin comprise.

Image 1080 × 1920 : fond bleu nuit de la charte ; en haut « Actu-Basics · Excel Niveau 1 » en petit et effacé
(jamais de logo, DEC-071), puis le titre du Short ; au centre l'image 16:9 de l'exercice, entière (aucun recadrage) ;
dessous les sous-titres incrustés ; carte de fin « lien dans la bio » de 3 s (aucune mention de YouTube).
Marges : zone_ui TikTok du projet ACTU-BASICS (haut 160, bas 480, gauche 60, droite 170).
Short d'exercice = séquences ex-0N-enonce + ex-0N-correction du script minuté. Volume -14 LUFS.
Sorties : short-N-<langue>.mp4, .srt (sous-titres seuls), et shorts-<langue>.md (titres, légendes, hashtags).
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import tempfile
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

ICI = Path(__file__).resolve().parent
L, H = 1080, 1920
HAUT, BAS, GAUCHE, DROITE = 160, 480, 60, 170
X0, X1 = GAUCHE, L - DROITE                         # 60 → 910 : texte hors des boutons de droite
Y_MARQUE, Y_TITRE = HAUT + 40, HAUT + 100
Y_VIDEO, LARG_VIDEO = 640, 1040
CROP_X, CROP_L = 60, 1800                          # marges de la source retirées : texte plus grand
H_VIDEO = LARG_VIDEO * 1080 // CROP_L               # 624
Y_ST = Y_VIDEO + H_VIDEO + 40                       # 1304 → 1440 au plus
NAVY, TURQ, GOLD, BLANC = (11, 31, 51), (19, 184, 176), (214, 169, 74), (255, 255, 255)
FIN_S = 3.0


def dossier_police() -> str:
    """Dossier d'Inter seulement : libass charge chaque fichier du dossier donné à chaque Short."""
    r = subprocess.run(["fc-match", "-f", "%{file}", "Inter"], capture_output=True, text=True)
    return str(Path(r.stdout.strip()).parent) if r.stdout.strip() else "/usr/share/fonts"


DOSSIER_POLICE = dossier_police()


def police(gras: bool, taille: int) -> ImageFont.FreeTypeFont:
    for nom in (["Inter-Bold.otf", "Inter-Bold.ttf", "Inter Bold"] if gras else ["Inter-Regular.otf", "Inter-Regular.ttf"]):
        try:
            return ImageFont.truetype(nom, taille)
        except OSError:
            pass
    r = subprocess.run(["fc-match", "-f", "%{file}", "Inter:bold" if gras else "Inter"], capture_output=True, text=True)
    return ImageFont.truetype(r.stdout.strip(), taille)


def couper(texte: str, f, largeur: int) -> list[str]:
    texte = re.sub(r"\s+([?!:;»%])", " \\1", texte).replace("« ", "« ")
    lignes, cour = [], ""
    for m in texte.split(" "):
        essai = (cour + " " + m).strip()
        if f.getlength(essai) <= largeur or not cour:
            cour = essai
        else:
            lignes.append(cour)
            cour = m
    return lignes + ([cour] if cour else [])


def fond(marque: str, titre: str) -> Image.Image:
    im = Image.new("RGB", (L, H), NAVY)
    d = ImageDraw.Draw(im, "RGBA")
    for x in range(0, L, 64):                           # quadrillage discret de la charte
        d.line([(x, 0), (x, H)], fill=TURQ + (14,))
    for y in range(0, H, 64):
        d.line([(0, y), (L, y)], fill=TURQ + (14,))
    fm = police(False, 26)
    d.text(((X0 + X1 - fm.getlength(marque)) / 2, Y_MARQUE), marque, font=fm, fill=(255, 255, 255, 105))
    taille = 70
    while True:
        ft = police(True, taille)
        lignes = couper(titre, ft, X1 - X0)
        if len(lignes) <= 3 or taille <= 48:
            break
        taille -= 4
    y = Y_TITRE
    for li in lignes:
        d.text(((X0 + X1 - ft.getlength(li)) / 2, y), li, font=ft, fill=BLANC)
        y += int(taille * 1.18)
    d.rectangle([(X0 + X1) / 2 - 80, y + 8, (X0 + X1) / 2 + 80, y + 14], fill=GOLD)
    if y + 14 > Y_VIDEO - 20:
        raise SystemExit(f"Titre trop long : {titre!r}")
    d.rectangle([20 - 3, Y_VIDEO - 3, 20 + LARG_VIDEO + 2, Y_VIDEO + H_VIDEO + 2], outline=TURQ + (255,), width=3)
    im = im.convert("RGBA")                             # fenêtre transparente : la vidéo passe dessous
    ImageDraw.Draw(im).rectangle([20, Y_VIDEO, 20 + LARG_VIDEO - 1, Y_VIDEO + H_VIDEO - 1], fill=(0, 0, 0, 0))
    return im


def carte_fin(titre: str, lien: str, marque: str) -> Image.Image:
    im = Image.new("RGB", (L, H), NAVY)
    d = ImageDraw.Draw(im)
    f1, f2, f3 = police(True, 64), police(True, 54), police(False, 30)
    y = 760
    for li in couper(titre, f1, X1 - X0):
        d.text(((X0 + X1 - f1.getlength(li)) / 2, y), li, font=f1, fill=BLANC)
        y += 78
    y += 30
    d.text(((X0 + X1 - f2.getlength(lien)) / 2, y), lien, font=f2, fill=TURQ)
    d.text(((X0 + X1 - f3.getlength(marque)) / 2, y + 120), marque, font=f3, fill=(170, 185, 200))
    return im


def lire_srt(f: Path):
    def sec(t):
        h, m, s = t.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    out = []
    for b in re.split(r"\n\s*\n", f.read_text(encoding="utf-8-sig").strip()):
        l = b.strip().splitlines()
        if len(l) >= 3 and "-->" in l[1]:
            a, z = (x.strip() for x in l[1].split("-->"))
            out.append((sec(a), sec(z), " ".join(l[2:])))
    return out


def ts(x: float, ass=False) -> str:
    cs = int(round(x * 100))
    if ass:
        return f"{cs // 360000}:{cs // 6000 % 60:02}:{cs // 100 % 60:02}.{cs % 100:02}"
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def ffmpeg(args: list[str]) -> None:
    """ffmpeg sans clavier, avec un délai : une commande bloquée échoue au lieu de retenir tout le rendu."""
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "error", *args], check=True, timeout=900)


def unique(dossier: Path, motif: str) -> Path:
    r = sorted(p for p in dossier.glob(motif) if "voix" not in p.name)
    if len(r) != 1:
        raise SystemExit(f"{dossier}/{motif} : {len(r)} fichiers")
    return r[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("langue", choices=["fr", "en"])
    ap.add_argument("--exercices", type=Path)
    ap.add_argument("--cours", type=Path, help="dossier de la vidéo longue (mp4, srt, cours-complet.json)")
    ap.add_argument("--sortie", type=Path, required=True)
    ap.add_argument("--config", type=Path, default=ICI / "shorts.yaml")
    a = ap.parse_args()
    lg, conf = a.langue, yaml.safe_load(a.config.read_text(encoding="utf-8"))
    a.sortie.mkdir(parents=True, exist_ok=True)
    if any("exercice" in s for s in conf["shorts"]):
        video_ex = unique(a.exercices, "*.mp4")
        cues_ex = lire_srt(unique(a.exercices, "*.srt"))
        seqs = {r["sequence"]: r for r in csv.DictReader(unique(a.exercices, "*-script-minute.csv").open(encoding="utf-8"))}
    if a.cours:
        video_cours = unique(a.cours, "*.mp4")
        cues_cours = lire_srt(unique(a.cours, "*.srt"))
        chap = json.loads((a.cours / "cours-complet.json").read_text(encoding="utf-8"))["chapitres"]
    marque, fin = conf["marque"][lg], conf["fin"][lg]
    fiche = [f"# Shorts — Excel Niveau 1 ({lg.upper()})", "",
             "Publication manuelle par JG (DEC-072) : mardi → vendredi, FR 18 h, EN minuit (heure de Bruxelles),"
             " dans l'ordre ci-dessous, semaine après semaine.", ""]
    jours = {"fr": ["mardi", "mercredi", "jeudi", "vendredi"], "en": ["Tuesday", "Wednesday", "Thursday", "Friday"]}[lg]
    semaine = {"fr": "semaine", "en": "week"}[lg]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        carte_fin(fin["titre"], fin["lien"], marque).save(tmp / "fin.png")
        shorts = [s for s in conf["shorts"] if "exercice" in s or a.cours]
        for k, s in enumerate(shorts, 1):
            if "lecon" in s:
                n = s["lecon"]
                i = next(j for j, c in enumerate(chap) if c["titre"].startswith(f"{n}. "))
                t0, t1 = chap[i]["t"] + 5.4, chap[i + 1]["t"]   # sans le carton titre de 5 s : le titre est en haut
                video, cues, nom = video_cours, cues_cours, f"short-{k:02}-lecon-{n}-{lg}"
                if t1 - t0 + FIN_S > 180:
                    raise SystemExit(f"Leçon {n} : {t1 - t0 + FIN_S:.0f} s, plus de 3 min")
            else:
                n = s["exercice"]
                t0 = float(seqs[f"ex-0{n}-enonce"]["debut_s"])
                t1 = float(seqs[f"ex-0{n}-correction"]["fin_s"])
                video, cues, nom = video_ex, cues_ex, f"short-{k:02}-exercice-{n}-{lg}"
            d = t1 - t0
            fond(marque, s["titre"][lg]).save(tmp / f"fond{k}.png")
            mes = [(max(x, t0) - t0, min(y, t1) - t0, c) for x, y, c in cues if y > t0 and x < t1]
            with (a.sortie / f"{nom}.srt").open("w", encoding="utf-8") as fo:
                for i, (x, y, c) in enumerate(mes, 1):
                    fo.write(f"{i}\n{ts(x)} --> {ts(y)}\n{c}\n\n")
            ass = tmp / f"st{k}.ass"
            ass.write_text(
                "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n"
                "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour,"
                " Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow,"
                " Alignment, MarginL, MarginR, MarginV, Encoding\n"
                f"Style: ST,Inter,48,&H00FFFFFF,&H00FFFFFF,&H00331F0B,&H00331F0B,-1,0,0,0,100,100,0,0,1,4,0,8,"
                f"{X0},{DROITE},{Y_ST},1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV,"
                " Effect, Text\n"
                + "".join(f"Dialogue: 0,{ts(x, True)},{ts(y, True)},ST,,0,0,0,,{c}\n" for x, y, c in mes),
                encoding="utf-8")
            brut = tmp / f"{nom}.mkv"
            # Trois commandes simples, chacune bornée par -t en sortie (ffmpeg 8 de GitHub bloquait sur l'ancienne
            # commande unique : images en boucle, superposition et concaténation dans le même graphe).
            x264 = ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "1"]
            corps, carte = tmp / f"{nom}-corps.mkv", tmp / f"{nom}-fin.mkv"
            ffmpeg(["-ss", f"{t0:.3f}", "-i", str(video), "-i", str(tmp / f"fond{k}.png"), "-filter_complex",
                    f"[0:v]crop={CROP_L}:1080:{CROP_X}:0,scale={LARG_VIDEO}:{H_VIDEO}:flags=lanczos,setsar=1,"
                    f"pad={L}:{H}:20:{Y_VIDEO}:color=0x0B1F33,fps=30[v];[v][1:v]overlay=0:0:eof_action=repeat,"
                    f"ass={ass}:fontsdir={DOSSIER_POLICE},format=yuv420p[c];[0:a]apad[a]",
                    "-map", "[c]", "-map", "[a]", "-t", f"{d:.3f}", *x264, str(corps)])
            ffmpeg(["-loop", "1", "-framerate", "30", "-i", str(tmp / "fin.png"), "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=mono", "-map", "0:v", "-map", "1:a", "-t", f"{FIN_S}", *x264, str(carte)])
            liste = tmp / f"{nom}.txt"
            liste.write_text(f"file '{corps}'\nfile '{carte}'\n", encoding="utf-8")
            ffmpeg(["-f", "concat", "-safe", "0", "-i", str(liste), "-c", "copy", str(brut)])
            mesure = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(brut), "-af",
                                     "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                                    capture_output=True, text=True, timeout=900).stderr
            m = json.loads(mesure[mesure.rindex("{"):mesure.rindex("}") + 1])
            ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                  f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
                  "linear=true,aresample=48000")
            if m["input_i"] in ("-inf", "inf"):      # aperçu sans voix : rien à normaliser
                ln = "aresample=48000"
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "error", "-i", str(brut), "-af", ln,
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                            str(a.sortie / f"{nom}.mp4")], check=True, timeout=900)
            # image de contrôle (milieu de la correction)
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-ss", f"{d * 0.7:.2f}", "-i",
                            str(a.sortie / f"{nom}.mp4"), "-frames:v", "1", str(a.sortie / f"{nom}-controle.jpg")],
                           check=True, timeout=900)
            fiche += [f"## Short {k} ({semaine} {(k - 1) // 4 + 1}, {jours[(k - 1) % 4]}) — {s['titre'][lg]}", "",
                      f"- Fichier : `{nom}.mp4` ({d + FIN_S:.0f} s), sous-titres `{nom}.srt`",
                      f"- Légende : {s['legende'][lg]} {' '.join(s['hashtags'][lg])}", ""]
            print(f"{nom} : {d + FIN_S:.1f} s")
    (a.sortie / f"shorts-{lg}.md").write_text("\n".join(fiche), encoding="utf-8")


if __name__ == "__main__":
    main()
