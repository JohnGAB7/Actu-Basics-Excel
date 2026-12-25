#!/usr/bin/env python3
"""Remplace l'image des séquences « prise réelle » d'une leçon rendue par la prise filmée dans Excel.

    python3 incruster_prises.py LANGUE --rendu DOSSIER_DES_PARTIES

Lit prises/prises.yaml. Pour chaque leçon de la langue, le MP4 rendu par montage.py est réécrit : la voix, les
sous-titres et la durée ne changent pas ; seule l'image des séquences listées est remplacée par l'intervalle de la
prise, accéléré si la voix est plus courte (jamais plus de 3 fois), dernière image tenue si elle est plus longue.
La prise n'est ni recadrée ni retouchée (1920 × 1080 comme la vidéo).
"""
import argparse
import csv
import subprocess
from pathlib import Path

import yaml

ICI = Path(__file__).resolve().parent
a = argparse.ArgumentParser()
a.add_argument("langue")
a.add_argument("--rendu", type=Path, required=True)
args = a.parse_args()
conf = yaml.safe_load((ICI / "prises" / "prises.yaml").read_text(encoding="utf-8"))
for partie, c in conf.items():
    if c["langue"] != args.langue:
        continue
    partie = c.get("partie", partie)
    d = args.rendu / partie
    mp4 = next(p for p in d.glob("*.mp4"))
    with next(d.glob("*-script-minute.csv")).open(encoding="utf-8") as f:
        seqs = {r["sequence"]: (float(r["debut_s"]), float(r["fin_s"])) for r in csv.DictReader(f)}
    plans = sorted(((seqs[k][0], seqs[k][1], v) for k, v in c["plans"].items()), key=lambda x: x[0])
    # une entrée ffmpeg par morceau (chacune lue une seule fois, en continu : peu de mémoire)
    entrees, filtres, morceaux, t = [], [], [], 0.0
    prise = str(ICI / "prises" / c["prise"])
    for deb, fin, (p0, p1) in plans:
        if deb > t + 1e-3:
            entrees += ["-ss", f"{t:.3f}", "-t", f"{deb - t:.3f}", "-i", str(mp4)]
            k = len(entrees) // 6          # l'entrée 0 est la leçon entière (son)
            filtres.append(f"[{k}:v]setpts=PTS-STARTPTS,fps=30,format=yuv420p[m{k}]")
            morceaux.append(f"[m{k}]")
        dv, dp = fin - deb, p1 - p0
        vit = min(3.0, dp / dv) if dp > dv else 1.0
        entrees += ["-ss", f"{p0:.3f}", "-t", f"{dp:.3f}", "-i", prise]
        k = len(entrees) // 6          # l'entrée 0 est la leçon entière (son)
        filtres.append(f"[{k}:v]setpts=(PTS-STARTPTS)/{vit:.4f},fps=30,tpad=stop_mode=clone:stop_duration={dv + 1:.3f},"
                       f"trim=duration={dv:.3f},setpts=PTS-STARTPTS,format=yuv420p[m{k}]")
        morceaux.append(f"[m{k}]")
        t = fin
        print(f"{partie} : séquence de {dv:.1f} s ← prise {p0}-{p1} s (vitesse ×{vit:.2f})")
    entrees += ["-ss", f"{t:.3f}", "-t", "100000", "-i", str(mp4)]
    k = len(entrees) // 6          # l'entrée 0 est la leçon entière (son)
    filtres.append(f"[{k}:v]setpts=PTS-STARTPTS,fps=30,format=yuv420p[m{k}]")
    morceaux.append(f"[m{k}]")
    filtres.append("".join(morceaux) + f"concat=n={len(morceaux)}:v=1:a=0[v]")
    tmp = mp4.with_suffix(".prise.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4)] + entrees +
                   ["-filter_complex", ";".join(filtres),
                    "-map", "[v]", "-map", "0:a", "-c:a", "copy", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-r", "30", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(mp4)
    print(f"{partie} : prise incrustée dans {mp4.name}")
