#!/usr/bin/env python3
"""Pose les annotations des captures Excel dans les fiches HTML.

Les captures restent des fichiers non modifiés : encadrés, flèches et pastilles
numérotées sont dessinés en calque (SVG + HTML) au-dessus de l'image.
Les définitions sont dans data/study-sheet-shots.json.

Chaque figure est insérée entre deux commentaires :
    <!-- annotated-shot:ID --> … <!-- /annotated-shot:ID -->
Le script remplace ce bloc s'il existe. Sinon, il remplace l'élément
désigné par "replace" (texte exact) ou insère le bloc après "after".

Usage : python3 scripts/annotate_shots.py [--check]
--check : vérifie que les fiches sont à jour sans les modifier (pour la CI).
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "data" / "study-sheet-shots.json"

HINT = {
    "fr": "Fais glisser l'image horizontalement pour voir toute la capture.",
    "en": "Swipe the image sideways to see the whole screenshot.",
}
PAD = 4
REGION = {"fr": "Capture annotée", "en": "Annotated screenshot"}


def esc(text):
    return html.escape(str(text), quote=True)


def edge_point(px, py, box):
    """Point du bord de l'encadré le plus proche de la pastille."""
    x, y, w, h = box
    cx = min(max(px, x), x + w)
    cy = min(max(py, y), y + h)
    if x < px < x + w and y < py < y + h:  # pastille dans l'encadré : non prévu
        raise ValueError("pin inside box")
    return cx, cy


def render(shot_id, shot):
    w, h = shot["size"]
    lang = shot["lang"]
    marker = f"ah-{shot_id}"
    svg = [
        f'<svg class="shot-marks" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false">',
        f'<defs><marker id="{marker}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" class="shot-arrowhead"/></marker></defs>',
    ]
    pins = []
    legend = []
    for m in shot["marks"]:
        px, py = m["pin"]
        # Encadré élargi de quelques pixels : le cadre natif d'Excel (sélection, bouton) reste visible.
        bx, by = max(m["box"][0] - PAD, 0), max(m["box"][1] - PAD, 0)
        bw = min(m["box"][0] + m["box"][2] + PAD, w) - bx
        bh = min(m["box"][1] + m["box"][3] + PAD, h) - by
        ex, ey = edge_point(px, py, (bx, by, bw, bh))
        svg.append(f'<rect class="shot-box-halo" x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6"/>')
        svg.append(f'<rect class="shot-box" x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6"/>')
        if (ex, ey) != (px, py):
            svg.append(f'<line class="shot-lead-halo" x1="{px}" y1="{py}" x2="{ex}" y2="{ey}"/>')
            svg.append(f'<line class="shot-lead" x1="{px}" y1="{py}" x2="{ex}" y2="{ey}" marker-end="url(#{marker})"/>')
        side = m.get("side", "right")
        pins.append(
            f'<span class="shot-pin shot-pin-{side}" style="left:{px / w * 100:.3f}%;top:{py / h * 100:.3f}%">'
            f'<b>{m["n"]}</b><span>{esc(m["label"])}</span></span>'
        )
        legend.append(f'<li><strong>{esc(m["label"])}</strong> {esc(m["text"])}</li>')
    svg.append("</svg>")
    return "\n".join([
        f"<!-- annotated-shot:{shot_id} -->",
        f'<figure class="annotated-shot" id="shot-{shot_id}">',
        f'<p class="shot-hint">{HINT[lang]}</p>',
        f'<div class="shot-scroll" tabindex="0" role="region" aria-label="{REGION[lang]}">'
        f'<div class="shot-frame" style="aspect-ratio:{w}/{h}">',
        f'<img src="{esc(shot["src"])}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(shot["alt"])}">',
        "".join(svg),
        "".join(pins),
        "</div></div>",
        f'<figcaption>{esc(shot["caption"])}</figcaption>',
        '<ol class="shot-legend">' + "".join(legend) + "</ol>",
        "</figure>",
        f"<!-- /annotated-shot:{shot_id} -->",
    ])


def apply(check=False):
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    stale = []
    pages = {}
    for shot_id, shot in spec.items():
        if shot_id.startswith("_"):
            continue
        path = ROOT / shot["sheet"]
        text = pages.get(path) or path.read_text(encoding="utf-8")
        block = render(shot_id, shot)
        pattern = re.compile(
            rf"<!-- annotated-shot:{re.escape(shot_id)} -->.*?<!-- /annotated-shot:{re.escape(shot_id)} -->",
            re.S,
        )
        if pattern.search(text):
            new = pattern.sub(lambda _: block, text)
        elif shot.get("replace") and shot["replace"] in text:
            new = text.replace(shot["replace"], block, 1)
        elif shot.get("after") and shot["after"] in text:
            new = text.replace(shot["after"], shot["after"] + "\n" + block, 1)
        else:
            raise SystemExit(f"{shot_id}: emplacement introuvable dans {shot['sheet']}")
        if new != text:
            stale.append(f"{shot['sheet']} ({shot_id})")
        pages[path] = new
    if check:
        if stale:
            raise SystemExit("Fiches à régénérer : " + ", ".join(stale))
        print("OK — annotations des captures à jour.")
        return
    for path, text in pages.items():
        path.write_text(text, encoding="utf-8")
    print("Mises à jour :", ", ".join(stale) if stale else "aucune")


if __name__ == "__main__":
    apply(check="--check" in sys.argv)
