#!/usr/bin/env python3
"""Assemble la vidéo longue « Excel Niveau 1, cours complet » d'une langue.

    python3 assembler.py LANGUE --ouverture DOSSIER --chapitres DOSSIER --exercices DOSSIER --sortie DOSSIER [--lecons DOSSIER]

Ordre : clip d'ouverture (DEC-078) → ouverture (seule salutation) → pour chaque leçon, une carte de chapitre animée
(parcours des sept leçons et des exercices, phrase de liaison) puis la leçon sans son titre ni son accueil, et sans sa
carte de fin → exercices résolus, résumé, appel à l'action, suite et fin. Entre les parties, passage bref par le bleu
nuit de la charte (fondus). Retour de JG du 15/12/2026 : pas de « Bienvenue » à chaque leçon, de vraies transitions.
Le contenu des leçons n'est pas modifié. Volume final à -14 LUFS (DEC-067), mesuré en deux passes.

Sorties : MP4 1920×1080 H.264/AAC, SRT complet, chapitres (texte prêt à coller dans la description) et
cours-complet.json (durées, parties avec leur rôle, chapitres).
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
from pathlib import Path

import yaml

from retouches import retoucher

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
LECONS = RACINE / "videos" / "niveau-1"
CLIP_OUVERTURE = Path(__file__).resolve().parent.parent / "clips" / "ouverture-bureau.mp4"
FIN_LECON_S = 6.0   # carton « fin » des leçons : duree_min 6, sans voix (vérifié dans les 14 timelines)
TITRES = {
    "fr": ["Découvrir l'interface d'Excel", "Classeur, feuille, cellule et plage", "Saisir et modifier des données",
           "Types de données et formats", "Organiser une feuille de calcul", "Références de cellules et premier calcul",
           "Enregistrer, partager et imprimer"],
    "en": ["Discover the Excel interface", "Workbook, worksheet, cell and range", "Entering and editing data",
           "Data types and number formats", "Organizing a worksheet", "Cell references and your first calculation",
           "Saving, sharing and printing"],
}
NOMS = {"fr": ("Introduction et question d'examen", "Exercice", "Résumé, défi et suite",
               "actu-basics-excel-niveau-1-cours-complet-fr"),
        "en": ("Introduction and exam question", "Exercise", "Summary, challenge and what's next",
               "actu-basics-excel-level-1-full-course-en")}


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


def debut_apres_accueil(st, timeline: Path) -> float:
    """Instant où commence la leçon proprement dite, après son titre et son accueil (« Bienvenue… »).

    L'accueil est la 2e séquence de chaque leçon (vérifié dans les 14 timelines). Sa voix est retrouvée dans les
    sous-titres ; la séquence suivante commence 0,5 s avant sa première phrase (fondu de 0,35 s compris) : on coupe
    0,15 s avant cette phrase, une fois le fondu terminé."""
    seqs = yaml.safe_load(timeline.read_text(encoding="utf-8"))["sequences"]
    assert seqs[0]["type"] == "titre" and seqs[1]["id"].endswith("-accueil"), timeline
    norm = lambda x: re.sub(r"\W+", "", x.lower())
    accueil = norm(seqs[1]["voix"])
    vu = False
    for x, _, txt in st:
        if not norm(txt):                    # bloc de ponctuation seule (« ? ») : il appartient à la phrase en cours
            continue
        if norm(txt) in accueil:
            vu = True
        elif vu:
            return x - 0.15
    raise SystemExit(f"{timeline} : fin de l'accueil introuvable dans les sous-titres")


def unique(dossier: Path, motif: str) -> Path:
    r = sorted(p for p in dossier.glob(motif) if "voix" not in p.name)
    if len(r) != 1:
        raise SystemExit(f"{dossier}/{motif} : {len(r)} fichiers")
    return r[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("langue", choices=["fr", "en"])
    ap.add_argument("--ouverture", type=Path, required=True)
    ap.add_argument("--exercices", type=Path, required=True)
    ap.add_argument("--chapitres", type=Path, required=True, help="rendu de chapitres-<langue>.yaml (cartes de chapitre)")
    ap.add_argument("--sortie", type=Path, required=True)
    ap.add_argument("--lecons", type=Path, help="leçons revoicées (Qwen3, choix de JG du 14/12) : F01-0k/*.mp4 + .srt ;"
                    " sinon les leçons validées de videos/niveau-1")
    a = ap.parse_args()
    lg = a.langue
    intro_ch, ex_ch, fin_ch, nom = NOMS[lg]
    a.sortie.mkdir(parents=True, exist_ok=True)

    # Une partie = un morceau de fichier : (fichier, début dans le fichier, durée gardée, sous-titres, chapitres,
    # fondus {"in": s, "out": s}, rôle). Retour de JG (15/12/2026) : une seule salutation, au début ; de vraies transitions.
    # Chaque leçon commence donc après son titre et son accueil (« Bienvenue… »), précédée d'une carte de chapitre animée
    # (chapitres-<langue>.yaml) dont la voix relie la leçon précédente à la suivante ; passage par le bleu nuit entre les deux.
    parts = []
    def partie(f, debut, d, st, ch, fin=None, ouv=None, role=""):
        st = [(x - debut, y - debut, txt) for x, y, txt in st if y > debut + 0.05 and x < debut + d - 0.05]
        st = [(max(0.0, x), min(d, y), txt) for x, y, txt in st]
        parts.append((f, debut, d, st, ch, {"in": ouv or 0.0, "out": fin or 0.0}, role))
    ouv = unique(a.ouverture, "*.mp4")
    if CLIP_OUVERTURE.exists():     # plan animé commun à toutes les vidéos Excel (choix de JG, 14/12/2026)
        partie(CLIP_OUVERTURE, 0.0, duree(CLIP_OUVERTURE), [], [(0.0, intro_ch)], role="clip")
        partie(ouv, 0.0, duree(ouv), lire_sous_titres(unique(a.ouverture, "*.srt")), [], fin=0.3, role="ouverture")
    else:
        partie(ouv, 0.0, duree(ouv), lire_sous_titres(unique(a.ouverture, "*.srt")), [(0.0, intro_ch)], fin=0.3,
               role="ouverture")
    chap = unique(a.chapitres, "*.mp4")
    chap_st = lire_sous_titres(unique(a.chapitres, "*.srt"))
    with unique(a.chapitres, "*-script-minute.csv").open(encoding="utf-8") as f:
        chap_t = {r["sequence"]: (float(r["debut_s"]), float(r["fin_s"])) for r in csv.DictReader(f)}
    for k in range(1, 8):
        if a.lecons:
            v = unique(a.lecons / f"F01-{k:02}", "*.mp4")
            sous_titres = unique(a.lecons / f"F01-{k:02}", "*.srt")
        else:
            v = LECONS / f"actu-basics-f01-{k:02}-{lg}-v01.mp4"
            sous_titres = v.with_suffix(".vtt")
        if k == 1 and not a.lecons:
            # leçon 1 validée : pastille 7 replacée sur la barre d'état (retour de JG, 15/12/2026 ; retouches.py)
            retouchee = a.sortie.parent / f"_lecons-retouchees-{lg}" / f"F01-{k:02}.mp4"   # hors livrables
            retouchee.parent.mkdir(parents=True, exist_ok=True)
            print(f"Leçon {k} :", retoucher(v, ICI.parent / f"F01-{k:02}" / f"timeline-{lg}.yaml", retouchee,
                                            pastille=True), flush=True)
            v = retouchee
        c0, c1 = chap_t[f"ch-0{k}"]
        partie(chap, c0, c1 - c0, chap_st, [(0.0, f"{k}. {TITRES[lg][k - 1]}")], ouv=0.3, fin=0.25, role=f"chapitre-{k}")
        st = lire_sous_titres(sous_titres)
        coupe = debut_apres_accueil(st, ICI.parent / f"F01-{k:02}" / f"timeline-{lg}.yaml")
        garde = duree(v) - FIN_LECON_S - coupe
        partie(v, coupe, garde, st, [], ouv=0.25, fin=0.3, role=f"lecon-{k}")
    exo = unique(a.exercices, "*.mp4")
    ch_ex = []
    with unique(a.exercices, "*-script-minute.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            m = re.match(r"ex-0(\d)-enonce$", r["sequence"])
            if r["sequence"] == "ex-00-titre":
                ch_ex.append((float(r["debut_s"]), {"fr": "Exercices résolus", "en": "Worked exercises"}[lg]))
            elif m and m.group(1) != "1":
                ch_ex.append((float(r["debut_s"]), f"{ex_ch} {m.group(1)}"))
            elif r["sequence"] == "ex-90-resume":
                ch_ex.append((float(r["debut_s"]), fin_ch))
    partie(exo, 0.0, duree(exo), lire_sous_titres(unique(a.exercices, "*.srt")), ch_ex, ouv=0.3, role="exercices")

    # sous-titres et chapitres décalés
    t, srt, chapitres, bornes = 0.0, [], [], []
    for f, debut, d, st, ch, _, role in parts:
        bornes.append({"fichier": f.name, "role": role, "debut_s": round(t, 3), "duree_s": round(d, 3),
                       "source_debut_s": round(debut, 3)})
        srt += [(t + x, t + y, txt) for x, y, txt in st]
        chapitres += [(t + c, titre) for c, titre in ch]
        t += d
    total = t
    with (a.sortie / f"{nom}.srt").open("w", encoding="utf-8") as fo:
        for i, (x, y, txt) in enumerate(srt, 1):
            fo.write(f"{i}\n{ts(x)} --> {ts(y)}\n{txt}\n\n")
    # YouTube : premier chapitre à 0:00, chacun d'au moins 10 s
    for (c0, _), (c1, titre) in zip(chapitres, chapitres[1:]):
        assert c1 - c0 >= 10, titre
    (a.sortie / f"{nom}-chapitres.txt").write_text("\n".join(f"{hms(c)} {titre}" for c, titre in chapitres) + "\n",
                                                   encoding="utf-8")

    # audio : concaténation, mesure (passe 1), puis encodage final avec la correction (passe 2)
    entrees, filtres = [], []
    for i, (f, debut, d, _, _, fondu, _) in enumerate(parts):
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
    mesure = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *entrees, "-filter_complex",
                             concat + ";[v]nullsink;[a]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[an]",
                             "-map", "[an]", "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
    m = json.loads(mesure[mesure.rindex("{"):mesure.rindex("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    mp4 = a.sortie / f"{nom}.mp4"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *entrees, "-filter_complex",
                    concat + f";[a]{ln},aresample=48000[an]", "-map", "[v]", "-map", "[an]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-profile:v", "high", "-pix_fmt", "yuv420p",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-c:a", "aac", "-b:a", "192k", "-ac", "1", "-movflags", "+faststart", str(mp4)], check=True)
    controle = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-af",
                               "loudnorm=I=-14:print_format=json", "-f", "null", "-"],
                              capture_output=True, text=True).stderr
    lufs = json.loads(controle[controle.rindex("{"):controle.rindex("}") + 1])["input_i"]
    info = {"langue": lg, "fichier": mp4.name, "duree_s": round(duree(mp4), 3), "duree_prevue_s": round(total, 3),
            "volume_lufs": float(lufs), "parties": bornes,
            "chapitres": [{"t": round(c, 2), "hms": hms(c), "titre": ti} for c, ti in chapitres]}
    (a.sortie / "cours-complet.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False, indent=1))
    if abs(info["duree_s"] - total) > 0.5:
        raise SystemExit(f"Durée inattendue : {info['duree_s']} s au lieu de {total:.1f} s")


if __name__ == "__main__":
    main()
