#!/usr/bin/env python3
"""Assemble la vidéo longue « Excel, les tableaux croisés dynamiques » (Niveau 5) d'une langue.

    python3 assembler.py LANGUE --rendu DOSSIER --sortie DOSSIER

DOSSIER de rendu : un sous-dossier par timeline rendue par montage.py (ouverture, chapitres, lecon-1 … lecon-6,
exercices), chacun avec son MP4, son SRT et son script minuté.

Même format que la vidéo longue du Niveau 1 (DEC-078, DEC-080) : clip du bureau → ouverture (seule salutation) →
pour chaque leçon, sa carte de chapitre animée puis la leçon entière (les leçons du Niveau 5 sont écrites sans titre,
sans accueil et sans carte de fin) → exercices, projet, résumé, appel à l'action, suite et fin. Fondus brefs par le bleu
nuit entre les parties. Volume final à -14 LUFS (DEC-067), mesuré en deux passes.

Sorties : MP4 1920×1080, SRT complet, chapitres prêts à coller dans la description, et cours-complet.json (durées,
parties avec leur rôle et, pour chaque leçon, ses séquences : les Shorts de leçon s'en servent).
Fonctions de lecture reprises de l'assembleur du Niveau 1 (copiées : il importe le moteur de retouche, inutile ici).
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent


def duree(f: Path) -> float:
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(f)]))


def lire_sous_titres(f: Path) -> list[tuple[float, float, str]]:
    def sec(t):
        t = t.replace(",", ".")
        p = t.split(":")
        p = [0] * (3 - len(p)) + p
        return int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2])
    out = []
    for bloc in re.split(r"\n\s*\n", f.read_text(encoding="utf-8-sig").strip()):
        lignes = [l for l in bloc.strip().splitlines() if l.strip()]
        for i, l in enumerate(lignes):
            if "-->" in l:
                a, b = (x.strip().split(" ")[0] for x in l.split("-->"))
                out.append((sec(a), sec(b), "\n".join(lignes[i + 1:])))
                break
    return out


def ts(x: float) -> str:
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def hms(x: float) -> str:
    s = int(x)
    return f"{s // 3600}:{s // 60 % 60:02}:{s % 60:02}" if s >= 3600 else f"{s // 60}:{s % 60:02}"


def unique(dossier: Path, motif: str) -> Path:
    r = sorted(p for p in dossier.glob(motif) if "voix" not in p.name)
    if len(r) != 1:
        raise SystemExit(f"{dossier}/{motif} : {len(r)} fichiers")
    return r[0]


CLIP_OUVERTURE = ICI.parents[1] / "level-1" / "clips" / "ouverture-bureau.mp4"

TITRES = {
    "fr": ["Créer un tableau croisé dynamique", "Regrouper et afficher autrement", "Les champs calculés",
           "Segments et chronologies", "Le graphique croisé dynamique", "Actualiser et lire le tableau"],
    "en": ["Create a PivotTable", "Group and show values differently", "Calculated fields",
           "Slicers and timelines", "The PivotChart", "Refresh and read the table"],
}
NOMS = {
    "fr": {"intro": "Introduction et question d'examen", "exos": "Exercices résolus", "exo": "Exercice",
           "projet": "Projet du Niveau 5", "fin": "Résumé, défi et suite",
           "fichier": "actu-basics-excel-niveau-5-tableaux-croises-fr"},
    "en": {"intro": "Introduction and exam question", "exos": "Worked exercises", "exo": "Exercise",
           "projet": "Level 5 project", "fin": "Summary, challenge and what's next",
           "fichier": "actu-basics-excel-level-5-pivottables-en"},
}


def script_minute(dossier: Path) -> list[dict]:
    with unique(dossier, "*-script-minute.csv").open(encoding="utf-8") as f:
        return [{"id": r["sequence"], "debut_s": float(r["debut_s"]), "fin_s": float(r["fin_s"])}
                for r in csv.DictReader(f)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("langue", choices=["fr", "en"])
    ap.add_argument("--rendu", type=Path, required=True)
    ap.add_argument("--sortie", type=Path, required=True)
    a = ap.parse_args()
    lg, N = a.langue, NOMS[a.langue]
    a.sortie.mkdir(parents=True, exist_ok=True)

    # Une partie : (fichier, début dans le fichier, durée gardée, sous-titres, chapitres, fondus, rôle, séquences)
    parts = []

    def partie(f, debut, d, st, ch, fin=0.0, ouv=0.0, role="", seqs=None):
        st = [(x - debut, y - debut, txt) for x, y, txt in st if y > debut + 0.05 and x < debut + d - 0.05]
        st = [(max(0.0, x), min(d, y), txt) for x, y, txt in st]
        parts.append((f, debut, d, st, ch, {"in": ouv, "out": fin}, role, seqs or []))

    ouv = unique(a.rendu / "ouverture", "*.mp4")
    st_ouv = lire_sous_titres(unique(a.rendu / "ouverture", "*.srt"))
    if CLIP_OUVERTURE.exists():     # plan animé commun à toutes les vidéos Excel (DEC-078)
        partie(CLIP_OUVERTURE, 0.0, duree(CLIP_OUVERTURE), [], [(0.0, N["intro"])], role="clip")
        partie(ouv, 0.0, duree(ouv), st_ouv, [], fin=0.3, role="ouverture")
    else:
        print("ATTENTION : clip d'ouverture absent", CLIP_OUVERTURE, flush=True)
        partie(ouv, 0.0, duree(ouv), st_ouv, [(0.0, N["intro"])], fin=0.3, role="ouverture")

    chap = unique(a.rendu / "chapitres", "*.mp4")
    chap_st = lire_sous_titres(unique(a.rendu / "chapitres", "*.srt"))
    chap_t = {s["id"]: (s["debut_s"], s["fin_s"]) for s in script_minute(a.rendu / "chapitres")}
    for k in range(1, 7):
        c0, c1 = chap_t[f"ch-0{k}"]
        partie(chap, c0, c1 - c0, chap_st, [(0.0, f"{k}. {TITRES[lg][k - 1]}")], ouv=0.3, fin=0.25,
               role=f"chapitre-{k}")
        d_lec = a.rendu / f"lecon-{k}"
        v = unique(d_lec, "*.mp4")
        partie(v, 0.0, duree(v), lire_sous_titres(unique(d_lec, "*.srt")), [], ouv=0.25, fin=0.3,
               role=f"lecon-{k}", seqs=script_minute(d_lec))

    exo = unique(a.rendu / "exercices", "*.mp4")
    seq_ex = script_minute(a.rendu / "exercices")
    ch_ex = []
    for s in seq_ex:
        m = re.match(r"ex-0(\d)-enonce$", s["id"])
        if s["id"] == "ex-00-titre":
            ch_ex.append((s["debut_s"], N["exos"]))
        elif m and m.group(1) != "1":            # l'exercice 1 suit de près le titre (chapitres d'au moins 10 s)
            ch_ex.append((s["debut_s"], f"{N['exo']} {m.group(1)}"))
        elif s["id"] == "ex-07-projet-enonce":
            ch_ex.append((s["debut_s"], N["projet"]))
        elif s["id"] == "ex-90-resume":
            ch_ex.append((s["debut_s"], N["fin"]))
    partie(exo, 0.0, duree(exo), lire_sous_titres(unique(a.rendu / "exercices", "*.srt")), ch_ex, ouv=0.3,
           role="exercices", seqs=seq_ex)

    # sous-titres et chapitres décalés
    t, srt, chapitres, bornes = 0.0, [], [], []
    for f, debut, d, st, ch, _, role, seqs in parts:
        b = {"fichier": f.name, "role": role, "debut_s": round(t, 3), "duree_s": round(d, 3),
             "source_debut_s": round(debut, 3)}
        if seqs:     # temps des séquences dans la vidéo longue
            b["sequences"] = [{"id": s["id"], "debut_s": round(t + s["debut_s"] - debut, 3),
                               "fin_s": round(t + min(s["fin_s"], debut + d) - debut, 3)} for s in seqs]
        bornes.append(b)
        srt += [(t + x, t + y, txt) for x, y, txt in st]
        chapitres += [(t + c, titre) for c, titre in ch]
        t += d
    total = t
    nom = N["fichier"]
    with (a.sortie / f"{nom}.srt").open("w", encoding="utf-8") as fo:
        for i, (x, y, txt) in enumerate(srt, 1):
            fo.write(f"{i}\n{ts(x)} --> {ts(y)}\n{txt}\n\n")
    for (c0, _), (c1, titre) in zip(chapitres, chapitres[1:]):     # YouTube : chapitres d'au moins 10 s
        assert c1 - c0 >= 10, titre
    (a.sortie / f"{nom}-chapitres.txt").write_text("\n".join(f"{hms(c)} {titre}" for c, titre in chapitres) + "\n",
                                                   encoding="utf-8")

    entrees, filtres = [], []
    for i, (f, debut, d, _, _, fondu, _, _) in enumerate(parts):
        entrees += ["-ss", f"{debut:.3f}", "-t", f"{d:.3f}", "-i", str(f)]
        fv, fa = "", ""
        if fondu["in"]:
            fv += f",fade=t=in:st=0:d={fondu['in']}:color=0x0B1F33"
            fa += f",afade=t=in:st=0:d={fondu['in']}"
        if fondu["out"]:
            fv += f",fade=t=out:st={d - fondu['out']:.3f}:d={fondu['out']}:color=0x0B1F33"
            fa += f",afade=t=out:st={d - fondu['out']:.3f}:d={fondu['out']}"
        filtres.append(f"[{i}:v]fps=30,scale=1920:1080,setsar=1,format=yuv420p,trim=0:{d:.3f},setpts=PTS-STARTPTS{fv}[v{i}];"
                       f"[{i}:a]aresample=48000,aformat=channel_layouts=mono,apad,atrim=0:{d:.3f}{fa}[a{i}]")
    n = len(parts)
    concat = ";".join(filtres) + ";" + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
    mesure = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-nostats", *entrees, "-filter_complex",
                             concat + ";[v]nullsink;[a]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[an]",
                             "-map", "[an]", "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
    m = json.loads(mesure[mesure.rindex("{"):mesure.rindex("}") + 1])
    if m["input_i"] in ("-inf", "inf"):          # essai local sans voix
        ln = "anull"
    else:
        ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
              f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    mp4 = a.sortie / f"{nom}.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "error", *entrees, "-filter_complex",
                    concat + f";[a]{ln},aresample=48000[an]", "-map", "[v]", "-map", "[an]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-profile:v", "high", "-pix_fmt", "yuv420p",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-c:a", "aac", "-b:a", "192k", "-ac", "1", "-movflags", "+faststart", str(mp4)], check=True)
    controle = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(mp4), "-af",
                               "loudnorm=I=-14:print_format=json", "-f", "null", "-"],
                              capture_output=True, text=True).stderr
    lufs = json.loads(controle[controle.rindex("{"):controle.rindex("}") + 1])["input_i"]
    info = {"langue": lg, "fichier": mp4.name, "duree_s": round(duree(mp4), 3), "duree_prevue_s": round(total, 3),
            "volume_lufs": float(lufs), "parties": bornes,
            "chapitres": [{"t": round(c, 2), "hms": hms(c), "titre": ti} for c, ti in chapitres]}
    (a.sortie / "cours-complet.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in info.items() if k != "parties"}, ensure_ascii=False, indent=1))
    if abs(info["duree_s"] - total) > 0.5:
        raise SystemExit(f"Durée inattendue : {info['duree_s']} s au lieu de {total:.1f} s")


if __name__ == "__main__":
    main()
