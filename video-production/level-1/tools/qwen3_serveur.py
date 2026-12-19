"""Serveur de synthèse Qwen3-TTS (Alibaba, licence Apache 2.0), exécuté dans son PROPRE environnement Python.

Voix française des vidéos Excel à venir (DEC-077, JG 14/12/2026), comme le Parcours statistique (DEC-043).
Repris de la fonction qwen de production/lmec/voix_serveur.py du dépôt ACTU-BASICS (mêmes réglages : modèle
1.7B Base, clonage de voix à partir d'une phrase de référence lue par Kokoro, graine 7).
Même protocole que chatterbox_serveur.py : une requête JSON par ligne
    {"texte", "destination", "reference", "reference_texte", "langue", "modele"}
réponse {"ok": true} ou {"ok": false, "erreur": "..."}.
"""
from __future__ import annotations

import json
import os
import sys

LANGUES = {"fr": "French", "en": "English"}


def main() -> int:
    sortie = sys.stdout
    sys.stdout = sys.stderr                              # les messages des bibliothèques ne polluent pas le protocole
    import soundfile as sf
    import torch
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(max(1, os.cpu_count() or 1))
    appareil = "cuda" if torch.cuda.is_available() else "cpu"
    modeles: dict = {}
    print(json.dumps({"ok": True, "pret": True}), file=sortie, flush=True)
    for ligne in sys.stdin:
        if not ligne.strip():
            continue
        try:
            r = json.loads(ligne)
            m = modeles.get(r["modele"])
            if m is None:
                m = modeles[r["modele"]] = Qwen3TTSModel.from_pretrained(
                    r["modele"], device_map=appareil, dtype=torch.float32 if appareil == "cpu" else torch.bfloat16)
            torch.manual_seed(7)
            wavs, sr = m.generate_voice_clone(text=r["texte"], language=LANGUES[r.get("langue", "fr")],
                                              ref_audio=r["reference"], ref_text=r["reference_texte"])
            sf.write(r["destination"], wavs[0], sr)
            print(json.dumps({"ok": True, "taux": sr}), file=sortie, flush=True)
        except Exception as exc:                         # noqa: BLE001 — renvoyé à l'appelant
            print(json.dumps({"ok": False, "erreur": f"{type(exc).__name__}: {exc}"[:500]}), file=sortie, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
