#!/usr/bin/env python3
"""Shorts verticaux (TikTok, YouTube Shorts) d'« Excel, les fonctions avancées » (Niveau 4).

    python3 shorts.py LANGUE --cours DOSSIER_VIDEO_LONGUE --sortie DOSSIER [--config shorts.yaml]

Même mise en page que les Shorts du Niveau 1 (fonctions reprises de N1-cours-complet/shorts.py : fond bleu nuit,
« Actu-Basics · Excel Niveau 4 » en petit, jamais de logo, sous-titres incrustés, carte de fin « lien dans la bio »,
aucune mention de YouTube, DEC-071 ; -14 LUFS).

Différence : un Short est fait d'une liste de séquences de la vidéo longue (cours-complet.json, rôle et séquences de
chaque partie). Un Short de leçon (« chaque leçon forme un short », JG 15/12/2026) garde les séquences de
shorts.yaml ; s'il dépasse 3 min carte de fin comprise, les séquences de « si_trop_long » sont retirées dans l'ordre.
Les séquences gardées qui se suivent forment un seul morceau ; les autres sont mises bout à bout.
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ICI = Path(__file__).resolve().parent
N1 = ICI.parents[1] / "level-1" / "N1-cours-complet"
_spec = importlib.util.spec_from_file_location("shorts_n1", N1 / "shorts.py")
s1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(s1)
MAX_S = 180.0


def morceaux(seqs: list[dict], garder: list[str]) -> list[tuple[float, float]]:
    """Intervalles (début, fin) dans la vidéo longue des séquences gardées, contiguës fusionnées."""
    par_id = {s["id"]: s for s in seqs}
    manquantes = [g for g in garder if g not in par_id]
    if manquantes:
        raise SystemExit(f"Séquences inconnues : {manquantes}")
    out = []
    for s in seqs:                                   # dans l'ordre de la vidéo
        if s["id"] in garder:
            if out and abs(out[-1][1] - s["debut_s"]) < 0.01:
                out[-1] = (out[-1][0], s["fin_s"])
            else:
                out.append((s["debut_s"], s["fin_s"]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("langue", choices=["fr", "en"])
    ap.add_argument("--cours", type=Path, required=True, help="dossier de la vidéo longue (mp4, srt, cours-complet.json)")
    ap.add_argument("--sortie", type=Path, required=True)
    ap.add_argument("--config", type=Path, default=ICI / "shorts.yaml")
    a = ap.parse_args()
    lg, conf = a.langue, yaml.safe_load(a.config.read_text(encoding="utf-8"))
    a.sortie.mkdir(parents=True, exist_ok=True)
    video = s1.unique(a.cours, "*.mp4")
    cues = s1.lire_srt(s1.unique(a.cours, "*.srt"))
    parties = {p["role"]: p for p in json.loads((a.cours / "cours-complet.json").read_text(encoding="utf-8"))["parties"]}
    marque, fin = conf["marque"][lg], conf["fin"][lg]
    pub = conf["publication"]
    jour0 = dt.date.fromisoformat(str(pub["premier_jour"]))
    heure = pub["heure"][lg]
    mois = {"fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
            "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]}[lg]
    fiche = [{"fr": f"# Shorts — Excel Niveau 4, les fonctions avancées (FR)",
              "en": f"# Shorts — Excel Level 4, advanced functions (EN)"}[lg], "",
             {"fr": f"Deux Shorts par jour (DEC-111), à partir du {jour0:%d/%m/%Y}, le lendemain de la vidéo longue du"
                    " Niveau 4 (calendrier global, section 3 bis). TikTok et YouTube Shorts : mêmes fichiers.",
              "en": f"Two Shorts a day (DEC-111), from {jour0:%d/%m/%Y}, the day after the Level 4 long video"
                    " (global calendar, section 3 bis). TikTok and YouTube Shorts: same files."}[lg], ""]
    echecs = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        s1.carte_fin(fin["titre"], fin["lien"], marque).save(tmp / "fin.png")
        for k, s in enumerate(conf["shorts"], 1):
            partie = parties[s["partie"]]
            garder = list(s["sequences"])
            retirees = []
            for retirer in [None] + list(s.get("si_trop_long", [])):
                if retirer:
                    garder.remove(retirer)
                    retirees.append(retirer)
                bouts = morceaux(partie["sequences"], garder)
                d = sum(t1 - t0 for t0, t1 in bouts)
                if d + s1.FIN_S <= MAX_S:
                    break
            nom = f"short-{k:02}-{s['nom']}-{lg}"
            if d + s1.FIN_S > MAX_S:
                print(f"{nom} : {d + s1.FIN_S:.0f} s, plus de 3 min : NON PRODUIT", flush=True)
                echecs.append(nom)
                continue
            # sous-titres : chaque morceau mis bout à bout
            mes, decal = [], 0.0
            for t0, t1 in bouts:
                mes += [(max(x, t0) - t0 + decal, min(y, t1) - t0 + decal, c) for x, y, c in cues if y > t0 and x < t1]
                decal += t1 - t0
            with (a.sortie / f"{nom}.srt").open("w", encoding="utf-8") as fo:
                for i, (x, y, c) in enumerate(mes, 1):
                    fo.write(f"{i}\n{s1.ts(x)} --> {s1.ts(y)}\n{c}\n\n")
            ass = tmp / f"st{k}.ass"
            ass.write_text(
                "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n"
                "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour,"
                " Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow,"
                " Alignment, MarginL, MarginR, MarginV, Encoding\n"
                f"Style: ST,Inter,48,&H00FFFFFF,&H00FFFFFF,&H00331F0B,&H00331F0B,-1,0,0,0,100,100,0,0,1,4,0,8,"
                f"{s1.X0},{s1.DROITE},{s1.Y_ST},1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR,"
                " MarginV, Effect, Text\n"
                + "".join(f"Dialogue: 0,{s1.ts(x, True)},{s1.ts(y, True)},ST,,0,0,0,,{c}\n" for x, y, c in mes),
                encoding="utf-8")
            x264 = ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "1"]
            # 1) morceaux 16:9 bout à bout ; 2) mise en page verticale et sous-titres ; 3) carte de fin ; 4) concaténation
            pieces = []
            for j, (t0, t1) in enumerate(bouts):
                p = tmp / f"{nom}-m{j}.mkv"
                s1.ffmpeg(["-ss", f"{t0:.3f}", "-i", str(video), "-t", f"{t1 - t0:.3f}", "-map", "0:v", "-map", "0:a",
                           *x264, str(p)])
                pieces.append(p)
            liste_m = tmp / f"{nom}-m.txt"
            liste_m.write_text("".join(f"file '{p}'\n" for p in pieces), encoding="utf-8")
            source = tmp / f"{nom}-source.mkv"
            s1.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(liste_m), "-c", "copy", str(source)])
            s1.fond(marque, s["titre"][lg]).save(tmp / f"fond{k}.png")
            corps, carte, brut = tmp / f"{nom}-corps.mkv", tmp / f"{nom}-fin.mkv", tmp / f"{nom}.mkv"
            s1.ffmpeg(["-i", str(source), "-i", str(tmp / f"fond{k}.png"), "-filter_complex",
                       f"[0:v]crop={s1.CROP_L}:1080:{s1.CROP_X}:0,scale={s1.LARG_VIDEO}:{s1.H_VIDEO}:flags=lanczos,setsar=1,"
                       f"pad={s1.L}:{s1.H}:20:{s1.Y_VIDEO}:color=0x0B1F33,fps=30[v];[v][1:v]overlay=0:0:eof_action=repeat,"
                       f"ass={ass}:fontsdir={s1.DOSSIER_POLICE},format=yuv420p[c];[0:a]apad[a]",
                       "-map", "[c]", "-map", "[a]", "-t", f"{d:.3f}", *x264, str(corps)])
            s1.ffmpeg(["-loop", "1", "-framerate", "30", "-i", str(tmp / "fin.png"), "-f", "lavfi", "-i",
                       "anullsrc=r=48000:cl=mono", "-map", "0:v", "-map", "1:a", "-t", f"{s1.FIN_S}", *x264, str(carte)])
            liste = tmp / f"{nom}.txt"
            liste.write_text(f"file '{corps}'\nfile '{carte}'\n", encoding="utf-8")
            s1.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(liste), "-c", "copy", str(brut)])
            mesure = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(brut), "-af",
                                     "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                                    capture_output=True, text=True, timeout=900).stderr
            m = json.loads(mesure[mesure.rindex("{"):mesure.rindex("}") + 1])
            ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                  f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
                  "linear=true,aresample=48000")
            if m["input_i"] in ("-inf", "inf"):      # essai sans voix
                ln = "aresample=48000"
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "error", "-i", str(brut), "-af", ln,
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                            str(a.sortie / f"{nom}.mp4")], check=True, timeout=900)
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-ss", f"{d * 0.7:.2f}", "-i",
                            str(a.sortie / f"{nom}.mp4"), "-frames:v", "1", str(a.sortie / f"{nom}-controle.jpg")],
                           check=True, timeout=900)
            # deux Shorts par jour (DEC-111) : le premier à la première heure, le second à la seconde
            jour = jour0 + dt.timedelta(days=(k - 1) // 2)
            h = heure[(k - 1) % 2] if isinstance(heure, list) else heure
            date = f"{jour.day} {mois[jour.month - 1]} {jour.year}, {h}"
            if lg == "fr":
                fiche += [f"## Short {k} ({date}) — {s['titre'][lg]}", "",
                          f"- Fichier : `{nom}.mp4` ({d + s1.FIN_S:.0f} s), sous-titres `{nom}.srt`",
                          f"- Légende : {s['legende'][lg]} {' '.join(s['hashtags'][lg])}"]
            else:
                fiche += [f"## Short {k} ({date}) — {s['titre'][lg]}", "",
                          f"- File: `{nom}.mp4` ({d + s1.FIN_S:.0f} s), subtitles `{nom}.srt`",
                          f"- Caption: {s['legende'][lg]} {' '.join(s['hashtags'][lg])}"]
            if retirees:     # note interne, en français
                fiche.append(f"- Séquences retirées pour tenir en 3 min : {', '.join(retirees)}")
            fiche.append("")
            print(f"{nom} : {d + s1.FIN_S:.1f} s", flush=True)
    (a.sortie / f"shorts-{lg}.md").write_text("\n".join(fiche), encoding="utf-8")
    if echecs:
        raise SystemExit(f"Shorts non produits : {echecs}")


if __name__ == "__main__":
    main()
