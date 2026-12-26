#!/usr/bin/env python3
"""Moteur de montage des vidéos Actu-Basics Excel — Niveau 1.

Le « projet de montage éditable » d'une vidéo est son fichier timeline YAML
(video-production/level-1/F01-xx/timeline-<langue>.yaml). Ce script le lit et produit :

  - la vidéo MP4 1920×1080, H.264 + AAC ;
  - la piste de narration séparée (WAV) — ou une piste voix en attente (silence) si aucun
    enregistrement validé n'est présent ;
  - les sous-titres SRT ;
  - le script minuté (CSV) qui sert de conducteur pour enregistrer la voix ;
  - les images de contrôle : chaque encadré dessiné à 100 % sur la capture source, et une
    planche des images clés du montage.

Principes (CLAUDE_HANDOFF.md) :
  - les captures Excel ne sont jamais recréées, étirées ni retouchées : elles sont seulement
    mises à l'échelle proportionnellement ; les annotations sont dessinées par-dessus ;
  - les encadrés sont définis en pixels de la capture source : ils suivent exactement les zooms ;
  - une manipulation qui n'a pas été enregistrée est remplacée par un carton « prise à
    intégrer » clairement identifié, jamais par une simulation ;
  - la narration n'est jamais accélérée : la durée de chaque séquence découle de la voix.

Usage :
  python3 montage.py TIMELINE.yaml --sortie DOSSIER [--voix DOSSIER_WAV] [--apercu]
"""
from __future__ import annotations

import argparse
import csv
import math
import re
import subprocess
import sys
import wave
from dataclasses import dataclass, field
from pathlib import Path

import cairo
import numpy as np
import yaml

W, H, FPS = 1920, 1080, 30
NAVY = (11 / 255, 31 / 255, 51 / 255)
TURQ = (19 / 255, 184 / 255, 176 / 255)
GOLD = (214 / 255, 169 / 255, 74 / 255)
WHITE = (1.0, 1.0, 1.0)
FONT = "Inter"
AUDIO_RATE = 48000
# Silence minimal après une phrase, selon sa ponctuation (débit posé pour une leçon).
PAUSE_PHRASE = {".": 0.75, "?": 0.9, "!": 0.6, "…": 0.8, ":": 0.45, ";": 0.5}

# Débit de lecture estimé (caractères par seconde) tant qu'aucune voix n'est enregistrée.
# Valeur prudente pour une narration posée ; remplacée par la durée réelle dès qu'un WAV existe.
DEBIT_ESTIME = {"fr": 13.5, "en": 14.0}

# Parties nouvelles (ouverture, exercices) : mise en scène inspirée du Parcours statistique (accord de JG, 14/12/2026).
# Tout est facultatif : une timeline qui n'emploie pas ces champs (les 14 leçons validées) est rendue à l'identique.
ORANGE = (230 / 255, 96 / 255, 0)
CREME = (245 / 255, 243 / 255, 238 / 255)
COULEURS_REF = [(0.27, 0.45, 0.85), (0.86, 0.22, 0.22), (0.55, 0.30, 0.78), (0.12, 0.62, 0.32)]  # comme Excel
REF_PLAGE = r"\$?[A-Z]{1,3}\$?\d{1,4}(?::\$?[A-Z]{1,3}\$?\d{1,4})?"   # B2, $F$1 ou B2:B6
PERSO_ZONE = (160, 660)          # John à gauche (retour de JG, 15/12/2026) : sa main tendue vise le contenu, à droite
CONTENU = (700, 1760)            # zone du contenu quand le personnage est là (gardée par les Shorts : x 160 → 1760)
# Niveau 3 (analyse de données), opt-in : remplissages de la mise en forme conditionnelle, comme les styles d'Excel
REMPLISSAGES = {
    "vert": ((0.78, 0.94, 0.81), (0.0, 0.38, 0.0)),
    "rouge": ((1.0, 0.78, 0.81), (0.61, 0.0, 0.02)),
    "jaune": ((1.0, 0.92, 0.61), (0.61, 0.40, 0.0)),
    "bleu": ((0.80, 0.88, 0.98), (0.05, 0.20, 0.50)),
    "gris": ((0.85, 0.86, 0.88), (0.35, 0.38, 0.42)),
}
BLEU_FILTRE = (0.12, 0.35, 0.80)  # numéros des lignes visibles après un filtre, en bleu comme dans Excel


# --------------------------------------------------------------------------- outils

def ease(t: float) -> float:
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t) if t < 1 else 1.0


def ease_io(t: float) -> float:
    t = min(1.0, max(0.0, t))
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def lerp(a, b, t):
    return [x + (y - x) * t for x, y in zip(a, b)]


def rect16x9(r, pad, img_w, img_h):
    """Agrandit le rectangle r (x0,y0,x1,y1) au format 16:9 avec une marge, dans l'image."""
    x0, y0, x1, y1 = r
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    w, h = x1 - x0, y1 - y0
    if w / h < W / H:
        w2 = h * W / H
        x0 -= (w2 - w) / 2
        x1 = x0 + w2
    else:
        h2 = w * H / W
        y0 -= (h2 - h) / 2
        y1 = y0 + h2
    w, h = x1 - x0, y1 - y0
    if w > img_w or h > img_h:          # plus grand que l'image : on garde le plan large
        return [0, 0, img_w, img_h]
    dx = -x0 if x0 < 0 else (img_w - x1 if x1 > img_w else 0)
    dy = -y0 if y0 < 0 else (img_h - y1 if y1 > img_h else 0)
    return [x0 + dx, y0 + dy, x1 + dx, y1 + dy]


def wav_duration(p: Path) -> float:
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def read_wav(p: Path) -> np.ndarray:
    """Lit un WAV mono/stéréo 16 bits et le rééchantillonne à 48 kHz (mono, float32)."""
    with wave.open(str(p)) as w:
        n, ch, sr, sw = w.getnframes(), w.getnchannels(), w.getframerate(), w.getsampwidth()
        raw = w.readframes(n)
    if sw != 2:
        raise SystemExit(f"{p} : seul le PCM 16 bits est accepté")
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    if sr != AUDIO_RATE:
        t_old = np.arange(len(x)) / sr
        t_new = np.arange(int(len(x) * AUDIO_RATE / sr)) / AUDIO_RATE
        x = np.interp(t_new, t_old, x).astype(np.float32)
    return x


# --------------------------------------------------------------------------- dessin

def set_font(ctx, size, bold=False):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text_w(ctx, s):
    return ctx.text_extents(s).x_advance


def wrap(ctx, s, maxw):
    lines, cur = [], ""
    for word in re.split(r"[ \t\n]+", s.strip()):   # l'espace insécable lie deux mots
        t = (cur + " " + word).strip()
        if text_w(ctx, t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def draw_label(ctx, x, y, text, alpha, size=34, anchor="tl", sub=None):
    """Cartouche : fond bleu nuit, liseré turquoise à gauche, texte blanc. Retourne sa boîte."""
    set_font(ctx, size, bold=True)
    tw = text_w(ctx, text)
    sw = 0
    if sub:
        set_font(ctx, size * 0.62)
        sw = text_w(ctx, sub)
    pw = max(tw, sw) + 44
    ph = size * 1.55 + (size * 0.85 if sub else 0)
    if anchor[1] == "r":
        x -= pw
    elif anchor[1] == "c":
        x -= pw / 2
    if anchor[0] == "b":
        y -= ph
    elif anchor[0] == "m":
        y -= ph / 2
    ctx.save()
    rrect(ctx, x, y, pw, ph, 10)
    ctx.set_source_rgba(*NAVY, 0.94 * alpha)
    ctx.fill()
    rrect(ctx, x, y, 7, ph, 3)
    ctx.set_source_rgba(*TURQ, alpha)
    ctx.fill()
    set_font(ctx, size, bold=True)
    ctx.set_source_rgba(*WHITE, alpha)
    ctx.move_to(x + 24, y + size * 1.12)
    ctx.show_text(text)
    if sub:
        set_font(ctx, size * 0.62)
        ctx.set_source_rgba(0.85, 0.92, 0.95, alpha)
        ctx.move_to(x + 24, y + size * 1.12 + size * 0.95)
        ctx.show_text(sub)
    ctx.restore()
    return (x, y, x + pw, y + ph)


def draw_arrow(ctx, p0, p1, alpha, progress=1.0, color=GOLD):
    x0, y0 = p0
    x1, y1 = p1
    x1 = x0 + (x1 - x0) * progress
    y1 = y0 + (y1 - y0) * progress
    ang = math.atan2(y1 - y0, x1 - x0)
    L = 22
    ctx.save()
    ctx.set_source_rgba(*color, alpha)
    ctx.set_line_width(5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0)
    ctx.line_to(x1 - math.cos(ang) * L * 0.6, y1 - math.sin(ang) * L * 0.6)
    ctx.stroke()
    ctx.move_to(x1, y1)
    ctx.line_to(x1 - L * math.cos(ang - 0.45), y1 - L * math.sin(ang - 0.45))
    ctx.line_to(x1 - L * math.cos(ang + 0.45), y1 - L * math.sin(ang + 0.45))
    ctx.close_path()
    ctx.fill()
    ctx.restore()


def nearest_on_rect(px, py, r):
    x0, y0, x1, y1 = r
    cx, cy = min(max(px, x0), x1), min(max(py, y0), y1)
    if x0 < px < x1 and y0 < py < y1:      # point intérieur : bord le plus proche
        d = {(px, y0): py - y0, (px, y1): y1 - py, (x0, py): px - x0, (x1, py): x1 - px}
        return min(d, key=d.get)
    return cx, cy


def label_box_point_towards(lb, tx, ty):
    """Point de départ de la flèche : milieu du côté du cartouche orienté vers la cible."""
    x0, y0, x1, y1 = lb
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if tx > x1:
        return x1 + 4, cy
    if tx < x0:
        return x0 - 4, cy
    return cx, (y1 + 4 if ty > y1 else y0 - 4)


# --------------------------------------------------------------------------- timeline

@dataclass
class Seg:
    data: dict
    start: float = 0.0
    dur: float = 0.0
    voice_start: float = 0.0
    voice_dur: float = 0.0
    voice_file: Path | None = None
    word_times: dict = field(default_factory=dict)
    phrases: list | None = None


def dessiner_boite(ctx, titre, corps, champs, boutons, bx_, by_, bw_, bh_, lab_w, u):
    """Boîte de dialogue d'Excel dessinée (titre, texte, champs libellé/valeur, boutons) ; u : apparition 0 → 1."""
    ctx.save()
    ctx.translate(bx_ + bw_ / 2, by_ + bh_ / 2)
    ctx.scale(0.9 + 0.1 * u, 0.9 + 0.1 * u)
    ctx.translate(-(bx_ + bw_ / 2), -(by_ + bh_ / 2))
    rrect(ctx, bx_ + 8, by_ + 10, bw_, bh_, 12)
    ctx.set_source_rgba(0, 0, 0, 0.3 * u)
    ctx.fill()
    rrect(ctx, bx_, by_, bw_, bh_, 12)
    ctx.set_source_rgba(1, 1, 1, u)
    ctx.fill()
    ctx.set_source_rgba(0.90, 0.93, 0.96, u)
    ctx.rectangle(bx_, by_ + 12, bw_, 46)
    ctx.fill()
    set_font(ctx, 26, bold=True)
    ctx.set_source_rgba(*NAVY, u)
    ctx.move_to(bx_ + 24, by_ + 45)
    ctx.show_text(titre)
    y = by_ + 70 + 30
    set_font(ctx, 30)
    for l_ in corps:
        ctx.move_to(bx_ + 36, y + 22)
        ctx.show_text(l_)
        y += 44
    for lab, val in champs:
        set_font(ctx, 26)
        ctx.set_source_rgba(0.30, 0.36, 0.44, u)
        ctx.move_to(bx_ + 36, y + 30)
        ctx.show_text(str(lab))
        rrect(ctx, bx_ + 36 + lab_w, y + 4, bw_ - 72 - lab_w, 44, 6)
        ctx.set_source_rgba(0.97, 0.98, 0.99, u)
        ctx.fill_preserve()
        ctx.set_source_rgba(0.6, 0.66, 0.74, u)
        ctx.set_line_width(1.5)
        ctx.stroke()
        set_font(ctx, 26, bold=True)
        ctx.set_source_rgba(*NAVY, u)
        ctx.move_to(bx_ + 52 + lab_w, y + 35)
        ctx.show_text(str(val))
        y += 66
    set_font(ctx, 26, bold=True)
    bx2 = bx_ + bw_ - 30
    for k_, lab in enumerate(reversed(boutons)):
        bwb = max(130, text_w(ctx, lab) + 50)
        bx2 -= bwb
        rrect(ctx, bx2, by_ + bh_ - 74, bwb, 50, 8)
        prim = k_ == len(boutons) - 1
        ctx.set_source_rgba(*((0.06, 0.45, 0.47) if prim else (0.92, 0.94, 0.96)), u)
        ctx.fill()
        ctx.set_source_rgba(*(WHITE if prim else NAVY), u)
        ctx.move_to(bx2 + (bwb - text_w(ctx, lab)) / 2, by_ + bh_ - 40)
        ctx.show_text(lab)
        bx2 -= 16
    ctx.restore()


class Montage:
    def __init__(self, tl_path: Path, voix_dir: Path | None):
        self.tl_path = tl_path
        self.base = tl_path.parent
        self.tl = yaml.safe_load(tl_path.read_text(encoding="utf-8"))
        self.lang = self.tl["langue"]
        self.geo = self.tl.get("geometrie", {})
        self.voix_dir = voix_dir
        self.sources = {}
        for key, rel in self.tl.get("sources", {}).items():
            p = (self.base / rel).resolve()
            self.sources[key] = self._load_image(p)
        self.logo = self._load_image((self.base / self.tl["logo"]).resolve())
        self.segs = [Seg(d) for d in self.tl["sequences"]]
        self._time()

    _buffers: list = []

    @classmethod
    def _load_image(cls, p: Path) -> cairo.ImageSurface:
        from PIL import Image
        im = Image.open(p).convert("RGBA")
        a = np.asarray(im).copy()
        # cairo ARGB32 prémultiplié, ordre BGRA en mémoire
        alpha = a[:, :, 3:4].astype(np.float32) / 255
        rgb = (a[:, :, :3].astype(np.float32) * alpha).astype(np.uint8)
        bgra = np.dstack([rgb[:, :, 2], rgb[:, :, 1], rgb[:, :, 0], a[:, :, 3]]).copy()
        surf = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, im.width, im.height)
        cls._buffers.append(bgra)   # garde le tampon en vie
        return surf

    # ---- durées
    def _index_voix(self):
        if not hasattr(self, "_idx"):
            f = self.voix_dir / "index.json" if self.voix_dir else None
            import json
            self._idx = json.loads(f.read_text(encoding="utf-8")) if f and f.exists() else None
        return self._idx

    def _time(self):
        t = 0.0
        for s in self.segs:
            d = s.data
            txt = d.get("voix", "") or ""
            lead = float(d.get("avant", 0.5 if txt else 0))
            tail = float(d.get("apres", 1.2 if txt else 0))
            wav = None
            s.phrases = None
            idx = self._index_voix()
            if txt and idx is not None:
                # Voix par phrase (index.json) : chaque phrase écrite retrouve son enregistrement.
                parts = [p for p in re.split(r"(?<=[.!?…;:])\s+(?=\S)", re.sub(r"\s+", " ", txt).strip()) if p.strip()]
                if not all(p in idx for p in parts):          # voix Qwen3 découpée selon DEC-044 (. ! ? … seulement)
                    sys.path.insert(0, str(Path(__file__).resolve().parent))
                    from voix_chatterbox import decouper_dec044
                    parts = decouper_dec044(txt)
                if all(p in idx for p in parts):
                    s.phrases, t_new = [], 0.0
                    for k, p in enumerate(parts):
                        if k:
                            t_new += PAUSE_PHRASE.get(parts[k - 1].rstrip()[-1:], 0.4)
                        dd = idx[p]["duree"]
                        s.phrases.append({"texte": p, "fichier": self.voix_dir / idx[p]["fichier"],
                                          "src_debut": 0.0, "src_fin": dd, "debut": t_new, "fin": t_new + dd})
                        t_new += dd
                    wav, vd = "phrases", t_new
                else:
                    manquantes = [p for p in parts if p not in idx]
                    print(f"  {d['id']} : voix absente pour {manquantes[0][:60]!r}…", file=sys.stderr)
            if txt and self.voix_dir and wav is None and idx is None:
                cand = self.voix_dir / f"{d['id']}.wav"
                if cand.exists():
                    wav = cand
            if wav == "phrases":
                pass
            elif isinstance(wav, Path):
                vd = wav_duration(wav)
                js = wav.with_suffix(".json")
                if js.exists():
                    import json
                    s.phrases = json.loads(js.read_text(encoding="utf-8"))["phrases"]
                    t_new = 0.0
                    for k, ph in enumerate(s.phrases):
                        ph["src_debut"], ph["src_fin"] = ph["debut"], ph["fin"]
                        if k:
                            prev = s.phrases[k - 1]
                            gap = ph["src_debut"] - prev["src_fin"]
                            t_new += max(gap, PAUSE_PHRASE.get(prev["texte"].rstrip()[-1:], 0.4))
                        dd = ph["src_fin"] - ph["src_debut"]
                        ph["debut"], ph["fin"] = t_new, t_new + dd
                        t_new += dd
                    vd = t_new
            elif txt:
                vd = len(txt) / DEBIT_ESTIME[self.lang]
            else:
                vd = 0.0
            s.voice_file, s.voice_dur = wav, vd
            s.dur = max(float(d.get("duree_min", 0)), lead + vd + tail) + float(d.get("pause", 0))
            s.start, s.voice_start = t, t + lead
            # repères de mots : proportionnels aux caractères, phrase par phrase quand la voix réelle existe
            if txt:
                spans = ([(ph["texte"], lead + ph["debut"], ph["fin"] - ph["debut"]) for ph in s.phrases]
                         if s.phrases else [(txt, lead, vd)])
                for ptxt, p0, pd in spans:
                    for m in re.finditer(r"\w[\w'’.-]*", ptxt):
                        w = m.group(0).lower().strip(".")
                        s.word_times.setdefault(w, []).append(p0 + pd * m.start() / max(1, len(ptxt)))
            t += s.dur
        self.total = t

    def at(self, s: Seg, spec) -> float:
        """Instant (relatif à la séquence) d'un repère : nombre, 'fin', 'fin-1.5' ou 'mot:Insertion[#2]'."""
        if isinstance(spec, (int, float)):
            return float(spec)
        spec = str(spec)
        m = re.match(r"voix:([\d.]+)$", spec)
        if m:   # fraction de la voix de la séquence
            return (s.voice_start - s.start) + s.voice_dur * float(m.group(1))
        m = re.match(r"fin([+-][\d.]+)?$", spec)
        if m:
            return s.dur + float(m.group(1) or 0)
        m = re.match(r"mot:(.+?)(?:#(\d+))?([+-][\d.]+)?$", spec)
        if m:
            w = m.group(1).strip().lower()
            idx = int(m.group(2) or 1) - 1
            off = float(m.group(3) or 0)
            times = s.word_times.get(w)
            if not times:
                raise SystemExit(f"{s.data['id']} : mot « {w} » absent de la voix")
            return times[min(idx, len(times) - 1)] + off
        raise SystemExit(f"repère inconnu : {spec}")

    def rect(self, spec):
        if isinstance(spec, str):
            if spec not in self.geo:
                raise SystemExit(f"zone inconnue : {spec}")
            return list(self.geo[spec])
        return list(spec)

    # ---- rendu
    def frame(self, idx: int) -> cairo.ImageSurface:
        t = idx / FPS
        seg_i = 0
        for i, s in enumerate(self.segs):
            if s.start <= t < s.start + s.dur:
                seg_i = i
                break
        else:
            seg_i = len(self.segs) - 1
        s = self.segs[seg_i]
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(surf)
        lt = t - s.start
        if s.data.get("zoom_continu"):           # léger zoom continu de la caméra (+1,8 % sur la séquence)
            k = 1 + 0.018 * min(1.0, lt / max(1.0, s.dur))
            inner = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            self.draw_seg(cairo.Context(inner), s, lt)
            ctx.translate(W / 2, H / 2)
            ctx.scale(k, k)
            ctx.translate(-W / 2, -H / 2)
            ctx.set_source_surface(inner, 0, 0)
            ctx.get_source().set_filter(cairo.FILTER_GOOD)
            ctx.paint()
            ctx.identity_matrix()
        else:
            self.draw_seg(ctx, s, lt)
        # coup de pinceau oblique (or et encre) qui découvre la séquence
        if seg_i > 0 and s.data.get("transition") == "pinceau" and lt < 0.7:
            prev = self.segs[seg_i - 1]
            ps = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            self.draw_seg(cairo.Context(ps), prev, prev.dur - 1 / FPS)
            u = ease_io(lt / 0.7)
            xb = -500 + (W + 1000) * u               # bord du pinceau
            ctx.save()
            ctx.move_to(xb, 0)
            ctx.line_to(W + 600, 0)
            ctx.line_to(W + 600, H)
            ctx.line_to(xb - 420, H)
            ctx.close_path()
            ctx.clip()
            ctx.set_source_surface(ps, 0, 0)
            ctx.paint()
            ctx.restore()
            for dx, col, lw in ((-34, GOLD, 26), (0, NAVY, 40)):
                ctx.save()
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.set_source_rgba(*col, 0.95)
                ctx.set_line_width(lw)
                ctx.move_to(xb + dx, -20)
                ctx.line_to(xb + dx - 420, H + 20)
                ctx.stroke()
                ctx.restore()
            return surf
        # fondu enchaîné court avec la séquence précédente
        xf = float(s.data.get("fondu", 0.35))
        if seg_i > 0 and lt < xf:
            prev = self.segs[seg_i - 1]
            ps = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            pc = cairo.Context(ps)
            self.draw_seg(pc, prev, prev.dur - 1 / FPS)
            ctx.set_source_surface(ps, 0, 0)
            ctx.paint_with_alpha(1 - ease(lt / xf))
        return surf

    def draw_seg(self, ctx, s: Seg, lt: float):
        kind = s.data["type"]
        getattr(self, f"draw_{kind}")(ctx, s, lt)

    # ---- fonds
    def bg(self, ctx, lt, grid=True):
        ctx.set_source_rgb(*NAVY)
        ctx.paint()
        if grid:
            ctx.save()
            ctx.set_line_width(1)
            step = 64
            off = (lt * 6) % step
            for x in range(-step, W + step, step):
                ctx.move_to(x + off, 0)
                ctx.line_to(x + off, H)
            for y in range(-step, H + step, step):
                ctx.move_to(0, y + off * 0.5)
                ctx.line_to(W, y + off * 0.5)
            ctx.set_source_rgba(*TURQ, 0.07)
            ctx.stroke()
            ctx.restore()

    def draw_logo(self, ctx, cx, cy, size, alpha=1.0):
        lw = self.logo.get_width()
        sc = size / lw
        ctx.save()
        ctx.translate(cx - size / 2, cy - size / 2)
        ctx.scale(sc, sc)
        ctx.set_source_surface(self.logo, 0, 0)
        ctx.get_source().set_filter(cairo.FILTER_BEST)
        ctx.paint_with_alpha(alpha)
        ctx.restore()

    # ---- séquences
    def draw_titre(self, ctx, s, lt):
        d = s.data
        self.bg(ctx, lt)
        a1 = ease(lt / 0.8)
        sans_logo = getattr(self, "titre_sans_logo", False)    # vidéo longue : gros logo une seule fois (JG, 15/12)
        if not sans_logo:
            self.draw_logo(ctx, 430, 540, 520 * (0.94 + 0.06 * a1), a1)
        a2 = ease((lt - 0.4) / 0.8)
        x = (262 if sans_logo else 800) + 40 * (1 - a2)
        set_font(ctx, 30, bold=True)
        ctx.set_source_rgba(*TURQ, a2)
        ctx.move_to(x, 380)
        ctx.show_text(d["surtitre"])
        set_font(ctx, 84, bold=True)
        ctx.set_source_rgba(*WHITE, a2)
        y = 480
        for line in wrap(ctx, d["titre"], 1400 if sans_logo else 1000):
            ctx.move_to(x, y)
            ctx.show_text(line)
            y += 100
        a3 = ease((lt - 0.9) / 0.6)
        ctx.set_source_rgba(*GOLD, a3)
        ctx.rectangle(x, y - 40, 160 * a3, 6)
        ctx.fill()
        set_font(ctx, 36)
        ctx.set_source_rgba(0.85, 0.92, 0.95, a3)
        ctx.move_to(x, y + 30)
        ctx.show_text(d.get("soustitre", ""))

    def draw_carton(self, ctx, s, lt):
        """Carton texte : exercice « À vous », rappel, etc."""
        d = s.data
        self.bg(ctx, lt)
        a = ease(lt / 0.6)
        gx = CONTENU[0] + 42 if d.get("perso") else 262        # texte à droite de John
        largeur = CONTENU[1] - 40 - gx if d.get("perso") else 1480
        set_font(ctx, 32, bold=True)
        ctx.set_source_rgba(*GOLD, a)
        ctx.move_to(gx, 380)
        ctx.show_text(d.get("surtitre", ""))
        set_font(ctx, 66, bold=True)
        ctx.set_source_rgba(*WHITE, a)
        y = 470
        for line in wrap(ctx, d["texte"], largeur):
            ctx.move_to(gx, y)
            ctx.show_text(line)
            y += 84
        if d.get("detail"):
            set_font(ctx, 38)
            ctx.set_source_rgba(0.85, 0.92, 0.95, ease((lt - 0.5) / 0.6))
            for line in wrap(ctx, d["detail"], largeur):
                y += 10
                ctx.move_to(gx, y + 20)
                ctx.show_text(line)
                y += 52
        # points qui apparaissent un à un, calés sur la voix (Niveau 2, opt-in : « points: [{texte, a}] »)
        if d.get("points"):
            y += 24
            for p in d["points"]:
                t0 = self.at(s, p.get("a", 0.8))
                u = ease((lt - t0) / 0.45)
                set_font(ctx, int(d.get("taille_points", 40)), bold=bool(p.get("gras")))
                lignes = wrap(ctx, p["texte"], largeur - 56)
                if u > 0:
                    col = GOLD if p.get("gras") else TURQ
                    ctx.set_source_rgba(*col, u)
                    rrect(ctx, gx + 4 - 30 * (1 - u), y + 2, 20, 20, 4)
                    ctx.fill()
                    ctx.set_source_rgba(*(WHITE if p.get("gras") else (0.88, 0.94, 0.97)), u)
                    yy = y + 22
                    for line in lignes:
                        ctx.move_to(gx + 50 + 40 * (1 - u), yy)
                        ctx.show_text(line)
                        yy += 52
                y += 52 * len(lignes) + 14
        ctx.set_source_rgba(*TURQ, a)
        ctx.rectangle(gx - 42, 300, 8, y - 260)
        ctx.fill()
        if d.get("compte_a_rebours"):
            rem = max(0, s.dur - lt)
            set_font(ctx, 30)
            ctx.set_source_rgba(*TURQ, a)
            ctx.move_to(gx - 42, min(1060, max(920, y + 80)))    # sous la barre, jamais sur les points
            ctx.show_text(f"{math.ceil(rem)} s")
        self.draw_perso(ctx, s, lt)

    def draw_prise(self, ctx, s, lt):
        """Emplacement réservé à une prise Excel réelle non encore enregistrée."""
        d = s.data
        txt = self.tl["textes"]
        ctx.set_source_rgb(0.06, 0.16, 0.26)
        ctx.paint()
        a = ease(lt / 0.5)
        # cadre pointillé or
        ctx.save()
        ctx.set_dash([18, 12])
        ctx.set_line_width(4)
        ctx.set_source_rgba(*GOLD, 0.9 * a)
        rrect(ctx, 120, 110, W - 240, H - 220, 24)
        ctx.stroke()
        ctx.restore()
        set_font(ctx, 30, bold=True)
        ctx.set_source_rgba(*GOLD, a)
        ctx.move_to(200, 230)
        ctx.show_text(txt["prise_titre"])
        set_font(ctx, 62, bold=True)
        ctx.set_source_rgba(*WHITE, a)
        ctx.move_to(200, 330)
        ctx.show_text(d["prise"])
        set_font(ctx, 42)
        y = 430
        ctx.set_source_rgba(*WHITE, a)
        for line in wrap(ctx, d["action"], W - 420):
            ctx.move_to(200, y)
            ctx.show_text(line)
            y += 56
        if d.get("resultat"):
            y += 24
            set_font(ctx, 32, bold=True)
            ctx.set_source_rgba(*TURQ, a)
            ctx.move_to(200, y)
            ctx.show_text(txt["prise_resultat"])
            y += 50
            set_font(ctx, 38)
            ctx.set_source_rgba(0.85, 0.92, 0.95, a)
            for line in wrap(ctx, d["resultat"], W - 420):
                ctx.move_to(200, y)
                ctx.show_text(line)
                y += 52
        set_font(ctx, 28)
        ctx.set_source_rgba(0.75, 0.82, 0.88, a)
        ctx.move_to(200, H - 160)
        ctx.show_text(txt["prise_note"])

    def draw_fin(self, ctx, s, lt):
        d = s.data
        self.bg(ctx, lt)
        a = ease(lt / 0.8)
        self.draw_logo(ctx, W / 2, 400, 480, a)
        set_font(ctx, 46, bold=True)
        ctx.set_source_rgba(*WHITE, a)
        tw = text_w(ctx, d["texte"])
        ctx.move_to(W / 2 - tw / 2, 735)
        ctx.show_text(d["texte"])
        set_font(ctx, 34)
        ctx.set_source_rgba(*TURQ, a)
        tw = text_w(ctx, d.get("lien", ""))
        ctx.move_to(W / 2 - tw / 2, 795)
        ctx.show_text(d.get("lien", ""))
        set_font(ctx, 22)
        ctx.set_source_rgba(0.75, 0.82, 0.88, a)
        for i, line in enumerate(d.get("mentions", [])):
            tw = text_w(ctx, line)
            ctx.move_to(W / 2 - tw / 2, 990 + i * 32)
            ctx.show_text(line)


    def draw_chapitre(self, ctx, s, lt):
        """Carte de chapitre de la vidéo longue (JG, 15/12/2026 : de vraies transitions entre les leçons) : parcours des
        étapes en haut (faites, en cours, à venir), puis le numéro, le titre et l'objectif ; John à gauche."""
        d = s.data
        self.bg(ctx, lt)
        etapes = d["etapes"]                       # libellés courts des étapes (1 … 7, EX)
        k = int(d["numero"]) - 1                   # étape en cours (indice)
        n = len(etapes)
        x0, x1, yl = CONTENU[0] + 60, CONTENU[1] - 40, 230
        pas = (x1 - x0) / (n - 1)
        a0 = ease(lt / 0.5)
        # grand numéro en filigrane, à droite (« 02 », « EX »)
        num = etapes[k] if not etapes[k].isdigit() else f"{int(etapes[k]):02d}"
        set_font(ctx, 520, bold=True)
        ctx.set_source_rgba(*TURQ, 0.07 * ease((lt - 0.2) / 0.8))
        ctx.move_to(CONTENU[1] - text_w(ctx, num) + 20 + 30 * (1 - ease(lt / 1.2)), 1040)
        ctx.show_text(num)
        # ligne grise, puis partie parcourue en or qui avance jusqu'à l'étape en cours
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_width(6)
        ctx.set_source_rgba(1, 1, 1, 0.16 * a0)
        ctx.move_to(x0, yl)
        ctx.line_to(x1, yl)
        ctx.stroke()
        av = ease((lt - 0.3) / 0.9)
        xa = x0 + pas * max(0.0, k - 1 + av) if k > 0 else x0
        if k > 0:
            ctx.set_source_rgba(*GOLD, a0)
            ctx.move_to(x0, yl)
            ctx.line_to(xa, yl)
            ctx.stroke()
        for i, lab in enumerate(etapes):
            x = x0 + pas * i
            fait = i < k
            en_cours = i == k
            r = 30
            if en_cours:
                arr = ease((lt - 1.0) / 0.4)
                r = 30 + 10 * arr + 3 * math.sin(lt * 3.0) * arr
                ctx.set_source_rgba(*TURQ, 0.22 * arr)
                ctx.arc(x, yl, r + 14, 0, 2 * math.pi)
                ctx.fill()
                col, txt_col = (TURQ, NAVY) if arr > 0.5 else ((0.18, 0.27, 0.36), (0.7, 0.78, 0.85))
            elif fait:
                col, txt_col = GOLD, NAVY
            else:
                col, txt_col = (0.18, 0.27, 0.36), (0.7, 0.78, 0.85)
            ctx.set_source_rgba(*col, a0)
            ctx.arc(x, yl, r, 0, 2 * math.pi)
            ctx.fill()
            if fait and not en_cours:              # coche des étapes faites
                ctx.set_source_rgba(*NAVY, a0)
                ctx.set_line_width(5)
                ctx.move_to(x - 11, yl + 1)
                ctx.line_to(x - 3, yl + 9)
                ctx.line_to(x + 12, yl - 8)
                ctx.stroke()
            else:
                set_font(ctx, 26 if len(lab) < 2 else 21, bold=True)
                ctx.set_source_rgba(*txt_col, a0)
                ctx.move_to(x - text_w(ctx, lab) / 2, yl + 8)
                ctx.show_text(lab)
        # numéro, titre, objectif
        gx = CONTENU[0] + 42
        a1 = ease((lt - 0.5) / 0.6)
        set_font(ctx, 34, bold=True)
        ctx.set_source_rgba(*GOLD, a1)
        ctx.move_to(gx + 30 * (1 - a1), 440)
        ctx.show_text(d.get("surtitre", ""))
        a2 = ease((lt - 0.8) / 0.6)
        set_font(ctx, 76, bold=True)
        ctx.set_source_rgba(*WHITE, a2)
        y = 540
        for line in wrap(ctx, d["titre"], CONTENU[1] - 40 - gx):
            ctx.move_to(gx + 40 * (1 - a2), y)
            ctx.show_text(line)
            y += 90
        a3 = ease((lt - 1.3) / 0.6)
        ctx.set_source_rgba(*GOLD, a3)
        ctx.rectangle(gx, y - 50, 180 * a3, 7)
        ctx.fill()
        if d.get("detail"):
            set_font(ctx, 38)
            ctx.set_source_rgba(0.85, 0.92, 0.95, a3)
            for line in wrap(ctx, d["detail"], CONTENU[1] - 40 - gx):
                ctx.move_to(gx, y + 20)
                ctx.show_text(line)
                y += 52
        self.draw_perso(ctx, s, lt)

    # ---- personnage, bulle, bandeau, tampon, carte résultat (parties nouvelles)
    def _sprite(self, nom):
        if not hasattr(self, "_sprites"):
            self._sprites = {}
        if nom not in self._sprites:
            dossier = (self.base / self.tl.get("personnages", "../personnages")).resolve()
            self._sprites[nom] = self._load_image(dossier / f"{nom}.png")
        return self._sprites[nom]

    def draw_perso(self, ctx, s, lt):
        """Personnage en buste, posé sur le bord bas, à droite ; il change d'attitude aux repères donnés."""
        p = s.data.get("perso")
        if not p:
            return
        nom = p["image"]
        for ch in p.get("poses", []):
            if lt >= self.at(s, ch["a"]):
                nom = ch["image"]
        img = self._sprite(nom)
        h = float(p.get("hauteur", 440))
        sc = h / img.get_height()
        w = img.get_width() * sc
        x = PERSO_ZONE[0]
        a = ease((lt - 0.15) / 0.5)
        dy = 40 * (1 - a) + 4 * math.sin(lt * 2.2)        # entrée par le bas, puis respiration légère
        ctx.save()
        ctx.translate(x, H - h + dy)
        ctx.scale(sc, sc)
        ctx.set_source_surface(img, 0, 0)
        ctx.get_source().set_filter(cairo.FILTER_BEST)
        ctx.paint_with_alpha(a)
        ctx.restore()
        b = p.get("bulle")
        if b:
            t0 = self.at(s, p.get("a_bulle", 0.6))
            t1 = self.at(s, p.get("fin_bulle", "fin"))
            if t0 <= lt <= t1:
                self.draw_bulle(ctx, x + w * 0.45, H - h - 10, b, lt - t0, min(1.0, (t1 - lt) / 0.25))

    def draw_bulle(self, ctx, cx, bas, texte, t, alpha=1.0):
        """Bulle blanche à rebond ; sa pointe vise le haut du personnage."""
        set_font(ctx, 34, bold=True)
        lignes = wrap(ctx, texte, 330)
        if len(lignes) > 1 and len(lignes[-1]) <= 2:          # jamais un « ! » ou un « ? » seul sur sa ligne
            fin = lignes.pop()
            lignes[-1] += "\u00a0" + fin
        tw = max(text_w(ctx, l) for l in lignes)
        bw, bh = tw + 56, 46 * len(lignes) + 34
        k = 1.0 + 0.18 * math.sin(min(1.0, t / 0.35) * math.pi) if t < 0.35 else 1.0
        a = min(1.0, t / 0.12) * alpha
        x0 = min(max(cx - bw / 2, 40), W - bw - 30)
        y0 = bas - bh - 40
        ctx.save()
        ctx.translate(cx, bas)
        ctx.scale(k, k)
        ctx.translate(-cx, -bas)
        rrect(ctx, x0, y0, bw, bh, 26)
        ctx.move_to(cx - 18, y0 + bh - 2)
        ctx.line_to(cx + 4, bas - 2)
        ctx.line_to(cx + 22, y0 + bh - 2)
        ctx.close_path()
        ctx.set_source_rgba(*WHITE, a)
        ctx.fill_preserve()
        ctx.set_source_rgba(*NAVY, a)
        ctx.set_line_width(4)
        ctx.stroke()
        rrect(ctx, x0 + 2, y0 + bh - 6, bw - 4, 6, 3)      # efface le trait sous la pointe
        ctx.set_source_rgba(*WHITE, a)
        ctx.fill()
        set_font(ctx, 34, bold=True)
        ctx.set_source_rgba(*NAVY, a)
        for i, l in enumerate(lignes):
            ctx.move_to(x0 + (bw - text_w(ctx, l)) / 2, y0 + 50 + i * 46)
            ctx.show_text(l)
        ctx.restore()

    def draw_bandeau(self, ctx, texte, etiquette, couleur, lt):
        """Bandeau du haut : étiquette colorée (EXERCICE 5 · TYPE EXAMEN…), puis le titre."""
        col = {"or": GOLD, "orange": ORANGE, "turquoise": TURQ}.get(couleur, GOLD)
        a = ease(lt / 0.4)
        ctx.save()
        ctx.rectangle(0, 0, W * a, 92)
        ctx.set_source_rgba(0.03, 0.10, 0.18, 1)
        ctx.fill()
        ctx.rectangle(0, 88, W * a, 4)
        ctx.set_source_rgba(*col, 1)
        ctx.fill()
        set_font(ctx, 30, bold=True)
        ew = text_w(ctx, etiquette) + 44
        rrect(ctx, 70, 22, ew, 50, 10)
        ctx.set_source_rgba(*col, a)
        ctx.fill()
        ctx.set_source_rgba(*NAVY, a)
        ctx.move_to(92, 58)
        ctx.show_text(etiquette)
        set_font(ctx, 36, bold=True)
        ctx.set_source_rgba(*WHITE, a)
        ctx.move_to(70 + ew + 28, 60)
        ctx.show_text(texte)
        ctx.restore()

    def draw_tampon(self, ctx, cx, cy, texte, t, petit=False):
        """Tampon orange « FAUX ! » : grossit puis se pose, légèrement penché."""
        if t < 0:
            return
        k = 1.0 + 0.9 * (1 - ease(t / 0.25))
        a = min(1.0, t / 0.1)
        ctx.save()
        ctx.translate(cx, cy)
        ctx.rotate(-0.21)
        ctx.scale(k * (0.62 if petit else 1.0), k * (0.62 if petit else 1.0))
        set_font(ctx, 64, bold=True)
        tw = text_w(ctx, texte)
        rrect(ctx, -tw / 2 - 30, -56, tw + 60, 92, 12)
        ctx.set_source_rgba(1, 1, 1, 0.92 * a)
        ctx.fill_preserve()
        ctx.set_source_rgba(*ORANGE, a)
        ctx.set_line_width(7)
        ctx.stroke()
        ctx.move_to(-tw / 2, 12)
        ctx.show_text(texte)
        ctx.restore()

    def draw_carte(self, ctx, cx, y, texte, t):
        """Carte jaune du résultat final : tampon et léger rebond."""
        if t < 0:
            return
        k = 1.0 + 0.25 * (1 - ease(t / 0.3))
        a = min(1.0, t / 0.12)
        set_font(ctx, 40, bold=True)
        tw = text_w(ctx, texte)
        ctx.save()
        ctx.translate(cx, y + 34)
        ctx.scale(k, k)
        rrect(ctx, -tw / 2 - 34, -36, tw + 68, 76, 14)
        ctx.set_source_rgba(*GOLD, a)
        ctx.fill_preserve()
        ctx.set_source_rgba(*NAVY, a)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.move_to(-tw / 2, 14)
        ctx.show_text(texte)
        ctx.restore()

    # ---- schéma animé (gestes non capturés) : grille stylisée Actu-Basics, jamais une fausse interface Excel
    @staticmethod
    def _ref(ref):
        m = re.fullmatch(r"([A-Z]+)(\d+)", ref)
        col = 0
        for ch in m.group(1):
            col = col * 26 + ord(ch) - 64
        return col - 1, int(m.group(2)) - 1

    def _etats(self, s):
        """États du schéma avec leur instant de départ (relatif à la séquence)."""
        etats = s.data["etats"]
        return [(0.0, etats[0])] + [(self.at(s, e["a"]), e) for e in etats[1:]]

    def draw_schema(self, ctx, s, lt):
        d = s.data
        txt = self.tl["textes"]
        self.bg(ctx, lt, grid=False)
        ncol, nrow = int(d.get("colonnes", 6)), int(d.get("lignes", 6))
        cw, ch = float(d.get("largeur_cellule", 170)), float(d.get("hauteur_cellule", 62))
        hw, hh = 64, 46
        if d.get("perso"):                                   # la grille reste à gauche du personnage
            cw = min(cw, ((CONTENU[1] - CONTENU[0]) - hw) / ncol)
        gw, gh = hw + ncol * cw, hh + nrow * ch
        etats_t = self._etats(s)
        # états successifs (chaque état complète le précédent)
        cur, prev, t_cur = etats_t[0][1], None, 0.0
        for te, e in etats_t[1:]:
            if lt >= te:
                prev, cur, t_cur = cur, {**cur, **e}, te
        k = ease((lt - t_cur) / 0.5) if prev else 1.0
        a_in = ease(lt / 0.5)
        calculs = [(te, e["calcul"]) for te, e in etats_t if e.get("calcul")]
        resultats = [(te, e["resultat"]) for te, e in etats_t if e.get("resultat")]
        sous = (64 if any(e.get("note") for _, e in etats_t) else 0) + 58 * len(calculs) + (96 if resultats else 0)
        cx = sum(CONTENU) / 2 if d.get("perso") else W / 2
        x0 = cx - gw / 2
        if d.get("bandeau"):
            y0 = 330 + max(0.0, (700 - gh - sous) / 2)
        else:
            y0 = 350 + max(0, (600 - gh) / 2)
        # en-tête : bandeau (parties nouvelles) ou titre simple ; l'étiquette « Schéma » reste toujours visible
        if d.get("bandeau"):
            b = d["bandeau"]
            self.draw_bandeau(ctx, b.get("titre", ""), b["etiquette"], b.get("couleur", "or"), lt)
            set_font(ctx, 24, bold=True)
            ctx.set_source_rgba(*GOLD, a_in)
            ctx.move_to(200, 140)
            ctx.show_text(txt.get("schema", "SCHÉMA"))
        else:
            set_font(ctx, 26, bold=True)
            ctx.set_source_rgba(*GOLD, a_in)
            ctx.move_to(90, 100)
            ctx.show_text(txt.get("schema", "SCHÉMA"))
            if d.get("titre"):
                set_font(ctx, 44, bold=True)
                ctx.set_source_rgba(*WHITE, a_in)
                ctx.move_to(90, 160)
                ctx.show_text(d["titre"])
        # formule affichée : tapée caractère par caractère si l'état le demande
        formule = cur.get("formule", "") or ""
        if cur.get("taper") and prev is not None:
            n = int(len(formule) * min(1.0, (lt - t_cur) / max(0.6, 0.07 * len(formule))))
            formule_vue = formule[:n]
            curseur = (lt * 2) % 1 < 0.6
        else:
            formule_vue, curseur = formule, False
        refs = []
        if formule_vue.startswith("="):
            for m in re.finditer(REF_PLAGE, formule_vue):     # une plage B2:B6 = un seul cadre (Niveau 2)
                r = m.group(0).replace("$", "")
                if r not in refs:
                    refs.append(r)
        couleur_ref = {r: COULEURS_REF[i % len(COULEURS_REF)] for i, r in enumerate(refs)}

        def pill(x, y, w, label, value, hl, colore=False, plein=None):
            ctx.save()
            # Niveau 4 : une formule longue allonge la barre jusqu'au bord de l'image, puis réduit sa police
            taille = 36
            if plein:
                set_font(ctx, 36, bold=True)
                besoin = text_w(ctx, plein) + 50
                w = max(w, min(besoin, W - 40 - x))
                if besoin > w:
                    taille = max(20, int(36 * (w - 50) / (besoin - 50)))
            rrect(ctx, x, y, w, 70, 12)
            ctx.set_source_rgba(1, 1, 1, 0.08 * a_in)
            ctx.fill_preserve()
            ctx.set_source_rgba(*(TURQ if hl else (0.5, 0.6, 0.7)), a_in)
            ctx.set_line_width(3 if hl else 1.5)
            ctx.stroke()
            set_font(ctx, 22)
            ctx.set_source_rgba(0.75, 0.85, 0.9, a_in)
            ctx.move_to(x + 18, y - 12)
            ctx.show_text(label)
            set_font(ctx, taille, bold=True)
            xx = x + 20
            # références en couleur dans la barre de formule, comme Excel pendant la saisie
            morceaux = re.split(f"({REF_PLAGE})", value or "") if colore else [value or ""]
            for mo in morceaux:
                m = re.fullmatch(REF_PLAGE, mo) if colore else None
                c = couleur_ref.get(mo.replace("$", "")) if m else None
                if c:
                    c = tuple(min(1.0, v + 0.25) for v in c)
                ctx.set_source_rgba(*(c or WHITE), a_in)
                ctx.move_to(xx, y + 35 + taille // 3)
                ctx.show_text(mo)
                xx += text_w(ctx, mo)
            if curseur:
                ctx.set_source_rgba(*WHITE, a_in)
                ctx.rectangle(xx + 3, y + 16, 3, 40)
                ctx.fill()
            ctx.restore()
        if d.get("zone_nom", True):
            pill(x0, 215, 230, txt.get("zone_nom", "Zone de nom"), cur.get("zone_nom", ""), cur.get("hl") == "zone_nom")
        if d.get("barre_formule", True):
            pill(x0 + 260, 215, gw - 260, txt.get("barre_formule", "Barre de formule"), formule_vue,
                 cur.get("hl") == "formule", colore=bool(d.get("bandeau")), plein=formule)
        # grille
        ctx.save()
        rrect(ctx, x0, y0, gw, gh, 10)
        ctx.set_source_rgba(0.96, 0.97, 0.98, a_in)
        ctx.fill()
        ctx.set_source_rgba(*NAVY, 0.10 * a_in)
        ctx.rectangle(x0, y0, gw, hh)
        ctx.rectangle(x0, y0 + hh, hw, gh - hh)
        ctx.fill()
        ctx.set_line_width(1)
        ctx.set_source_rgba(0.55, 0.62, 0.7, a_in)
        for i in range(ncol + 1):
            ctx.move_to(x0 + hw + i * cw, y0)
            ctx.line_to(x0 + hw + i * cw, y0 + gh)
        for j in range(nrow + 1):
            ctx.move_to(x0, y0 + hh + j * ch)
            ctx.line_to(x0 + gw, y0 + hh + j * ch)
        ctx.stroke()
        c0 = int(d.get("premiere_colonne", 0))
        r0 = int(d.get("premiere_ligne", 0))
        # Niveau 3 (opt-in) : « lignes_affichees: [1, 3, 5] » = lignes visibles après un filtre (numéros en bleu)
        rangs = [int(x) for x in (cur.get("lignes_affichees") or range(r0 + 1, r0 + nrow + 1))]
        filtre_bleu = bool(cur.get("lignes_affichees")) and bool(cur.get("filtre_actif"))
        sel = cur.get("selection")
        sel_cols = sel_rows = ()
        if sel:
            a_, b_ = sel.split(":") if ":" in sel else (sel, sel)
            ca, ra = self._ref(a_)
            cb, rb = self._ref(b_)
            sel_cols, sel_rows = range(ca, cb + 1), range(ra, rb + 1)
        set_font(ctx, 26, bold=True)
        for i in range(ncol):
            L = chr(65 + c0 + i)
            hl = (c0 + i) in sel_cols or cur.get("colonne") == L
            ctx.set_source_rgba(*(TURQ if hl else NAVY), a_in)
            e = ctx.text_extents(L)
            ctx.move_to(x0 + hw + i * cw + cw / 2 - e.x_advance / 2, y0 + 32)
            ctx.show_text(L)
        for j in range(min(nrow, len(rangs))):
            N = str(rangs[j])
            hl = (rangs[j] - 1) in sel_rows or str(cur.get("ligne")) == N
            ctx.set_source_rgba(*(TURQ if hl else (BLEU_FILTRE if filtre_bleu and j else NAVY)), a_in)
            e = ctx.text_extents(N)
            ctx.move_to(x0 + hw / 2 - e.x_advance / 2, y0 + hh + j * ch + ch / 2 + 9)
            ctx.show_text(N)

        def cell_rect(ref):
            c, r = self._ref(ref)
            j = rangs.index(r + 1) if (r + 1) in rangs else r - r0
            return x0 + hw + (c - c0) * cw, y0 + hh + j * ch

        def dans_grille(ref):
            c, r = self._ref(ref)
            return 0 <= c - c0 < ncol and (r + 1) in rangs[:nrow]

        def cellules(plage):
            a_, b_ = plage.split(":") if ":" in plage else (plage, plage)
            ca, ra = self._ref(a_)
            cb, rb = self._ref(b_)
            for r in range(ra, rb + 1):
                for c in range(ca, cb + 1):
                    nom = ""
                    k_ = c + 1
                    while k_:
                        k_, m_ = divmod(k_ - 1, 26)
                        nom = chr(65 + m_) + nom
                    yield f"{nom}{r + 1}"

        # Niveau 3 (opt-in) : tableau structuré (« tableau: {plage, nom} »), en-tête foncé et lignes à bandes
        # Niveau 4 : plusieurs tableaux côte à côte (« tableau: [{plage, nom}, {plage, nom}] »)
        tabs = cur.get("tableau") or []
        if isinstance(tabs, dict):
            tabs = [tabs]
        entete_tab = set()
        for tab in tabs:
            ta, tb = tab["plage"].split(":")
            ca_, ra_ = self._ref(ta)
            cb_, rb_ = self._ref(tb)
            for ref in cellules(tab["plage"]):
                if not dans_grille(ref):
                    continue
                c, r = self._ref(ref)
                x, y = cell_rect(ref)
                if r == ra_:
                    entete_tab.add(ref)
                    ctx.set_source_rgba(0.06, 0.45, 0.47, a_in)
                elif tab.get("total") and r == rb_:
                    ctx.set_source_rgba(0.80, 0.93, 0.92, a_in)
                elif (r - ra_) % 2 == 0:
                    ctx.set_source_rgba(0.86, 0.95, 0.94, a_in)
                else:
                    continue
                ctx.rectangle(x + 0.5, y + 0.5, cw - 1, ch - 1)
                ctx.fill()
            if tab.get("nom"):
                xa, ya = cell_rect(ta)
                set_font(ctx, 24, bold=True)
                ctx.set_source_rgba(*TURQ, a_in)
                ctx.move_to(xa, y0 - 14)
                ctx.show_text(f"{txt.get('tableau', 'Tableau')} : {tab['nom']}")
        # Niveau 3 (opt-in) : remplissages de mise en forme conditionnelle (« remplissages: {B2: vert, C2:C6: rouge} »)
        couleur_texte = {}
        rempl = cur.get("remplissages") or {}
        anc_rempl = (prev or {}).get("remplissages") or {}
        for plage, nom_c in rempl.items():
            if nom_c not in REMPLISSAGES:
                continue
            fond, encre = REMPLISSAGES[nom_c]
            u = ease((lt - t_cur) / 0.5) if prev is not None and anc_rempl.get(plage) != nom_c else 1.0
            for ref in cellules(plage):
                if dans_grille(ref):
                    x, y = cell_rect(ref)
                    ctx.set_source_rgba(*fond, u * a_in)
                    ctx.rectangle(x + 0.5, y + 0.5, cw - 1, ch - 1)
                    ctx.fill()
                    couleur_texte[ref] = encre

        # bandes colonne / ligne
        if cur.get("colonne"):
            ci = ord(cur["colonne"]) - 65 - c0
            ctx.set_source_rgba(*TURQ, 0.16 * a_in)
            ctx.rectangle(x0 + hw + ci * cw, y0, cw, gh)
            ctx.fill()
        if cur.get("ligne"):
            rj = int(cur["ligne"]) - 1 - r0
            ctx.set_source_rgba(*TURQ, 0.16 * a_in)
            ctx.rectangle(x0, y0 + hh + rj * ch, gw, ch)
            ctx.fill()
        if sel and ":" in sel:
            xa, ya = cell_rect(sel.split(":")[0])
            xb, yb = cell_rect(sel.split(":")[1])
            ctx.set_source_rgba(*TURQ, 0.22 * a_in)
            ctx.rectangle(xa, ya, xb + cw - xa, yb + ch - ya)
            ctx.fill()
        # cellules dont la valeur vient de changer : éclair doré
        vals = {k_: v_ for k_, v_ in (cur.get("valeurs") or {}).items() if v_ is not None}   # null = cellule vide
        anciennes = (prev or {}).get("valeurs") or {}
        if prev is not None and lt - t_cur < 0.8:
            for ref, v in vals.items():
                if anciennes.get(ref) != v and dans_grille(ref):
                    x, y = cell_rect(ref)
                    ctx.set_source_rgba(*GOLD, 0.55 * (1 - (lt - t_cur) / 0.8) * a_in)
                    ctx.rectangle(x, y, cw, ch)
                    ctx.fill()
        # valeurs
        set_font(ctx, 30)
        for ref, v in vals.items():
            if not dans_grille(ref):
                continue
            x, y = cell_rect(ref)
            set_font(ctx, 30, bold=ref in entete_tab)
            ctx.set_source_rgba(*(WHITE if ref in entete_tab else couleur_texte.get(ref, NAVY)), a_in)
            vs = str(v)
            e = ctx.text_extents(vs)
            if e.x_advance > cw - 22:              # Niveau 4 : un texte trop long rétrécit pour rester dans sa cellule
                set_font(ctx, max(18, int(30 * (cw - 22) / e.x_advance)), bold=ref in entete_tab)
                e = ctx.text_extents(vs)
            num = bool(re.fullmatch(r"[-\d.,  %€]+", vs))
            ctx.move_to(x + (cw - e.x_advance - 14 if num else 14), y + ch / 2 + 11)
            ctx.show_text(vs)
        # cellules citées par la formule : cadres de couleur, comme Excel
        for r, col in couleur_ref.items():
            r1, r2 = r.split(":") if ":" in r else (r, r)
            if dans_grille(r1) and dans_grille(r2):
                x, y = cell_rect(r1)
                x2, y2 = cell_rect(r2)
                ctx.set_source_rgba(*col, a_in)
                ctx.set_line_width(4)
                ctx.rectangle(x + 2, y + 2, x2 + cw - x - 4, y2 + ch - y - 4)
                ctx.stroke()
        # recopie vers le bas : la sélection s'étire avec la poignée de recopie
        rec = cur.get("recopie")
        if rec and ":" in rec:
            xa, ya = cell_rect(rec.split(":")[0])
            xb, yb = cell_rect(rec.split(":")[1])
            u = ease_io(min(1.0, (lt - t_cur) / 1.0))
            yb2 = ya + (yb - ya) * u
            ctx.set_source_rgba(*TURQ, a_in)
            ctx.set_line_width(4)
            ctx.set_dash([12, 8], -lt * 40)
            ctx.rectangle(xa, ya, xb + cw - xa, yb2 + ch - ya)
            ctx.stroke()
            ctx.set_dash([])
            hx, hy = xb + cw, yb2 + ch
            ctx.rectangle(hx - 7, hy - 7, 14, 14)
            ctx.fill()
            ctx.set_source_rgba(*NAVY, a_in)                # curseur « + » de recopie
            ctx.set_line_width(5)
            ctx.move_to(hx + 14, hy + 28)
            ctx.line_to(hx + 46, hy + 28)
            ctx.move_to(hx + 30, hy + 12)
            ctx.line_to(hx + 30, hy + 44)
            ctx.stroke()
        # cellule active (se déplace entre deux états)
        act = cur.get("actif")
        if act:
            x, y = cell_rect(act)
            if prev and prev.get("actif") and prev.get("actif") != act:
                px, py = cell_rect(prev["actif"])
                x, y = px + (x - px) * ease_io(k), py + (y - py) * ease_io(k)
            ctx.set_source_rgba(*TURQ, a_in)
            ctx.set_line_width(5)
            rrect(ctx, x - 2, y - 2, cw + 4, ch + 4, 6)
            ctx.stroke()
        if sel and ":" in sel:
            xa, ya = cell_rect(sel.split(":")[0])
            xb, yb = cell_rect(sel.split(":")[1])
            ctx.set_source_rgba(*TURQ, a_in)
            ctx.set_line_width(4)
            rrect(ctx, xa - 2, ya - 2, xb + cw - xa + 4, yb + ch - ya + 4, 6)
            ctx.stroke()
        # Niveau 3 (opt-in) : boutons de filtre de la ligne d'en-tête (« filtre: true », « filtre_actif: [B] »)
        if cur.get("filtre"):
            actifs = set(cur.get("filtre_actif") or [])
            ligne_t = str(cur.get("ligne_entete", rangs[0]))
            for i in range(ncol):
                L = chr(65 + c0 + i)
                ref = f"{L}{ligne_t}"
                if not dans_grille(ref):
                    continue
                x, y = cell_rect(ref)
                bx, by, bs = x + cw - 34, y + (ch - 28) / 2, 28
                rrect(ctx, bx, by, bs, bs, 4)
                ctx.set_source_rgba(1, 1, 1, a_in)
                ctx.fill_preserve()
                ctx.set_source_rgba(0.45, 0.5, 0.58, a_in)
                ctx.set_line_width(1.5)
                ctx.stroke()
                ctx.set_source_rgba(*(BLEU_FILTRE if L in actifs else NAVY), a_in)
                if L in actifs:                      # entonnoir : le filtre est appliqué à cette colonne
                    ctx.move_to(bx + 6, by + 7)
                    ctx.line_to(bx + 22, by + 7)
                    ctx.line_to(bx + 16, by + 15)
                    ctx.line_to(bx + 16, by + 22)
                    ctx.line_to(bx + 12, by + 24)
                    ctx.line_to(bx + 12, by + 15)
                    ctx.close_path()
                else:
                    ctx.move_to(bx + 8, by + 11)
                    ctx.line_to(bx + 20, by + 11)
                    ctx.line_to(bx + 14, by + 18)
                    ctx.close_path()
                ctx.fill()
        # Niveau 3 (opt-in) : liste déroulante d'une cellule (« deroulant: {cellule, choix, ouvert, choisi} »)
        dr = cur.get("deroulant")
        if dr and dans_grille(dr["cellule"]):
            x, y = cell_rect(dr["cellule"])
            bx, by = x + cw - 38, y + (ch - 34) / 2
            rrect(ctx, bx, by, 34, 34, 4)
            ctx.set_source_rgba(1, 1, 1, a_in)
            ctx.fill_preserve()
            ctx.set_source_rgba(0.45, 0.5, 0.58, a_in)
            ctx.set_line_width(1.5)
            ctx.stroke()
            ctx.set_source_rgba(*NAVY, a_in)
            ctx.move_to(bx + 10, by + 13)
            ctx.line_to(bx + 24, by + 13)
            ctx.line_to(bx + 17, by + 22)
            ctx.close_path()
            ctx.fill()
            if dr.get("ouvert"):
                u = ease((lt - t_cur) / 0.3) if prev is not None and not (prev.get("deroulant") or {}).get("ouvert") else 1.0
                choix = dr.get("choix", [])
                lh = 48
                ctx.save()
                rrect(ctx, x, y + ch + 2, cw + 38, lh * len(choix) * u + 8, 6)
                ctx.clip_preserve()
                ctx.set_source_rgba(1, 1, 1, a_in)
                ctx.fill_preserve()
                ctx.set_source_rgba(*TURQ, a_in)
                ctx.set_line_width(2.5)
                ctx.stroke()
                set_font(ctx, 28)
                for i_, c_ in enumerate(choix):
                    yy = y + ch + 6 + i_ * lh
                    if dr.get("choisi") == i_:
                        ctx.set_source_rgba(*TURQ, 0.30 * a_in)
                        ctx.rectangle(x + 4, yy, cw + 30, lh)
                        ctx.fill()
                    ctx.set_source_rgba(*NAVY, a_in)
                    ctx.move_to(x + 16, yy + 34)
                    ctx.show_text(str(c_))
                ctx.restore()
        ctx.restore()
        # Niveau 3 (opt-in) : message d'erreur de la validation des données (« alerte: {titre, texte} »)
        al = cur.get("alerte")
        if al:
            u = ease((lt - t_cur) / 0.3) if prev is not None and not prev.get("alerte") else 1.0
            set_font(ctx, 30)
            lignes_al = wrap(ctx, al["texte"], 640)
            bw_, bh_ = 760, 150 + 42 * len(lignes_al)
            bx_ = (cx if d.get("perso") else W / 2) - bw_ / 2
            by_ = y0 + gh / 2 - bh_ / 2
            ctx.save()
            ctx.translate(bx_ + bw_ / 2, by_ + bh_ / 2)
            ctx.scale(0.9 + 0.1 * u, 0.9 + 0.1 * u)
            ctx.translate(-(bx_ + bw_ / 2), -(by_ + bh_ / 2))
            rrect(ctx, bx_ + 8, by_ + 10, bw_, bh_, 12)
            ctx.set_source_rgba(0, 0, 0, 0.25 * u)
            ctx.fill()
            rrect(ctx, bx_, by_, bw_, bh_, 12)
            ctx.set_source_rgba(1, 1, 1, u)
            ctx.fill_preserve()
            ctx.set_source_rgba(0.75, 0.15, 0.15, u)
            ctx.set_line_width(3)
            ctx.stroke()
            ctx.arc(bx_ + 62, by_ + 70, 30, 0, 2 * math.pi)
            ctx.set_source_rgba(0.80, 0.16, 0.16, u)
            ctx.fill()
            ctx.set_source_rgba(1, 1, 1, u)
            ctx.set_line_width(6)
            ctx.move_to(bx_ + 50, by_ + 58)
            ctx.line_to(bx_ + 74, by_ + 82)
            ctx.move_to(bx_ + 74, by_ + 58)
            ctx.line_to(bx_ + 50, by_ + 82)
            ctx.stroke()
            set_font(ctx, 32, bold=True)
            ctx.set_source_rgba(*NAVY, u)
            ctx.move_to(bx_ + 116, by_ + 82)
            ctx.show_text(al.get("titre", ""))
            set_font(ctx, 30)
            for i_, l_ in enumerate(lignes_al):
                ctx.move_to(bx_ + 116, by_ + 132 + 42 * i_)
                ctx.show_text(l_)
            ctx.restore()
        # Niveau 8 (opt-in) : boîte de dialogue (« boite: {titre, champs, boutons} »), ex. le Gestionnaire de noms
        bo = cur.get("boite")
        if bo:
            u = ease((lt - t_cur) / 0.3) if prev is None or prev.get("boite") != bo else 1.0
            champs = bo.get("champs", [])
            corps = []
            if bo.get("texte"):
                set_font(ctx, 30)
                corps = wrap(ctx, bo["texte"], 640)
            set_font(ctx, 26)
            lab_w = max([text_w(ctx, str(l_)) for l_, _ in champs] + [200]) + 60
            set_font(ctx, 26, bold=True)
            val_w = max([text_w(ctx, str(v_)) for _, v_ in champs] + [200]) + 60
            bw_ = max(760, 36 + lab_w + val_w + 36)
            bh_ = 70 + 30 + 44 * len(corps) + 66 * len(champs) + 90
            bx_ = min(max((cx if d.get("perso") else W / 2) - bw_ / 2, 30), W - bw_ - 30)
            by_ = y0 + gh / 2 - bh_ / 2
            dessiner_boite(ctx, bo.get("titre", ""), corps, champs, bo.get("boutons", ["OK", "Annuler"]),
                           bx_, by_, bw_, bh_, lab_w, u)
        # sous la grille : la note de l'état, puis les lignes de calcul et la carte du résultat
        y = y0 + gh + 30
        if cur.get("note"):
            lb_a = ease((lt - t_cur) / 0.4) if prev else a_in
            taille = 32 if d.get("bandeau") else 34
            set_font(ctx, taille, bold=True)
            dispo = (CONTENU[1] - CONTENU[0]) - 64 if d.get("perso") else W - 200
            if d.get("perso") and cur.get("faux"):           # place pour le tampon à droite de la note
                dispo -= 300
            if text_w(ctx, cur["note"]) > dispo:              # note longue : police réduite pour rester lisible
                taille = taille * dispo / text_w(ctx, cur["note"])
            draw_label(ctx, cx, y, cur["note"], lb_a, size=taille, anchor="tc")
            set_font(ctx, taille, bold=True)
            note_g = cx - (text_w(ctx, cur["note"]) + 44) / 2
        if d.get("bandeau") and any(e.get("note") for _, e in etats_t):
            y += 64
        for te, c in calculs:
            if lt >= te:
                u = ease((lt - te) / 0.35)
                set_font(ctx, 36, bold=True)
                tw = text_w(ctx, c)
                ctx.set_source_rgba(*WHITE, u)
                ctx.move_to(cx - tw / 2 - 30 * (1 - u), y + 40)
                ctx.show_text(c)
            y += 58
        for te, r in resultats:
            self.draw_carte(ctx, cx, y + 8, r, lt - te)
        # tampon « FAUX ! » sur l'erreur fréquente
        if cur.get("faux"):
            # à gauche de la note de l'erreur, pour ne cacher aucune cellule
            if d.get("perso"):                              # John à gauche : le tampon va à droite de la note
                note_d = 2 * cx - note_g if cur.get("note") else x0 + gw
                gx = min(CONTENU[1] - 60.0, note_d + 100)
            else:
                gx = max(150.0, (note_g if cur.get("note") else x0) - 130)
            self.draw_tampon(ctx, gx, y0 + gh + 58, txt.get("faux", "FAUX !"), lt - t_cur, petit=True)
        self.draw_perso(ctx, s, lt)

    # ---- graphique animé (Niveau 3, opt-in) : tracé par le moteur, jamais une capture
    def draw_graphique(self, ctx, s, lt):
        """Graphique en colonnes, barres, courbe ou secteurs, qui se construit au fil de la voix.

        Champs : genre (colonnes | barres | courbe | secteurs), categories, valeurs, unite, titre_graphique,
        trace_a (début du tracé), duree_trace, axe_min (axe tronqué, piège), corrige_a (l'axe revient à 0),
        surligne: [{index, a}], notes: [{texte, a}], resultat: {texte, a}, faux_a, bandeau, perso.
        """
        d = s.data
        txt = self.tl["textes"]
        self.bg(ctx, lt, grid=False)
        a_in = ease(lt / 0.5)
        if d.get("bandeau"):
            b = d["bandeau"]
            self.draw_bandeau(ctx, b.get("titre", ""), b["etiquette"], b.get("couleur", "or"), lt)
        x_g, x_d = (CONTENU[0] + 40, CONTENU[1] - 20) if d.get("perso") else (260, 1660)
        cx = (x_g + x_d) / 2
        y_h, y_b = 210, 800
        notes = d.get("notes") or []
        if notes or d.get("resultat"):
            y_b = 730
        # cadre blanc du graphique
        ctx.save()
        rrect(ctx, x_g, y_h - 40, x_d - x_g, y_b - y_h + 120, 14)
        ctx.set_source_rgba(0.97, 0.98, 0.99, a_in)
        ctx.fill()
        ctx.restore()
        if d.get("titre_graphique"):
            set_font(ctx, 32, bold=True)
            ctx.set_source_rgba(*NAVY, a_in)
            tw = text_w(ctx, d["titre_graphique"])
            ctx.move_to(cx - tw / 2, y_h + 2)
            ctx.show_text(d["titre_graphique"])
        cats = [str(c) for c in d["categories"]]
        vals = [float(v) for v in d["valeurs"]]
        n = len(vals)
        unite = d.get("unite", "")
        t0 = self.at(s, d.get("trace_a", 0.6))
        dt = float(d.get("duree_trace", 0.5 * n + 0.5))
        surl = {}
        for h_ in d.get("surligne") or []:
            surl.setdefault(int(h_["index"]), self.at(s, h_["a"]))
        couleurs = [(0.07, 0.55, 0.60), (0.18, 0.40, 0.75), (0.84, 0.62, 0.20), (0.55, 0.35, 0.72),
                    (0.85, 0.35, 0.25), (0.35, 0.60, 0.30), (0.50, 0.55, 0.62), (0.90, 0.75, 0.30)]

        def fmt(v):
            # Écriture du pays : « 8 100 € » et « 45,8 % » en français, « €8,100 » et « 45.8% » en anglais.
            fr = self.lang == "fr"
            if abs(v - round(v)) < 1e-9:
                e = f"{v:,.0f}".replace(",", "\u202f" if fr else ",")
            else:
                e = f"{v:.1f}".replace(".", "," if fr else ".")
            if unite.strip() == "%":
                return f"{e} %" if fr else f"{e}%"
            if not unite:
                return e
            if not fr and unite in ("€", "$", "£"):
                return f"{unite}{e}"
            return f"{e} {unite}"

        genre = d.get("genre", "colonnes")
        if genre == "secteurs":
            tot = sum(vals)
            r = min(x_d - x_g, y_b - y_h) * 0.36
            ccx, ccy = cx - (x_d - x_g) * 0.16, (y_h + y_b) / 2 + 40
            ang = -math.pi / 2
            for i, v in enumerate(vals):
                u = ease((lt - t0 - i * dt / n) / (dt / n))
                if u <= 0:
                    break
                da = 2 * math.pi * v / tot * u
                ctx.move_to(ccx, ccy)
                ctx.arc(ccx, ccy, r * (1.06 if i in surl and lt >= surl[i] else 1.0), ang, ang + da)
                ctx.close_path()
                ctx.set_source_rgba(*couleurs[i % len(couleurs)], a_in)
                ctx.fill_preserve()
                ctx.set_source_rgba(1, 1, 1, a_in)
                ctx.set_line_width(3)
                ctx.stroke()
                if u >= 1:                                   # étiquette de la part
                    mid = ang + da / 2
                    set_font(ctx, 26, bold=True)
                    pct = 100 * v / tot
                    lab = (f"{pct:.0f}" if abs(pct - round(pct)) < 0.05 else f"{pct:.1f}".replace(".", "," if self.lang == "fr" else "."))
                    lab += " %" if self.lang == "fr" else "%"
                    ex = ccx + math.cos(mid) * r * 0.66
                    ey = ccy + math.sin(mid) * r * 0.66
                    ctx.set_source_rgba(*WHITE, a_in)
                    ctx.move_to(ex - text_w(ctx, lab) / 2, ey + 9)
                    ctx.show_text(lab)
                ang += da
            # légende
            set_font(ctx, 28)
            for i, c in enumerate(cats):
                ly = ccy - 30 * n + 60 * i + 10
                lx = ccx + r + 70
                ctx.set_source_rgba(*couleurs[i % len(couleurs)], a_in)
                rrect(ctx, lx, ly - 22, 26, 26, 4)
                ctx.fill()
                ctx.set_source_rgba(*NAVY, a_in)
                ctx.move_to(lx + 40, ly)
                ctx.show_text(c)
        else:
            vmax = float(d.get("axe_max", max(vals) * 1.15))
            vmin0 = float(d.get("axe_min", 0))
            vmin = vmin0
            if d.get("corrige_a") is not None:               # l'axe tronqué revient à zéro
                vmin = vmin0 * (1 - ease_io((lt - self.at(s, d["corrige_a"])) / 1.2))
            gx0, gx1 = x_g + 150, x_d - 50
            gy0, gy1 = y_h + 60, y_b + 20
            horiz = genre == "barres"

            def pos(v):                                       # valeur -> coordonnée sur l'axe des valeurs
                k = (v - vmin) / (vmax - vmin)
                return gx0 + k * (gx1 - gx0) if horiz else gy1 - k * (gy1 - gy0)

            # quadrillage et graduations
            pas = float(d.get("pas", 0)) or (10 ** math.floor(math.log10(max(1e-9, vmax - vmin0))))
            if (vmax - vmin0) / pas < 3:
                pas /= 2
            set_font(ctx, 22)
            g = math.ceil(vmin / pas) * pas
            while g <= vmax + 1e-9:
                q = pos(g)
                ctx.set_source_rgba(0.80, 0.84, 0.88, a_in)
                ctx.set_line_width(1)
                if horiz:
                    ctx.move_to(q, gy0)
                    ctx.line_to(q, gy1)
                else:
                    ctx.move_to(gx0, q)
                    ctx.line_to(gx1, q)
                ctx.stroke()
                ctx.set_source_rgba(0.35, 0.40, 0.48, a_in)
                lab = fmt(g)
                if horiz:
                    ctx.move_to(q - text_w(ctx, lab) / 2, gy1 + 30)
                else:
                    ctx.move_to(gx0 - 14 - text_w(ctx, lab), q + 8)
                ctx.show_text(lab)
                g += pas
            # axes
            ctx.set_source_rgba(*NAVY, a_in)
            ctx.set_line_width(2.5)
            ctx.move_to(gx0, gy0 - 10)
            ctx.line_to(gx0, gy1)
            ctx.line_to(gx1, gy1)
            ctx.stroke()
            slot = ((gy1 - gy0) if horiz else (gx1 - gx0)) / n
            pts = []
            for i, (c, v) in enumerate(zip(cats, vals)):
                u = ease((lt - t0 - i * dt / n) / (dt / n))
                mid = (gy0 + slot * (i + 0.5)) if horiz else (gx0 + slot * (i + 0.5))
                set_font(ctx, 26, bold=i in surl and lt >= surl[i])
                ctx.set_source_rgba(*NAVY, a_in)
                if horiz:
                    ctx.move_to(gx0 - 14 - text_w(ctx, c), mid + 9)
                else:
                    ctx.move_to(mid - text_w(ctx, c) / 2, gy1 + 34)
                ctx.show_text(c)
                if u <= 0:
                    continue
                hl = i in surl and lt >= surl[i]
                col = GOLD if hl else couleurs[0]
                vv = vmin + (v - vmin) * u if genre != "courbe" else v
                if genre == "courbe":
                    pts.append((mid, pos(v), u, hl))
                    continue
                bw = slot * 0.58
                ctx.save()
                ctx.rectangle(gx0, gy0 - 10, gx1 - gx0, gy1 - gy0 + 10)
                ctx.clip()
                if horiz:
                    ctx.rectangle(gx0, mid - bw / 2, max(0.0, pos(vv) - gx0), bw)
                else:
                    ctx.rectangle(mid - bw / 2, pos(vv), bw, max(0.0, gy1 - pos(vv)))
                ctx.set_source_rgba(*col, a_in)
                ctx.fill()
                ctx.restore()
                if u >= 1:
                    set_font(ctx, 26, bold=True)
                    lab = fmt(v)
                    ctx.set_source_rgba(*NAVY, a_in)
                    if horiz:
                        ctx.move_to(pos(v) + 12, mid + 9)
                    else:
                        ctx.move_to(mid - text_w(ctx, lab) / 2, pos(v) - 12)
                    ctx.show_text(lab)
            if pts:                                          # courbe tracée point par point
                ctx.set_source_rgba(*couleurs[0], a_in)
                ctx.set_line_width(5)
                ctx.move_to(pts[0][0], pts[0][1])
                for k_ in range(1, len(pts)):
                    xa_, ya_ = pts[k_ - 1][:2]
                    xb_, yb_, u_, _ = pts[k_]
                    ctx.line_to(xa_ + (xb_ - xa_) * u_, ya_ + (yb_ - ya_) * u_)
                ctx.stroke()
                for xp, yp, u_, hl in pts:
                    if u_ >= 1:
                        ctx.arc(xp, yp, 11 if hl else 8, 0, 2 * math.pi)
                        ctx.set_source_rgba(*(GOLD if hl else couleurs[0]), a_in)
                        ctx.fill()
                set_font(ctx, 24, bold=True)
                for (xp, yp, u_, hl), v in zip(pts, vals):
                    if u_ >= 1:
                        lab = fmt(v)
                        ctx.set_source_rgba(*NAVY, a_in)
                        ctx.move_to(xp - text_w(ctx, lab) / 2, yp - 22)
                        ctx.show_text(lab)
            if vmin0 and (d.get("corrige_a") is None or lt < self.at(s, d["corrige_a"])):
                # zigzag de l'axe tronqué
                ctx.set_source_rgba(*ORANGE, a_in)
                ctx.set_line_width(3)
                if not horiz:
                    ctx.move_to(gx0 - 12, gy1 - 30)
                    for k_ in range(4):
                        ctx.line_to(gx0 + (12 if k_ % 2 == 0 else -12), gy1 - 22 + 8 * k_)
                    ctx.stroke()
        # notes et résultat, sous le graphique
        y = y_b + 120
        for nt in notes:
            tn = self.at(s, nt["a"])
            if lt >= tn:
                u = ease((lt - tn) / 0.35)
                set_font(ctx, 34, bold=True)
                tw = text_w(ctx, nt["texte"])
                ctx.set_source_rgba(*WHITE, u)
                ctx.move_to(cx - tw / 2 - 30 * (1 - u), y + 40)
                ctx.show_text(nt["texte"])
                y += 54
        if d.get("resultat"):
            r_ = d["resultat"]
            self.draw_carte(ctx, cx, y + 4, r_["texte"], lt - self.at(s, r_["a"]))
        if d.get("faux_a") is not None:
            tf = self.at(s, d["faux_a"])
            fin = self.at(s, d["corrige_a"]) if d.get("corrige_a") is not None else s.dur + 1
            if tf <= lt < fin:
                self.draw_tampon(ctx, x_d - 160, y_h + 60, txt.get("faux", "FAUX !"), lt - tf, petit=True)
        set_font(ctx, 22, bold=True)
        ctx.set_source_rgba(*GOLD, a_in)
        ctx.move_to(x_g + 20, y_b + 108 - (0 if notes or d.get("resultat") else 0))
        ctx.show_text(txt.get("graphique", "GRAPHIQUE — tracé par Actu-Basics, pas une capture d'Excel"))
        self.draw_perso(ctx, s, lt)

    # ---- éditeur VBA animé (Niveau 7, opt-in) : code dessiné par le moteur, jamais une capture
    VBA_MOTS = {"sub", "end", "dim", "as", "for", "to", "next", "if", "then", "else", "elseif", "long", "string",
                "double", "integer", "boolean", "with", "do", "loop", "while", "until", "function", "exit", "true",
                "false", "and", "or", "not", "each", "in", "set", "step", "call", "const", "private", "public",
                "option", "explicit", "byval", "variant", "nothing", "mod", "is"}

    def _vba_jetons(self, ligne):
        """Découpe une ligne VBA en (texte, couleur) : mots-clés, chaînes, nombres, commentaire."""
        out = []
        i = 0
        while i < len(ligne):
            c = ligne[i]
            if c == "'":
                out.append((ligne[i:], (0.45, 0.78, 0.45)))
                break
            if c == '"':
                j = ligne.find('"', i + 1)
                j = len(ligne) if j < 0 else j + 1
                out.append((ligne[i:j], (0.96, 0.78, 0.45)))
                i = j
                continue
            m = re.match(r"[A-Za-z_][A-Za-z0-9_]*", ligne[i:])
            if m:
                w = m.group(0)
                out.append((w, (0.38, 0.80, 0.98) if w.lower() in self.VBA_MOTS else (0.93, 0.95, 0.97)))
                i += len(w)
                continue
            m = re.match(r"\d+(?:\.\d+)?", ligne[i:])
            if m:
                out.append((m.group(0), (0.80, 0.90, 0.62)))
                i += len(m.group(0))
                continue
            out.append((c, (0.80, 0.85, 0.90)))
            i += 1
        return out

    def draw_code(self, ctx, s, lt):
        """Éditeur VBA (« Module1 ») : lignes qui apparaissent ou se tapent, ligne exécutée en jaune, lignes
        surlignées ; à droite, une mini-feuille facultative qui se remplit pendant l'exécution, et un message
        (MsgBox) ou une boîte de dialogue (« boite ») facultatifs. Chaque état complète le précédent."""
        d = s.data
        txt = self.tl["textes"]
        self.bg(ctx, lt, grid=False)
        a_in = ease(lt / 0.5)
        etats_t = self._etats(s)
        cur, prev, t_cur = etats_t[0][1], None, 0.0
        for te, e in etats_t[1:]:
            if lt >= te:                     # les valeurs de la feuille s'accumulent d'un état à l'autre
                nv = {**cur, **e}
                nv["valeurs"] = {**(cur.get("valeurs") or {}), **(e.get("valeurs") or {})}
                prev, cur, t_cur = cur, nv, te
        lignes = d.get("lignes", [])
        if d.get("bandeau"):
            b = d["bandeau"]
            self.draw_bandeau(ctx, b.get("titre", ""), b["etiquette"], b.get("couleur", "or"), lt)
        set_font(ctx, 24, bold=True)
        ctx.set_source_rgba(*GOLD, a_in)
        ctx.move_to(200 if d.get("bandeau") else 90, 140 if d.get("bandeau") else 100)
        ctx.show_text(txt.get("schema", "SCHÉMA"))
        fe = d.get("feuille")
        perso = bool(d.get("perso"))
        gauche, droite = (CONTENU[0], CONTENU[1]) if perso else (110, W - 110)
        if fe:
            fw = float(fe.get("largeur", 560))
            ew = droite - gauche - fw - 50
        else:
            ew = droite - gauche
        taille = int(d.get("taille_code", 34))
        plus_longue = max([len(l_) for l_ in lignes] + [1])
        taille = int(min(taille, (ew - 130) / (0.6 * plus_longue)))     # la plus longue ligne tient dans l'éditeur
        lh = int(max(taille, 26) * 1.5)
        nb = max(len(lignes), int(d.get("lignes_min", 6)))
        eh = 64 + 24 + nb * lh + 24
        x0 = gauche
        sous = 64 * any(e.get("note") for _, e in etats_t) + 54 * sum(bool(e.get("calcul")) for _, e in etats_t) \
            + 96 * any(e.get("resultat") for _, e in etats_t)
        haut = 175 if d.get("bandeau") else 150
        if fe:                               # place pour la feuille, et pour le message (MsgBox) sous la feuille
            avec_msg = any(e.get("message") for _, e in etats_t)
            eh = max(eh, 24 + 40 + int(fe.get("lignes", 6)) * float(fe.get("hauteur_cellule", 60)) + 30
                     + (230 if avec_msg else 0))
        y0 = haut + max(0.0, (H - 60 - haut - sous - eh) / 2)
        # fenêtre de l'éditeur
        ctx.save()
        rrect(ctx, x0 + 8, y0 + 10, ew, eh, 14)
        ctx.set_source_rgba(0, 0, 0, 0.30 * a_in)
        ctx.fill()
        rrect(ctx, x0, y0, ew, eh, 14)
        ctx.set_source_rgba(0.09, 0.12, 0.17, a_in)
        ctx.fill()
        rrect(ctx, x0, y0, ew, 64, 14)
        ctx.rectangle(x0, y0 + 40, ew, 24)
        ctx.set_source_rgba(0.16, 0.22, 0.30, a_in)
        ctx.fill()
        for i_, col in enumerate(((0.93, 0.36, 0.33), (0.96, 0.75, 0.25), (0.35, 0.78, 0.40))):
            ctx.arc(x0 + 34 + 30 * i_, y0 + 32, 9, 0, 2 * math.pi)
            ctx.set_source_rgba(*col, a_in)
            ctx.fill()
        set_font(ctx, 26, bold=True)
        ctx.set_source_rgba(0.85, 0.92, 0.95, a_in)
        ctx.move_to(x0 + 140, y0 + 41)
        ctx.show_text(d.get("fenetre", "Module1 (Code)"))
        # lignes visibles (tapées si l'état le demande)
        vis = int(cur.get("visibles", len(lignes)))
        vis_av = int(prev.get("visibles", len(lignes))) if prev is not None else vis
        tape = bool(cur.get("taper")) and prev is not None and vis > vis_av
        if tape:
            total = sum(len(lignes[i_]) for i_ in range(vis_av, vis))
            n_car = int(total * min(1.0, (lt - t_cur) / max(0.8, 0.045 * total)))
        ctx.select_font_face("JetBrains Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(taille)
        cw_ = ctx.text_extents("M").x_advance
        gx = x0 + 96
        ytop = y0 + 64 + 24
        act = cur.get("actif")
        surl = set(cur.get("surligne") or [])
        for i_ in range(vis):
            ligne = lignes[i_]
            if tape and i_ >= vis_av:
                if n_car <= 0:
                    break
                vue = ligne[:n_car]
                n_car -= len(ligne)
            else:
                vue = ligne
            yb = ytop + i_ * lh
            if act == i_ + 1:
                u = ease((lt - t_cur) / 0.3) if prev is None or prev.get("actif") != act else 1.0
                ctx.set_source_rgba(0.98, 0.86, 0.25, 0.28 * u * a_in)
                ctx.rectangle(x0 + 70, yb, ew - 84, lh)
                ctx.fill()
                ctx.set_source_rgba(0.98, 0.86, 0.25, u * a_in)       # flèche jaune de l'exécution pas à pas
                ctx.move_to(x0 + 10, yb + lh * 0.28)
                ctx.line_to(x0 + 34, yb + lh * 0.5)
                ctx.line_to(x0 + 10, yb + lh * 0.72)
                ctx.close_path()
                ctx.fill()
            elif (i_ + 1) in surl:
                u = ease((lt - t_cur) / 0.4) if prev is None or (i_ + 1) not in set(prev.get("surligne") or []) else 1.0
                ctx.set_source_rgba(*TURQ, 0.22 * u * a_in)
                ctx.rectangle(x0 + 70, yb, ew - 84, lh)
                ctx.fill()
            ctx.set_source_rgba(0.45, 0.52, 0.60, a_in)
            num = str(i_ + 1)
            ctx.select_font_face("JetBrains Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            ctx.set_font_size(taille * 0.75)
            ctx.move_to(x0 + 62 - ctx.text_extents(num).x_advance, yb + lh * 0.68)
            ctx.show_text(num)
            ctx.set_font_size(taille)
            x = gx
            for morceau, col in self._vba_jetons(vue):
                ctx.set_source_rgba(*col, a_in)
                ctx.move_to(x, yb + lh * 0.70)
                ctx.show_text(morceau)
                x += cw_ * len(morceau)
            if tape and i_ >= vis_av and n_car <= 0 and (lt * 2) % 1 < 0.6:
                ctx.set_source_rgba(*WHITE, a_in)
                ctx.rectangle(x + 2, yb + lh * 0.15, 3, lh * 0.7)
                ctx.fill()
        ctx.restore()
        # mini-feuille de calcul à droite
        if fe:
            ncol, nrow = int(fe.get("colonnes", 3)), int(fe.get("lignes", 6))
            hw_, hh_ = 50, 40
            cwf = (fw - hw_) / ncol
            chf = float(fe.get("hauteur_cellule", 60))
            fx, fy = droite - fw, y0 + 20
            gh_ = hh_ + nrow * chf
            set_font(ctx, 24, bold=True)
            ctx.set_source_rgba(*TURQ, a_in)
            ctx.move_to(fx, fy - 12 + 10)
            if fe.get("nom"):
                ctx.show_text(fe["nom"])
            fy += 24
            rrect(ctx, fx, fy, fw, gh_, 10)
            ctx.set_source_rgba(0.96, 0.97, 0.98, a_in)
            ctx.fill()
            ctx.set_source_rgba(*NAVY, 0.10 * a_in)
            ctx.rectangle(fx, fy, fw, hh_)
            ctx.rectangle(fx, fy + hh_, hw_, gh_ - hh_)
            ctx.fill()
            vals = {k_: v_ for k_, v_ in (cur.get("valeurs") or {}).items() if v_ is not None}
            anciennes = (prev or {}).get("valeurs") or {}
            for plage, nom_c in (cur.get("remplissages") or {}).items():
                if nom_c in REMPLISSAGES:
                    a_, b_ = plage.split(":") if ":" in plage else (plage, plage)
                    ca, ra = self._ref(a_)
                    cb, rb = self._ref(b_)
                    for r in range(ra, rb + 1):
                        for c in range(ca, cb + 1):
                            if c < ncol and r < nrow:
                                ctx.set_source_rgba(*REMPLISSAGES[nom_c][0], a_in)
                                ctx.rectangle(fx + hw_ + c * cwf, fy + hh_ + r * chf, cwf, chf)
                                ctx.fill()
            if prev is not None and lt - t_cur < 0.8:
                for ref, v in vals.items():
                    c, r = self._ref(ref)
                    if anciennes.get(ref) != v and c < ncol and r < nrow:
                        ctx.set_source_rgba(*GOLD, 0.55 * (1 - (lt - t_cur) / 0.8) * a_in)
                        ctx.rectangle(fx + hw_ + c * cwf, fy + hh_ + r * chf, cwf, chf)
                        ctx.fill()
            ctx.set_line_width(1)
            ctx.set_source_rgba(0.55, 0.62, 0.7, a_in)
            for i_ in range(ncol + 1):
                ctx.move_to(fx + hw_ + i_ * cwf, fy)
                ctx.line_to(fx + hw_ + i_ * cwf, fy + gh_)
            for j_ in range(nrow + 1):
                ctx.move_to(fx, fy + hh_ + j_ * chf)
                ctx.line_to(fx + fw, fy + hh_ + j_ * chf)
            ctx.stroke()
            set_font(ctx, 22, bold=True)
            ctx.set_source_rgba(*NAVY, a_in)
            for i_ in range(ncol):
                L = chr(65 + i_)
                ctx.move_to(fx + hw_ + i_ * cwf + cwf / 2 - text_w(ctx, L) / 2, fy + 28)
                ctx.show_text(L)
            for j_ in range(nrow):
                N = str(j_ + 1)
                ctx.move_to(fx + hw_ / 2 - text_w(ctx, N) / 2, fy + hh_ + j_ * chf + chf / 2 + 8)
                ctx.show_text(N)
            gras = set(cur.get("gras") or [])
            for ref, v in vals.items():
                c, r = self._ref(ref)
                if c >= ncol or r >= nrow:
                    continue
                vs = str(v)
                tf = 27
                set_font(ctx, tf, bold=ref in gras)
                while text_w(ctx, vs) > cwf - 16 and tf > 14:
                    tf -= 1
                    set_font(ctx, tf, bold=ref in gras)
                encre = NAVY
                for plage, nom_c in (cur.get("remplissages") or {}).items():
                    if nom_c in REMPLISSAGES and ref in plage.split(":"):
                        encre = REMPLISSAGES[nom_c][1]
                ctx.set_source_rgba(*encre, a_in)
                num = bool(re.fullmatch(r"[-\d.,  %€]+", vs))
                xx = fx + hw_ + c * cwf + (cwf - text_w(ctx, vs) - 10 if num else 10)
                ctx.move_to(xx, fy + hh_ + r * chf + chf / 2 + 8)
                ctx.show_text(vs)
            if cur.get("cellule"):
                c, r = self._ref(cur["cellule"])
                ctx.set_source_rgba(*TURQ, a_in)
                ctx.set_line_width(4)
                rrect(ctx, fx + hw_ + c * cwf - 2, fy + hh_ + r * chf - 2, cwf + 4, chf + 4, 5)
                ctx.stroke()
        # MsgBox ou boîte de dialogue (au-dessus de tout, centrée sur l'éditeur ou la feuille)
        bo = cur.get("boite")
        msg = cur.get("message")
        if bo or msg:
            nouveau = prev is None or (prev.get("boite") != bo or prev.get("message") != msg)
            u = ease((lt - t_cur) / 0.3) if nouveau else 1.0
            set_font(ctx, 30)
            if msg:
                corps = wrap(ctx, msg, 600)
                champs = []
                titre = d.get("titre_message", "Microsoft Excel")
                boutons = ["OK"]
            else:
                corps = wrap(ctx, bo.get("texte", ""), 640) if bo.get("texte") else []
                champs = bo.get("champs", [])
                titre = bo.get("titre", "")
                boutons = bo.get("boutons", ["OK", txt.get("annuler", "Annuler")])
            set_font(ctx, 26)
            lab_w = max([text_w(ctx, str(l_)) for l_, _ in champs] + [200]) + 60
            set_font(ctx, 26, bold=True)
            val_w = max([text_w(ctx, str(v_)) for _, v_ in champs] + [200]) + 60
            bw_ = max(760, 36 + lab_w + val_w + 36) if champs else 760
            bh_ = 70 + 30 + 44 * len(corps) + 66 * len(champs) + 90
            cxb = (droite - fw / 2) if (fe and msg) else (gauche + (droite - gauche) / 2)
            if fe and msg:
                bw_ = fw
                corps = wrap(ctx, msg, fw - 72)
                bh_ = 70 + 30 + 44 * len(corps) + 90
            bx_ = min(max(cxb - bw_ / 2, 30), W - bw_ - 30)
            by_ = y0 + eh / 2 - bh_ / 2
            if fe and msg:                       # sous la feuille, sans cacher le code ni les valeurs
                by_ = fy + gh_ + 24
            dessiner_boite(ctx, titre, corps, champs, boutons, bx_, by_, bw_, bh_, lab_w, u)
        # sous l'éditeur : note, calculs, résultat, tampon « FAUX ! » (comme le schéma)
        cx = gauche + (ew if fe else droite - gauche) / 2
        y = y0 + eh + 30
        if cur.get("note"):
            lb_a = ease((lt - t_cur) / 0.4) if prev else a_in
            tn = 32
            set_font(ctx, tn, bold=True)
            dispo = (ew if fe else droite - gauche) - 64 - (300 if cur.get("faux") else 0)
            if text_w(ctx, cur["note"]) > dispo:
                tn = tn * dispo / text_w(ctx, cur["note"])
            draw_label(ctx, cx, y, cur["note"], lb_a, size=tn, anchor="tc")
            set_font(ctx, tn, bold=True)
            note_d = cx + (text_w(ctx, cur["note"]) + 44) / 2
            y += 64
        else:
            note_d = cx
        for te, e in etats_t:
            if e.get("calcul") and lt >= te:
                u = ease((lt - te) / 0.35)
                set_font(ctx, 34, bold=True)
                tw = text_w(ctx, e["calcul"])
                ctx.set_source_rgba(*WHITE, u)
                ctx.move_to(cx - tw / 2 - 30 * (1 - u), y + 38)
                ctx.show_text(e["calcul"])
                y += 54
        for te, e in etats_t:
            if e.get("resultat"):
                self.draw_carte(ctx, cx, y + 8, e["resultat"], lt - te)
        if cur.get("faux"):
            self.draw_tampon(ctx, min(droite - 60.0, note_d + 110), y0 + eh + 58, txt.get("faux", "FAUX !"),
                             lt - t_cur, petit=True)
        if d.get("compte_a_rebours"):          # énoncé d'exercice : temps restant avant la correction
            set_font(ctx, 30, bold=True)
            ctx.set_source_rgba(*TURQ, a_in)
            ctx.move_to(gauche, H - 40)
            ctx.show_text(f"{math.ceil(max(0, s.dur - lt))} s")
        self.draw_perso(ctx, s, lt)

    def camera_at(self, s, lt, img_w, img_h):
        cams = s.data.get("camera") or [{"a": 0, "cadre": "plein"}]
        def resolve(c):
            cadre = c["cadre"]
            if cadre == "plein":
                return [0, 0, img_w, img_h]
            if isinstance(cadre, list):          # cadre explicite : utilisé tel quel (peut déborder)
                return [float(v) for v in cadre]
            return rect16x9(self.rect(cadre), c.get("marge", 60), img_w, img_h)
        cur = resolve(cams[0])
        for c in cams[1:]:
            t0 = self.at(s, c["a"])
            dur = float(c.get("duree", 1.4))
            tgt = resolve(c)
            if lt >= t0 + dur:
                cur = tgt
            elif lt > t0:
                cur = lerp(cur, tgt, ease_io((lt - t0) / dur))
                break
            else:
                break
        # léger mouvement continu (push-in lent) sur le plan
        drift = float(s.data.get("derive", 0.0))
        if drift:
            k = 1 - drift * (lt / max(1, s.dur))
            cx, cy = (cur[0] + cur[2]) / 2, (cur[1] + cur[3]) / 2
            hw, hh = (cur[2] - cur[0]) / 2 * k, (cur[3] - cur[1]) / 2 * k
            cur = [cx - hw, cy - hh, cx + hw, cy + hh]
        return cur

    def draw_capture(self, ctx, s, lt):
        d = s.data
        # « images » : suite de prises réelles qui se succèdent dans la séquence (fondu court).
        cur, prev, mix = d["source"], None, 1.0
        for i, im in enumerate(d.get("images") or []):
            t0 = self.at(s, im.get("a", 0))
            if lt >= t0:
                prev = cur if i else None
                cur = im["source"]
                mix = min(1.0, (lt - t0) / 0.25) if i else 1.0
        img = self.sources[cur]
        iw, ih = img.get_width(), img.get_height()
        cam = self.camera_at(s, lt, iw, ih)
        cw, ch = cam[2] - cam[0], cam[3] - cam[1]
        sc = min(W / cw, H / ch)
        ox = W / 2 - (cam[0] + cw / 2) * sc
        oy = H / 2 - (cam[1] + ch / 2) * sc
        ctx.set_source_rgb(*NAVY)
        ctx.paint()
        ctx.save()
        ctx.translate(ox, oy)
        ctx.scale(sc, sc)
        ctx.rectangle(0, 0, iw, ih)
        ctx.clip()
        filt = cairo.FILTER_BEST if sc > 1.01 else cairo.FILTER_GOOD
        if prev is not None and mix < 1.0:
            ctx.set_source_surface(self.sources[prev], 0, 0)
            ctx.get_source().set_filter(filt)
            ctx.paint()
            ctx.set_source_surface(img, 0, 0)
            ctx.get_source().set_filter(filt)
            ctx.paint_with_alpha(mix)
        else:
            ctx.set_source_surface(img, 0, 0)
            ctx.get_source().set_filter(filt)
            ctx.paint()
        ctx.restore()

        def to_scr(x, y):
            return ox + x * sc, oy + y * sc

        def r_scr(r):
            a = to_scr(r[0], r[1])
            b = to_scr(r[2], r[3])
            return [a[0], a[1], b[0], b[1]]

        anns = d.get("annotations", [])
        # 1) assombrissement hors de la zone ciblée (focus)
        for an in anns:
            if not an.get("focus"):
                continue
            al = self._ann_alpha(s, an, lt)
            if al <= 0:
                continue
            r = r_scr(self.rect(an["zone"]))
            pad = 6
            ctx.save()
            ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            ctx.rectangle(0, 0, W, H)
            rrect(ctx, r[0] - pad, r[1] - pad, r[2] - r[0] + 2 * pad, r[3] - r[1] + 2 * pad, 8)
            ctx.set_source_rgba(*NAVY, 0.42 * al)
            ctx.fill()
            ctx.restore()
        # 2) bandes, cadres, pastilles, cartouches, flèches
        for an in anns:
            al = self._ann_alpha(s, an, lt)
            if al <= 0:
                continue
            kind = an.get("type", "cadre")
            t_in = lt - self.at(s, an["de"])
            grow = ease(t_in / 0.45)
            if kind == "bande":
                r = r_scr(self.rect(an["zone"]))
                ctx.save()
                ctx.rectangle(r[0], r[1], r[2] - r[0], r[3] - r[1])
                ctx.set_source_rgba(*TURQ, 0.16 * al)
                ctx.fill_preserve()
                ctx.set_source_rgba(*TURQ, 0.85 * al)
                ctx.set_line_width(3)
                ctx.stroke()
                ctx.restore()
            elif kind == "cadre":
                r = r_scr(self.rect(an["zone"]))
                pad = float(an.get("ecart", 4))
                k = 1 + 0.05 * (1 - grow)
                cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
                hw, hh = (r[2] - r[0]) / 2 * k + pad, (r[3] - r[1]) / 2 * k + pad
                ctx.save()
                rrect(ctx, cx - hw, cy - hh, 2 * hw, 2 * hh, 7)
                ctx.set_source_rgba(*TURQ, al)
                ctx.set_line_width(5)
                ctx.stroke()
                ctx.restore()
            elif kind == "pastille":
                x, y = to_scr(*an["point"])
                rad = float(an.get("rayon", 30)) * (0.6 + 0.4 * grow)
                ctx.save()
                ctx.arc(x, y, rad, 0, 2 * math.pi)
                ctx.set_source_rgba(*GOLD, al)
                ctx.fill()
                set_font(ctx, rad * 1.05, bold=True)
                ctx.set_source_rgba(*NAVY, al)
                t = str(an["texte"])
                ext = ctx.text_extents(t)
                ctx.move_to(x - ext.x_advance / 2, y + ext.height / 2)
                ctx.show_text(t)
                ctx.restore()
            if an.get("etiquette"):
                lx, ly = an["etiquette_pos"]
                lx, ly = to_scr(lx, ly) if an.get("etiquette_repere", "source") == "source" else (lx, ly)
                lb = draw_label(ctx, lx, ly, an["etiquette"], al * grow,
                                size=an.get("taille", 34), anchor=an.get("ancre", "tl"),
                                sub=an.get("sous_etiquette"))
                if an.get("fleche"):
                    tgt = r_scr(self.rect(an["zone"]))
                    pad = float(an.get("ecart", 4)) + 6
                    tgt = [tgt[0] - pad, tgt[1] - pad, tgt[2] + pad, tgt[3] + pad]
                    lcx, lcy = (lb[0] + lb[2]) / 2, (lb[1] + lb[3]) / 2
                    tx, ty = nearest_on_rect(lcx, lcy, tgt)
                    p0 = label_box_point_towards(lb, tx, ty)
                    draw_arrow(ctx, p0, (tx, ty), al, ease((t_in - 0.2) / 0.4))

    def _ann_alpha(self, s, an, lt):
        t0 = self.at(s, an["de"])
        t1 = self.at(s, an.get("a", "fin"))
        if lt < t0 or lt > t1:
            return 0.0
        return min(ease((lt - t0) / 0.35), ease((t1 - lt) / 0.3))

    # ---- sorties
    def render(self, out_mp4: Path, audio: Path, apercu=False):
        n = int(round(self.total * FPS))
        crf = "28" if apercu else "18"
        preset = "veryfast" if apercu else "slow"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
               "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(audio),
               "-map", "0:v", "-map", "1:a",
               "-c:v", "libx264", "-preset", preset, "-crf", crf, "-pix_fmt", "yuv420p",
               "-profile:v", "high", "-color_primaries", "bt709", "-color_trc", "bt709",
               "-colorspace", "bt709", "-movflags", "+faststart",
               "-c:a", "aac", "-b:a", "192k", "-ar", str(AUDIO_RATE), "-shortest", str(out_mp4)]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(n):
            surf = self.frame(i)
            p.stdin.write(bytes(surf.get_data()))
            if i % (FPS * 10) == 0:
                print(f"  {i / FPS:6.1f} s / {self.total:.1f} s", file=sys.stderr)
        p.stdin.close()
        if p.wait() != 0:
            raise SystemExit("ffmpeg a échoué")

    # ---- bruitages des parties nouvelles (jingle du dépôt ACTU-BASICS ; pop, carillon, tampon et clics synthétisés ici)
    @staticmethod
    def _bruit(nom: str) -> np.ndarray:
        r = AUDIO_RATE
        def env(n, att, dec):
            t = np.arange(n) / r
            return np.minimum(1, t / att) * np.exp(-t / dec)
        if nom == "pop":
            n = int(0.16 * r); t = np.arange(n) / r
            return (0.5 * np.sin(2 * np.pi * (620 + 900 * t) * t) * env(n, 0.004, 0.045)).astype(np.float32)
        if nom == "carillon":
            n = int(0.9 * r); t = np.arange(n) / r
            x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / dd)
                    for f, a, dd in ((1046.5, 0.35, 0.35), (1568.0, 0.25, 0.28), (2093.0, 0.12, 0.2)))
            x[int(0.09 * r):] += 0.3 * np.sin(2 * np.pi * 1318.5 * t[: n - int(0.09 * r)]) * np.exp(-t[: n - int(0.09 * r)] / 0.3)
            return (x * np.minimum(1, t / 0.003)).astype(np.float32)
        if nom == "faux":
            n = int(0.35 * r); t = np.arange(n) / r
            rng = np.random.default_rng(3)
            x = 0.7 * np.sin(2 * np.pi * 85 * t) * np.exp(-t / 0.09) + 0.25 * rng.standard_normal(n) * np.exp(-t / 0.03)
            return x.astype(np.float32)
        if nom == "clic":
            n = int(0.03 * r)
            rng = np.random.default_rng(5)
            return (0.35 * rng.standard_normal(n) * env(n, 0.0005, 0.006)).astype(np.float32)
        if nom == "glisse":
            n = int(0.6 * r); t = np.arange(n) / r
            rng = np.random.default_rng(7)
            return (0.12 * rng.standard_normal(n) * np.sin(np.pi * t / 0.6)).astype(np.float32)
        f = Path(__file__).resolve().parent.parent / "sons" / f"{nom}.mp3"
        brut = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(r), "-f", "f32le", "-"],
                              capture_output=True, check=True).stdout
        return np.frombuffer(brut, np.float32).copy()

    def effets(self):
        """Instants des bruitages : (temps absolu, nom, gain). Vide pour les timelines qui ne les demandent pas."""
        ev = []
        for s in self.segs:
            d = s.data
            if d.get("son"):
                ev.append((s.start, d["son"], float(d.get("son_gain", 0.5))))
            if not d.get("bruitages"):
                continue
            p = d.get("perso") or {}
            if p.get("bulle"):
                ev.append((s.start + self.at(s, p.get("a_bulle", 0.6)), "pop", 0.35))
            for pt in d.get("points") or []:
                ev.append((s.start + self.at(s, pt.get("a", 0.8)), "pop", 0.18))
            if d["type"] == "graphique":
                for h_ in d.get("surligne") or []:
                    ev.append((s.start + self.at(s, h_["a"]), "pop", 0.25))
                for nt in d.get("notes") or []:
                    ev.append((s.start + self.at(s, nt["a"]), "pop", 0.18))
                if d.get("resultat"):
                    ev.append((s.start + self.at(s, d["resultat"]["a"]), "carillon", 0.30))
                if d.get("faux_a") is not None:
                    ev.append((s.start + self.at(s, d["faux_a"]) + 0.02, "faux", 0.45))
                if d.get("corrige_a") is not None:
                    ev.append((s.start + self.at(s, d["corrige_a"]), "glisse", 0.5))
            if d["type"] == "code":
                etats = self._etats(s)
                for i, (te, e) in enumerate(etats[1:], 1):
                    t = s.start + te
                    if e.get("resultat"):
                        ev.append((t, "carillon", 0.30))
                    elif e.get("faux"):
                        ev.append((t + 0.02, "faux", 0.45))
                    elif e.get("valeurs") or e.get("message") or e.get("boite"):
                        ev.append((t, "pop", 0.22))
            if d["type"] == "schema":
                etats = self._etats(s)
                for i, (te, e) in enumerate(etats[1:], 1):
                    t = s.start + te
                    if e.get("resultat"):
                        ev.append((t, "carillon", 0.30))
                    elif e.get("faux"):
                        ev.append((t + 0.02, "faux", 0.45))
                    elif e.get("recopie"):
                        ev.append((t, "glisse", 0.5))
                    elif e.get("taper"):
                        n = len(e.get("formule") or "")
                        dt = max(0.6, 0.07 * n) / max(1, n)
                        ev += [(t + j * dt, "clic", 0.22) for j in range(n)]
                    elif e.get("calcul") or e.get("valeurs"):
                        ev.append((t, "pop", 0.22))
        return ev

    def build_audio(self, out_wav: Path):
        n = int(math.ceil(self.total * AUDIO_RATE)) + AUDIO_RATE
        mix = np.zeros(n, dtype=np.float32)
        for s in self.segs:
            if s.voice_file == "phrases":
                for ph in s.phrases:
                    y = read_wav(ph["fichier"])
                    i0 = int((s.voice_start + ph["debut"]) * AUDIO_RATE)
                    mix[i0:i0 + len(y)] += y[: n - i0]
            elif s.voice_file:
                x = read_wav(s.voice_file)
                pieces = ([(ph["src_debut"], ph["src_fin"], ph["debut"]) for ph in s.phrases] if s.phrases
                          else [(0.0, len(x) / AUDIO_RATE, 0.0)])
                for a, b, dst in pieces:
                    y = x[int(a * AUDIO_RATE):int(b * AUDIO_RATE)]
                    i0 = int((s.voice_start + dst) * AUDIO_RATE)
                    mix[i0:i0 + len(y)] += y[: n - i0]
        cache = {}
        for t0, nom, gain in self.effets():
            if nom not in cache:
                cache[nom] = self._bruit(nom)
            y = cache[nom] * gain
            i0 = int(t0 * AUDIO_RATE)
            if 0 <= i0 < n:
                mix[i0:i0 + len(y)] += y[: n - i0]
        mix = mix[: int(self.total * AUDIO_RATE)]
        with wave.open(str(out_wav), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(AUDIO_RATE)
            w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
        has = any(s.voice_file for s in self.segs)
        if has:   # volume homogène (EBU R128, -16 LUFS comme la chaîne ACTU-BASICS), durée exacte conservée
            tmp = out_wav.with_suffix(".brut.wav")
            out_wav.rename(tmp)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-af",
                            f"loudnorm=I=-16:TP=-1.5:LRA=11,aresample={AUDIO_RATE},apad=whole_dur={self.total:.3f}",
                            "-ar", str(AUDIO_RATE), "-ac", "1", "-t", f"{self.total:.3f}", str(out_wav)], check=True)
            tmp.unlink()
        return has

    def cues(self):
        """Sous-titres : phrases découpées en blocs de 2 lignes de 42 caractères au plus."""
        out = []
        for s in self.segs:
            txt = (s.data.get("voix") or "").strip()
            if not txt:
                continue
            parts = re.split(r"(?<=[.!?;:])\s+", txt)
            if getattr(s, "phrases", None):
                for ph in s.phrases:
                    sub = self._chunks(ph["texte"])
                    tot = sum(len(c) for c in sub)
                    t = s.voice_start + ph["debut"]
                    for c in sub:
                        d = (ph["fin"] - ph["debut"]) * len(c) / tot
                        out.append((t, t + d, c))
                        t += d
                continue
            chunks = []
            for p in parts:
                words, cur = p.split(), ""
                for w_ in words:
                    t = (cur + " " + w_).strip()
                    if not self._tient(t) and cur:
                        chunks.append(cur)
                        cur = w_
                    else:
                        cur = t
                if cur:
                    chunks.append(cur)
            total = sum(len(c) for c in chunks)
            t = s.voice_start
            for c in chunks:
                d = s.voice_dur * len(c) / total
                out.append((t, t + d, c))
                t += d
        return out

    @staticmethod
    def _tient(t):
        """Vrai si le texte tient sur 2 lignes de 42 caractères au plus."""
        if len(t) <= 42:
            return True
        w = t.split()
        return any(max(len(" ".join(w[:i])), len(" ".join(w[i:]))) <= 42 for i in range(1, len(w)))

    @classmethod
    def _chunks(cls, p):
        chunks, cur = [], ""
        for w_ in p.split():
            t = (cur + " " + w_).strip()
            if not cls._tient(t) and cur:
                chunks.append(cur)
                cur = w_
            else:
                cur = t
        if cur:
            chunks.append(cur)
        return chunks

    def write_srt(self, path: Path):
        def ts(x):
            ms = int(round(x * 1000))
            return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"

        def two_lines(c):
            if len(c) <= 42:
                return c
            words = c.split()
            best = None
            for i in range(1, len(words)):
                a, b = " ".join(words[:i]), " ".join(words[i:])
                score = max(len(a), len(b))
                if best is None or score < best[0]:
                    best = (score, a + "\n" + b)
            return best[1] if best else c   # un seul mot très long (formule) : laissé sur une ligne

        with path.open("w", encoding="utf-8") as f:
            for i, (a, b, c) in enumerate(self.cues(), 1):
                f.write(f"{i}\n{ts(a)} --> {ts(b - 0.04)}\n{two_lines(c)}\n\n")

    def write_script_minute(self, path: Path):
        with path.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["sequence", "debut_s", "fin_s", "voix_debut_s", "voix_duree_s", "type",
                        "image", "texte_voix"])
            for s in self.segs:
                d = s.data
                w.writerow([d["id"], f"{s.start:.2f}", f"{s.start + s.dur:.2f}",
                            f"{s.voice_start:.2f}", f"{s.voice_dur:.2f}", d["type"],
                            d.get("prise") or d.get("source") or d.get("titre") or d.get("texte", ""),
                            (d.get("voix") or "").strip()])

    def write_controle(self, outdir: Path):
        """Contrôle des encadrés à 100 % sur la capture source, et planche du montage."""
        from PIL import Image, ImageDraw
        outdir.mkdir(parents=True, exist_ok=True)
        for key, surf in self.sources.items():
            buf = np.ndarray((surf.get_height(), surf.get_stride() // 4, 4), np.uint8, surf.get_data())
            im = Image.fromarray(buf[:, : surf.get_width(), [2, 1, 0]].copy())
            dr = ImageDraw.Draw(im)
            for name, r in self.geo.items():
                dr.rectangle(r, outline=(19, 184, 176), width=2)
                dr.text((r[0] + 3, r[1] + 2), name, fill=(200, 30, 120))
            im.save(outdir / f"geometrie-{key}.png")
        # images clés : milieu de chaque annotation et de chaque séquence
        times = []
        for s in self.segs:
            times.append((s.start + s.dur * 0.5, s.data["id"]))
            for an in s.data.get("annotations", []):
                t0 = self.at(s, an["de"])
                t1 = self.at(s, an.get("a", "fin"))
                times.append((s.start + min(t0 + 0.9, (t0 + t1) / 2), s.data["id"]))
        times.sort()
        thumbs = []
        for t, sid in times:
            surf = self.frame(int(t * FPS))
            buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
            im = Image.fromarray(buf[:, :, [2, 1, 0]].copy())
            thumbs.append((t, sid, im))
        cols, tw = 4, 480
        th = tw * H // W
        rows = math.ceil(len(thumbs) / cols)
        sheet = Image.new("RGB", (cols * tw, rows * (th + 28)), (240, 240, 240))
        dr = ImageDraw.Draw(sheet)
        for i, (t, sid, im) in enumerate(thumbs):
            x, y = (i % cols) * tw, (i // cols) * (th + 28)
            sheet.paste(im.resize((tw, th)), (x, y + 28))
            dr.text((x + 6, y + 8), f"{t:6.1f}s  {sid}", fill=(0, 0, 0))
        sheet.save(outdir / "planche.jpg", quality=88)
        return [(t, sid) for t, sid, _ in thumbs]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("timeline", type=Path)
    ap.add_argument("--sortie", type=Path, required=True)
    ap.add_argument("--voix", type=Path, help="dossier des WAV de narration validés (un par séquence)")
    ap.add_argument("--apercu", action="store_true", help="encodage rapide")
    ap.add_argument("--sans-video", action="store_true", help="SRT, script minuté et contrôles seulement")
    a = ap.parse_args()
    m = Montage(a.timeline, a.voix)
    out = a.sortie
    out.mkdir(parents=True, exist_ok=True)
    nom = m.tl["nom_fichier"]
    m.write_srt(out / f"{nom}.srt")
    m.write_script_minute(out / f"{nom}-script-minute.csv")
    m.write_controle(out / "controle")
    wav = out / f"{nom}-voix.wav"
    has_voice = m.build_audio(wav)
    if not has_voice:
        wav.rename(out / f"{nom}-voix-en-attente.wav")
        wav = out / f"{nom}-voix-en-attente.wav"
    print(f"Durée : {m.total:.1f} s · voix : {'enregistrée' if has_voice else 'EN ATTENTE (silence)'}")
    if not a.sans_video:
        m.render(out / f"{nom}.mp4", wav, a.apercu)


if __name__ == "__main__":
    main()
