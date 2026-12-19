#!/usr/bin/env python3
"""Narration Chatterbox des vidéos Excel Niveau 1 (voix Actu-Basics, choix de JG du 5/12/2026).

Chaque phrase de la voix d'une séquence est synthétisée séparément (comme la chaîne ACTU-BASICS),
puis les phrases sont assemblées avec des pauses selon la ponctuation. Rien n'est accéléré.

Sorties dans DOSSIER/<id-sequence>.wav (48 kHz mono) + <id-sequence>.json (début/fin de chaque phrase,
pour caler les sous-titres sur la voix réelle), et texte-dit.txt (ce que la voix a reçu).

Moteur Qwen3-TTS en option (--moteur qwen3) : voix française des vidéos Excel à venir (DEC-077, JG 14/12/2026),
mêmes réglages que le Parcours statistique (DEC-043, DEC-058 : débit 0,9). Les leçons déjà rendues gardent Chatterbox.

Deux étapes, deux environnements Python (Kokoro et Chatterbox n'acceptent pas les mêmes numpy/torch) :
  python3 voix_chatterbox.py reference --langue fr --modeles DOSSIER_KOKORO --sortie REF.wav
  python3 voix_chatterbox.py synthese TIMELINE.yaml --reference REF.wav --python-chatterbox PY --sortie DOSSIER
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import yaml

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from lecture_excel import lire  # noqa: E402

CONFIG = yaml.safe_load((ICI.parent / "voix" / "voix.yaml").read_text(encoding="utf-8"))
TAUX = 48000
PAUSES = {"?": 0.6, "!": 0.4, ".": 0.4, "…": 0.5, ":": 0.25, ";": 0.3}


def decouper(texte: str) -> list[str]:
    texte = re.sub(r"\s+", " ", texte).strip()
    return [p for p in re.split(r"(?<=[.!?…;:])\s+(?=\S)", texte) if p.strip()]


def decouper_dec044(texte: str) -> list[str]:
    """Règle DEC-044 (voix Qwen3) : coupure seulement après . ! ? … (jamais après : ou ;), et chaque morceau
    d'au moins quatre mots (un morceau plus court est joint au suivant, ou au précédent en fin de texte)."""
    texte = re.sub(r"\s+", " ", texte).strip()
    bruts = [p for p in re.split(r"(?<=[.!?…])\s+(?=\S)", texte) if p.strip()]
    out = []
    for p in bruts:
        if out and len(out[-1].split()) < 4:
            out[-1] += " " + p
        else:
            out.append(p)
    if len(out) > 1 and len(out[-1].split()) < 4:
        fin = out.pop()
        out[-1] += " " + fin
    return out


def majuscule(dite: str) -> str:
    """Le texte prononcé commence toujours par une majuscule (JG, 14/12 : sinon le début est mal dit)."""
    for i, c in enumerate(dite):
        if c.isalpha():
            return dite[:i] + c.upper() + dite[i + 1:]
        if c.isdigit():
            return dite
    return dite


def wav_info(p: Path):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def reference(args):
    from kokoro_onnx import Kokoro
    import numpy as np
    k = Kokoro(str(args.modeles / "kokoro-v1.0.onnx"), str(args.modeles / "voices-v1.0.bin"))
    if args.moteur == "qwen3":      # phrase entière : Qwen3 a besoin de sa transcription exacte
        q = CONFIG["qwen3"][args.langue]
        x, taux = k.create(q["reference"], voice=q["kokoro_voix"], speed=1.0, lang=q["kokoro_langue"])
    else:
        ref = CONFIG["voix"][args.langue]["reference"]
        x, taux = k.create(ref["texte"], voice=ref["kokoro_voix"], speed=1.0, lang=ref["langue"])
        x = x[: int(float(ref["duree"]) * taux)]
    with wave.open(str(args.sortie), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(taux)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    print(f"référence {args.langue} : {args.sortie}")


def assembler(parties, destination: Path):
    with wave.open(str(destination), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(TAUX)
        for chemin, duree in parties:
            if chemin is None:
                out.writeframes(b"\x00\x00" * int(round(duree * TAUX)))
            else:
                with wave.open(str(chemin)) as w:
                    out.writeframes(w.readframes(w.getnframes()))


def synthese(args):
    tl = yaml.safe_load(args.timeline.read_text(encoding="utf-8"))
    langue = tl["langue"]
    reglages = CONFIG["voix"][langue]
    qwen = CONFIG["qwen3"][langue] if args.moteur == "qwen3" else None
    lexique = CONFIG.get("prononciation") or {}
    sortie = args.sortie
    sortie.mkdir(parents=True, exist_ok=True)
    cache = args.cache
    cache.mkdir(parents=True, exist_ok=True)
    ref_hash = hashlib.sha256(args.reference.read_bytes()).hexdigest()[:12]
    script = ICI / ("qwen3_serveur.py" if qwen else "chatterbox_serveur.py")
    serveur = subprocess.Popen([args.python_chatterbox, str(script)], stdin=subprocess.PIPE,
                               stdout=subprocess.PIPE, text=True, encoding="utf-8", bufsize=1)
    if not json.loads(serveur.stdout.readline()).get("pret"):
        raise SystemExit("Chatterbox n'a pas démarré")
    journal = []
    index = {}
    (sortie / "phrases").mkdir(exist_ok=True)
    for seq in tl["sequences"]:
        texte = (seq.get("voix") or "").strip()
        if not texte:
            continue
        parties, phrases, t = [], [], 0.0
        for k, phrase in enumerate(decouper_dec044(texte) if qwen else decouper(texte)):
            dite = lire(seq.get("voix_dite", {}).get(phrase, phrase) if isinstance(seq.get("voix_dite"), dict) else phrase,
                        langue, lexique)
            if qwen:
                dite = majuscule(dite)
            if qwen:
                cle = hashlib.sha256(json.dumps(["qwen3-v3", dite, langue, qwen, ref_hash], ensure_ascii=False,
                                                sort_keys=True).encode()).hexdigest()[:20]
            else:
                cle = hashlib.sha256(json.dumps([dite, langue, reglages["expressivite"], reglages["cfg"],
                                                 reglages["graine"], ref_hash], ensure_ascii=False).encode()).hexdigest()[:20]
            wav = cache / f"{cle}.wav"
            if not wav.exists():
                brut = cache / f"{cle}.brut.wav"
                req = {"texte": dite, "destination": str(brut), "reference": str(args.reference), "langue": langue,
                       "expressivite": reglages["expressivite"], "cfg": reglages["cfg"], "graine": reglages["graine"]}
                if qwen:
                    req.update({"modele": qwen["modele"], "reference_texte": qwen["reference"]})
                serveur.stdin.write(json.dumps(req, ensure_ascii=False) + "\n")
                serveur.stdin.flush()
                rep = json.loads(serveur.stdout.readline())
                if not rep.get("ok"):
                    raise SystemExit(f"Chatterbox : {rep.get('erreur')}")
                # 48 kHz mono, silences de début/fin retirés (Chatterbox : aucun changement de vitesse ;
                # Qwen3 : débit 0,9 sans changer la hauteur, comme le Parcours statistique, DEC-058)
                tempo = f"atempo={qwen['debit']}," if qwen and float(qwen.get("debit", 1)) != 1 else ""
                # Qwen3 (JG, 14/12 : débuts de phrase avalés) : comme le moteur Actu-Basics, la sortie de Qwen3 n'est
                # jamais rognée (son attaque naturelle reste entière) ; seul le débit 0,9 est appliqué.
                filtre = (tempo.rstrip(",") or "anull") if qwen else (
                    "silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-50dB,areverse")
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(brut), "-af", filtre,
                                "-ar", str(TAUX), "-ac", "1", "-sample_fmt", "s16", str(wav)], check=True)
                brut.unlink(missing_ok=True)
            d = wav_info(wav)
            shutil.copy(wav, sortie / "phrases" / wav.name)
            index[phrase] = {"fichier": f"phrases/{wav.name}", "dit": dite, "duree": round(d, 3)}
            if k:
                p = PAUSES.get(phrases[-1]["texte"].rstrip()[-1:], 0.3)
                parties.append((None, p))
                t += p
            parties.append((wav, d))
            phrases.append({"texte": phrase, "dit": dite, "debut": round(t, 3), "fin": round(t + d, 3)})
            t += d
            print(f"  {seq['id']} [{k}] {d:5.2f} s  {dite}", flush=True)
        assembler(parties, sortie / f"{seq['id']}.wav")
        (sortie / f"{seq['id']}.json").write_text(json.dumps({"phrases": phrases}, ensure_ascii=False, indent=1),
                                                    encoding="utf-8")
        journal += [f"{seq['id']}\t{p['debut']:.2f}-{p['fin']:.2f}\t{p['dit']}" for p in phrases]
    (sortie / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    (sortie / "texte-dit.txt").write_text("\n".join(journal) + "\n", encoding="utf-8")
    shutil.copy(args.reference, sortie / "reference-timbre.wav")
    serveur.stdin.close()


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="etape", required=True)
    r = sp.add_parser("reference")
    r.add_argument("--langue", required=True)
    r.add_argument("--modeles", type=Path, required=True)
    r.add_argument("--sortie", type=Path, required=True)
    r.add_argument("--moteur", choices=["chatterbox", "qwen3"], default="chatterbox")
    s = sp.add_parser("synthese")
    s.add_argument("timeline", type=Path)
    s.add_argument("--reference", type=Path, required=True)
    s.add_argument("--python-chatterbox", required=True, help="Python de l'environnement du moteur choisi")
    s.add_argument("--moteur", choices=["chatterbox", "qwen3"], default="chatterbox")
    s.add_argument("--sortie", type=Path, required=True)
    s.add_argument("--cache", type=Path, default=Path(".cache-voix"))
    a = ap.parse_args()
    reference(a) if a.etape == "reference" else synthese(a)


if __name__ == "__main__":
    main()
