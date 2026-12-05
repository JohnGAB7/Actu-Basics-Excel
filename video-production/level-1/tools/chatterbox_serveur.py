"""Serveur de synthèse Chatterbox Multilingual (Resemble AI, licence MIT), exécuté dans son PROPRE
environnement Python : Chatterbox et Kokoro n'acceptent pas les mêmes versions de numpy et de torch.

Repris tel quel du moteur ACTU-BASICS (le-monde-en-chiffres, production/lmec/chatterbox_serveur.py).
voix_chatterbox.py le lance une fois et lui envoie une requête JSON par ligne :
    {"texte": "...", "destination": "/chemin.wav", "reference": "/ref.wav", "langue": "fr",
     "expressivite": 0.6, "cfg": 0.5, "graine": 7}
Réponse, une ligne JSON : {"ok": true, "taux": 24000} ou {"ok": false, "erreur": "..."}.
Le modèle n'est chargé qu'une fois. Ce fichier n'importe rien du moteur (autre environnement).

    <python-chatterbox> production/lmec/chatterbox_serveur.py
"""
from __future__ import annotations

import json
import sys
import wave


def _charger():
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    try:
        return ChatterboxMultilingualTTS.from_pretrained(device="cpu", t3_model="v3")
    except TypeError:                                    # version sans le paramètre t3_model
        return ChatterboxMultilingualTTS.from_pretrained(device="cpu")


def main() -> int:
    import numpy as np
    import torch
    sortie = sys.stdout
    sys.stdout = sys.stderr                              # les messages de la bibliothèque ne polluent pas le protocole
    modele = _charger()
    print(json.dumps({"ok": True, "pret": True, "taux": modele.sr}), file=sortie, flush=True)
    for ligne in sys.stdin:
        if not ligne.strip():
            continue
        try:
            r = json.loads(ligne)
            torch.manual_seed(int(r.get("graine", 7)))   # même phrase, même réglage : même audio
            y = modele.generate(r["texte"], language_id=r.get("langue", "fr"), audio_prompt_path=r["reference"],
                                exaggeration=float(r.get("expressivite", 0.6)), cfg_weight=float(r.get("cfg", 0.5)))
            x = y.squeeze().cpu().numpy().astype(np.float32)
            with wave.open(r["destination"], "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(modele.sr)
                w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
            print(json.dumps({"ok": True, "taux": modele.sr}), file=sortie, flush=True)
        except Exception as exc:                         # noqa: BLE001 — renvoyé au moteur, qui décide
            print(json.dumps({"ok": False, "erreur": f"{type(exc).__name__}: {exc}"[:500]}), file=sortie, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
