#!/usr/bin/env python3
"""Vidéos verticales fusionnées (TikTok, Instagram) : une compétence complète par vidéo, leçon puis exercice.

    python3 fusion.py LANGUE --config NIVEAU/fusions.yaml --cours DOSSIER_VIDEO_LONGUE --sortie DOSSIER [--seulement NOM]

Chaque vidéo de fusions.yaml est une liste de « morceaux » de la vidéo longue (cours-complet.json) : soit le rôle
d'une partie entière (ex. chapitre-1, la carte de chapitre qui sert d'introduction unique), soit l'id d'une séquence.
Les morceaux sont montés dans l'ordre donné (pas forcément celui de la vidéo longue : « À retenir » vient après
l'exercice, comme conclusion). Mise en page et carte de fin identiques aux Shorts (shorts.py du Niveau 1, DEC-071) ;
pas de limite de 3 min (TikTok accepte jusqu'à 10 min). Volume -14 LUFS.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import tempfile
from pathlib import Path

import yaml

ICI = Path(__file__).resolve().parent
N1 = ICI.parent / "N1-cours-complet"
_spec = importlib.util.spec_from_file_location("shorts_n1", N1 / "shorts.py")
s1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(s1)
MAX_S = 600.0


def intervalles(parties: list[dict], morceaux: list[str]) -> list[tuple[float, float]]:
    """(début, fin) de chaque morceau dans la vidéo longue, dans l'ordre donné ; morceaux consécutifs fusionnés."""
    index = {}
    for p in parties:
        index[p["role"]] = (p["debut_s"], p["debut_s"] + p["duree_s"])
        for s in p.get("sequences", []):
            index[s["id"]] = (s["debut_s"], s["fin_s"])
    inconnus = [m for m in morceaux if m not in index]
    if inconnus:
        raise SystemExit(f"Morceaux inconnus : {inconnus}")
    out = []
    for m in morceaux:
        t0, t1 = index[m]
        if out and abs(out[-1][1] - t0) < 0.05:
            out[-1] = (out[-1][0], t1)
        else:
            out.append((t0, t1))
    return out


def ligne_fiche(k: int, v: dict, nom: str, d: float) -> list[str]:
    lg = nom.rsplit("-", 1)[1]
    etiquette = {"fr": ("Fichier", "Légende"), "en": ("File", "Caption")}[lg]
    return [f"## {k}. {v['titre'][lg]}", "",
            f"- {etiquette[0]} : `{nom}.mp4` ({(d + s1.FIN_S) // 60:.0f} min {(d + s1.FIN_S) % 60:02.0f}), `{nom}.srt`",
            f"- {etiquette[1]} : {v['legende'][lg]} {' '.join(v['hashtags'][lg])}", ""]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("langue", choices=["fr", "en"])
    ap.add_argument("--cours", type=Path, required=True, help="dossier de la vidéo longue (mp4, srt, cours-complet.json)")
    ap.add_argument("--sortie", type=Path, required=True)
    ap.add_argument("--config", type=Path, required=True, help="fusions.yaml du niveau")
    ap.add_argument("--seulement", help="nom d'une seule vidéo à produire")
    a = ap.parse_args()
    lg, conf = a.langue, yaml.safe_load(a.config.read_text(encoding="utf-8"))
    a.sortie.mkdir(parents=True, exist_ok=True)
    video = s1.unique(a.cours, "*.mp4")
    cues = s1.lire_srt(s1.unique(a.cours, "*.srt"))
    parties = json.loads((a.cours / "cours-complet.json").read_text(encoding="utf-8"))["parties"]
    marque, fin = conf["marque"][lg], conf["fin"][lg]
    fiche = []
    x264 = ["-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "1"]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        s1.carte_fin(fin["titre"], fin["lien"], marque).save(tmp / "fin.png")
        carte = tmp / "fin.mkv"
        s1.ffmpeg(["-loop", "1", "-framerate", "30", "-i", str(tmp / "fin.png"), "-f", "lavfi", "-i",
                   "anullsrc=r=48000:cl=mono", "-map", "0:v", "-map", "1:a", "-t", f"{s1.FIN_S}", *x264, str(carte)])
        for k, v in enumerate(conf["videos"], 1):
            if a.seulement and v["nom"] != a.seulement:
                continue
            nom = f"video-{k:02}-{v['nom']}-{lg}"
            bouts = intervalles(parties, v["morceaux"])
            d = sum(t1 - t0 for t0, t1 in bouts)
            if d + s1.FIN_S > MAX_S:
                raise SystemExit(f"{nom} : {d + s1.FIN_S:.0f} s, plus de {MAX_S / 60:.0f} min")
            deja = (a.sortie / f"{nom}.mp4").exists() and (a.sortie / f"{nom}.srt").exists()
            mes, decal = [], 0.0
            for t0, t1 in ([] if deja else bouts):
                mes += [(max(x, t0) - t0 + decal, min(y, t1) - t0 + decal, c) for x, y, c in cues if y > t0 and x < t1]
                decal += t1 - t0
            if not deja:
                with (a.sortie / f"{nom}.srt").open("w", encoding="utf-8") as fo:
                    for i, (x, y, c) in enumerate(mes, 1):
                        fo.write(f"{i}\n{s1.ts(x)} --> {s1.ts(y)}\n{c}\n\n")
            if deja:                                     # déjà monté : seulement la ligne de la liste
                fiche += ligne_fiche(k, v, nom, d)
                print(f"{nom} : déjà monté", flush=True)
                continue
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
            s1.fond(marque, v["titre"][lg]).save(tmp / f"fond{k}.png")
            corps, brut = tmp / f"{nom}-corps.mkv", tmp / f"{nom}.mkv"
            s1.ffmpeg(["-i", str(source), "-i", str(tmp / f"fond{k}.png"), "-filter_complex",
                       f"[0:v]crop={s1.CROP_L}:1080:{s1.CROP_X}:0,scale={s1.LARG_VIDEO}:{s1.H_VIDEO}:flags=lanczos,setsar=1,"
                       f"pad={s1.L}:{s1.H}:20:{s1.Y_VIDEO}:color=0x0B1F33,fps=30[v];[v][1:v]overlay=0:0:eof_action=repeat,"
                       f"ass={ass}:fontsdir={s1.DOSSIER_POLICE},format=yuv420p[c];[0:a]apad[a]",
                       "-map", "[c]", "-map", "[a]", "-t", f"{d:.3f}", *x264, str(corps)])
            liste = tmp / f"{nom}.txt"
            liste.write_text(f"file '{corps}'\nfile '{carte}'\n", encoding="utf-8")
            s1.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(liste), "-c", "copy", str(brut)])
            mesure = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(brut), "-af",
                                     "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                                    capture_output=True, text=True, timeout=1800).stderr
            m = json.loads(mesure[mesure.rindex("{"):mesure.rindex("}") + 1])
            ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                  f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
                  "linear=true,aresample=48000")
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "error", "-i", str(brut), "-af", ln,
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                            str(a.sortie / f"{nom}.mp4")], check=True, timeout=1800)
            fiche += ligne_fiche(k, v, nom, d)
            print(f"{nom} : {d + s1.FIN_S:.1f} s", flush=True)
    (a.sortie / f"fusions-{lg}.md").write_text("\n".join(fiche), encoding="utf-8")


if __name__ == "__main__":
    main()
