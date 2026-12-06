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
    for word in s.split():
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
        self.draw_seg(ctx, s, t - s.start)
        # fondu enchaîné court avec la séquence précédente
        xf = float(s.data.get("fondu", 0.35))
        lt = t - s.start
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
        self.draw_logo(ctx, 430, 540, 520 * (0.94 + 0.06 * a1), a1)
        a2 = ease((lt - 0.4) / 0.8)
        x = 800 + 40 * (1 - a2)
        set_font(ctx, 30, bold=True)
        ctx.set_source_rgba(*TURQ, a2)
        ctx.move_to(x, 380)
        ctx.show_text(d["surtitre"])
        set_font(ctx, 84, bold=True)
        ctx.set_source_rgba(*WHITE, a2)
        y = 480
        for line in wrap(ctx, d["titre"], 1000):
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
        set_font(ctx, 32, bold=True)
        ctx.set_source_rgba(*GOLD, a)
        ctx.move_to(262, 380)
        ctx.show_text(d.get("surtitre", ""))
        set_font(ctx, 66, bold=True)
        ctx.set_source_rgba(*WHITE, a)
        y = 470
        for line in wrap(ctx, d["texte"], 1480):
            ctx.move_to(262, y)
            ctx.show_text(line)
            y += 84
        if d.get("detail"):
            set_font(ctx, 38)
            ctx.set_source_rgba(0.85, 0.92, 0.95, ease((lt - 0.5) / 0.6))
            for line in wrap(ctx, d["detail"], 1480):
                y += 10
                ctx.move_to(262, y + 20)
                ctx.show_text(line)
                y += 52
        ctx.set_source_rgba(*TURQ, a)
        ctx.rectangle(220, 300, 8, y - 260)
        ctx.fill()
        if d.get("compte_a_rebours"):
            rem = max(0, s.dur - lt)
            set_font(ctx, 30)
            ctx.set_source_rgba(*TURQ, a)
            ctx.move_to(220, 920)
            ctx.show_text(f"{math.ceil(rem)} s")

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

    # ---- schéma animé (gestes non capturés) : grille stylisée Actu-Basics, jamais une fausse interface Excel
    @staticmethod
    def _ref(ref):
        m = re.fullmatch(r"([A-Z]+)(\d+)", ref)
        col = 0
        for ch in m.group(1):
            col = col * 26 + ord(ch) - 64
        return col - 1, int(m.group(2)) - 1

    def draw_schema(self, ctx, s, lt):
        d = s.data
        txt = self.tl["textes"]
        self.bg(ctx, lt, grid=False)
        ncol, nrow = int(d.get("colonnes", 6)), int(d.get("lignes", 6))
        cw, ch = float(d.get("largeur_cellule", 170)), float(d.get("hauteur_cellule", 62))
        hw, hh = 64, 46
        gw, gh = hw + ncol * cw, hh + nrow * ch
        x0, y0 = (W - gw) / 2, 350 + max(0, (600 - gh) / 2)
        # états successifs
        etats = d["etats"]
        cur, prev, t_cur = etats[0], None, 0.0
        for e in etats[1:]:
            te = self.at(s, e["a"])
            if lt >= te:
                prev, cur, t_cur = cur, {**cur, **e}, te
        k = ease((lt - t_cur) / 0.5) if prev else 1.0
        a_in = ease(lt / 0.5)
        # étiquette « Schéma »
        set_font(ctx, 26, bold=True)
        ctx.set_source_rgba(*GOLD, a_in)
        ctx.move_to(90, 100)
        ctx.show_text(txt.get("schema", "SCHÉMA"))
        if d.get("titre"):
            set_font(ctx, 44, bold=True)
            ctx.set_source_rgba(*WHITE, a_in)
            ctx.move_to(90, 160)
            ctx.show_text(d["titre"])
        # cartouches zone de nom / barre de formule
        def pill(x, y, w, label, value, hl):
            ctx.save()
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
            set_font(ctx, 36, bold=True)
            ctx.set_source_rgba(*WHITE, a_in)
            ctx.move_to(x + 20, y + 47)
            ctx.show_text(value or "")
            ctx.restore()
        if d.get("zone_nom", True):
            pill(x0, 215, 230, txt.get("zone_nom", "Zone de nom"), cur.get("zone_nom", ""), cur.get("hl") == "zone_nom")
        if d.get("barre_formule", True):
            pill(x0 + 260, 215, gw - 260, txt.get("barre_formule", "Barre de formule"), cur.get("formule", ""),
                 cur.get("hl") == "formule")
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
        for j in range(nrow):
            N = str(r0 + j + 1)
            hl = (r0 + j) in sel_rows or str(cur.get("ligne")) == N
            ctx.set_source_rgba(*(TURQ if hl else NAVY), a_in)
            e = ctx.text_extents(N)
            ctx.move_to(x0 + hw / 2 - e.x_advance / 2, y0 + hh + j * ch + ch / 2 + 9)
            ctx.show_text(N)

        def cell_rect(ref):
            c, r = self._ref(ref)
            return x0 + hw + (c - c0) * cw, y0 + hh + (r - r0) * ch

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
        # valeurs
        set_font(ctx, 30)
        for ref, v in (cur.get("valeurs") or {}).items():
            x, y = cell_rect(ref)
            ctx.set_source_rgba(*NAVY, a_in)
            vs = str(v)
            e = ctx.text_extents(vs)
            num = bool(re.fullmatch(r"[-\d.,  %€]+", vs))
            ctx.move_to(x + (cw - e.x_advance - 14 if num else 14), y + ch / 2 + 11)
            ctx.show_text(vs)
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
        ctx.restore()
        # légende de l'état
        if cur.get("note"):
            lb_a = ease((lt - t_cur) / 0.4) if prev else a_in
            draw_label(ctx, W / 2, y0 + gh + 40, cur["note"], lb_a, size=34, anchor="tc")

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
            return best[1]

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
