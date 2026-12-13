#!/usr/bin/env python3
"""OCTET CYBER FLASH — moteur de rendu automatique de Shorts (9:16).

Usage : python3 render.py <episode.json> <lang> <out_dir> [--preview t1,t2,...]
Entrée : un épisode JSON (scènes typées + textes par langue).
Sortie : MP4 1080x1920 30 fps H.264/AAC + couverture PNG.
"""
import json, math, os, subprocess, sys, wave  # noqa
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FD = "/usr/share/fonts/opentype/inter/"
COL = {
    "bg0": (8, 11, 22), "bg1": (18, 24, 46), "grid": (255, 255, 255),
    "text": (242, 245, 250), "muted": (138, 147, 166),
    "cyan": (61, 224, 255), "amber": (255, 181, 71), "red": (255, 77, 94),
}
_font_cache = {}

def font(name, size):
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(FD + name, size)
    return _font_cache[key]

# ---------- easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp(x); return 4*x*x*x if x < .5 else 1 - (-2*x + 2) ** 3 / 2
def prog(t, start, dur): return clamp((t - start) / dur)

def mix(c1, c2, a):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * a) for i in range(3))

# ---------- background ----------
def make_bg():
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(0, 1, W)[None, :]
    g = np.exp(-(((x - .5) ** 2) / .25 + ((y - .42) ** 2) / .18))
    arr = np.zeros((H, W, 3), np.float32)
    for i in range(3):
        arr[..., i] = COL["bg0"][i] + (COL["bg1"][i] - COL["bg0"][i]) * g
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))

BG = None

def draw_bg(t):
    img = BG.copy()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    step = 90
    off = (t * 12) % step
    for gx in np.arange(-step, W + step, step):
        d.line([(gx + off, 0), (gx + off, H)], fill=(255, 255, 255, 10), width=1)
    for gy in np.arange(-step, H + step, step):
        d.line([(0, gy + off), (W, gy + off)], fill=(255, 255, 255, 10), width=1)
    img = Image.alpha_composite(img.convert("RGBA"), ov)
    return img

def draw_brand(d, alpha=255):
    # icône : 8 bits (2 rangées de 4)
    x0, y0, s, g = 70, 150, 14, 5
    for i in range(8):
        r, c = divmod(i, 4)
        on = i in (0, 2, 3, 5, 6)
        col = COL["cyan"] + (alpha if on else int(alpha * .25),)
        d.rectangle([x0 + c*(s+g), y0 + r*(s+g), x0 + c*(s+g) + s, y0 + r*(s+g) + s], fill=col)
    T(d, (x0 + 4*(s+g) + 14, y0 - 6), "OCTET", font=font("InterDisplay-Bold.otf", 40), fill=COL["text"] + (alpha,))

def T(d, xy, s, font=None, fill=None):
    """Texte avec vraie opacité (Pillow ignore l'alpha de l'encre pour le texte)."""
    a = fill[3] if len(fill) == 4 else 255
    if a <= 0: return
    if a >= 255:
        d.text(xy, s, font=font, fill=tuple(fill[:3])); return
    x0, y0, x1, y1 = [int(v) for v in d.textbbox(xy, s, font=font)]
    m = Image.new("L", (x1 - x0 + 6, y1 - y0 + 6), 0)
    ImageDraw.Draw(m).text((xy[0] - x0 + 3, xy[1] - y0 + 3), s, font=font, fill=int(a))
    d._image.paste(Image.new("RGB", m.size, tuple(fill[:3])), (x0 - 3, y0 - 3), m)

# ---------- texte riche (**accent**) ----------
def tokens(s):
    """Mots = listes de morceaux (texte, accent). La ponctuation isolée est collée au mot précédent."""
    words, acc = [], False
    for part in s.split("**"):
        for w in part.split():
            if words and all(c in ".,!?;:" for c in w):
                words[-1].append((w, acc))
            else:
                words.append([(w, acc)])
        acc = not acc
    return words

def wlen(d, word, fnt): return sum(d.textlength(t, font=fnt) for t, _ in word)

def wrap_rich(s, fnt, maxw, d):
    lines, cur, curw = [], [], 0
    sp = d.textlength(" ", font=fnt)
    for word in tokens(s):
        ww = wlen(d, word, fnt)
        add = ww if not cur else curw + sp + ww
        if cur and add > maxw:
            lines.append((cur, curw)); cur, curw = [word], ww
        else:
            cur.append(word); curw = add
    if cur: lines.append((cur, curw))
    return lines, sp

def draw_rich(d, s, fnt, cy, maxw=760, alpha=255, accent="cyan", lh=1.18, reveal=1.0):
    lines, sp = wrap_rich(s, fnt, maxw, d)
    size = fnt.size
    total = len(lines) * size * lh
    y = cy - total / 2
    nwords = sum(len(l) for l, _ in lines); k = 0
    for words, lw in lines:
        x = (W - lw) / 2
        for word in words:
            wa = clamp(reveal * nwords - k) if reveal < 1 else 1.0
            a = int(alpha * wa); dy = (1 - ease_out(wa)) * 24
            for t, acc in word:
                T(d, (x, y + dy), t, font=fnt, fill=(COL[accent] if acc else COL["text"]) + (a,))
                x += d.textlength(t, font=fnt)
            x += sp; k += 1
        y += size * lh
    return cy + total / 2

def ctext(d, s, fnt, cy, col, alpha=255, dy=0):
    w = d.textlength(s, font=fnt)
    T(d, ((W - w) / 2, cy - fnt.size / 2 + dy), s, font=fnt, fill=col + (int(alpha),))

# ---------- scènes ----------
def scene_alpha(t, dur, fin=.35, fout=.3):
    return min(ease_out(t / fin), clamp((dur - t) / fout))

def sc_outro(d, t, dur, tx, img):
    a = min(ease_out(t / .35), clamp((dur - t) / .8))
    draw_rich(d, tx["line"], font("InterDisplay-Bold.otf", 84), 800, alpha=int(255*a), accent="amber", reveal=prog(t, .1, 1.3))
    ca = ease_out(prog(t, 1.8, .6)) * a
    f = font("InterDisplay-SemiBold.otf", 50)
    w = d.textlength(tx["cta"], font=f) + 80
    y = 1180 + (1-ca)*20
    d.rounded_rectangle([(W-w)/2, y, (W+w)/2, y + 100], radius=50, outline=COL["cyan"] + (int(255*ca),), width=4)
    ctext(d, tx["cta"], f, y + 50, COL["text"], 255*ca)


def fit(d, s, name, size, maxw=760):
    f = font(name, size)
    while d.textlength(s, font=f) > maxw and size > 24:
        size -= 6; f = font(name, size)
    return f

def glitch_text(d, s, fnt, cy, col, alpha, t, strength=1.0):
    """Texte avec décalage RGB façon « glitch »."""
    fnt = fit(d, s, fnt.path.split("/")[-1], fnt.size)
    j = strength * (6 if int(t * 12) % 5 == 0 else 2)
    w = d.textlength(s, font=fnt)
    x = (W - w) / 2; y = cy - fnt.size / 2
    T(d, (x - j, y), s, font=fnt, fill=COL["red"] + (int(alpha * .7),))
    T(d, (x + j, y), s, font=fnt, fill=COL["cyan"] + (int(alpha * .7),))
    T(d, (x, y), s, font=fnt, fill=col + (int(alpha),))

def chip(d, s, cy, col, alpha):
    f = font("Inter-Bold.otf", 40)
    w = d.textlength(s, font=f) + 60
    d.rounded_rectangle([(W - w) / 2, cy - 36, (W + w) / 2, cy + 36], radius=36,
                        fill=col + (int(40 * alpha / 255),), outline=col + (int(alpha),), width=3)
    ctext(d, s, f, cy, col, alpha, -4)

def sc_intro(d, t, dur, tx, img):
    # Revue du 7 déc. 2026 : la 1re image doit être PLEINE (accroche lisible dès t = 0),
    # car TikTok/Instagram la montrent avant tout mouvement ; plus de fondu d'entrée.
    a = clamp((dur - t) / .3)
    chip(d, tx["tag"], 640, COL["red"], 255 * a)
    # Accroche trop longue pour une ligne : on la coupe en 2 lignes au lieu de la rétrécir
    # (avant, « Ton dossier médical exposé ? » sortait plus petit que le sous-titre).
    big, gs = tx["big"], (1.5 if t < 1 else .6)
    one = fit(d, big, "InterDisplay-Black.otf", 170)
    words = big.split()
    if one.size >= 140 or len(words) < 2:
        rows, fb = [big], one
    else:
        f170 = font("InterDisplay-Black.otf", 170)
        cut = min(range(1, len(words)), key=lambda k: abs(d.textlength(" ".join(words[:k]), font=f170) - d.textlength(" ".join(words[k:]), font=f170)))
        rows = [" ".join(words[:cut]), " ".join(words[cut:])]
        fb = font("InterDisplay-Black.otf", min(fit(d, r, "InterDisplay-Black.otf", 170).size for r in rows))
    fs = font("InterDisplay-SemiBold.otf", 70)
    big_h = len(rows) * fb.size * 1.1
    sub_h = len(wrap_rich(tx["sub"], fs, 760, d)[0]) * fs.size * 1.18
    top = max(700, 990 - (big_h + 50 + sub_h) / 2)
    for k, r in enumerate(rows):
        glitch_text(d, r, fb, top + fb.size * 1.1 * (k + .5), COL["text"], 255 * a, t, gs)
    draw_rich(d, tx["sub"], fs, top + big_h + 50 + sub_h / 2, alpha=int(255 * a), reveal=1.0)
    # lignes de scan
    for i in range(6):
        yy = (t * 900 + i * 330) % H
        d.rectangle([0, yy, W, yy + 2], fill=COL["red"] + (int(40 * a),))

def icon_fridge(d, cx, cy, p, a, t):
    # frigo
    d.rounded_rectangle([cx - 150, cy - 210, cx + 30, cy + 210], radius=22, outline=COL["text"] + (int(200 * a),), width=6)
    d.line([cx - 150, cy - 60, cx + 30, cy - 60], fill=COL["text"] + (int(200 * a),), width=6)
    d.rectangle([cx + 5, cy - 170, cx + 15, cy - 100], fill=COL["text"] + (int(200 * a),))
    d.rectangle([cx + 5, cy - 20, cx + 15, cy + 80], fill=COL["text"] + (int(200 * a),))
    # thermomètre
    tx_ = cx + 130
    d.rounded_rectangle([tx_ - 24, cy - 200, tx_ + 24, cy + 150], radius=24, outline=COL["text"] + (int(200 * a),), width=5)
    d.ellipse([tx_ - 48, cy + 120, tx_ + 48, cy + 216], fill=mix(COL["cyan"], COL["red"], p) + (int(255 * a),))
    top = cy + 140 - 320 * (0.12 + 0.88 * p)
    d.rounded_rectangle([tx_ - 12, top, tx_ + 12, cy + 150], radius=12, fill=mix(COL["cyan"], COL["red"], p) + (int(255 * a),))
    # chaleur
    if p > .6:
        for k in range(3):
            x = cx - 110 + k * 55; ph = t * 4 + k
            pts = [(x + 10 * math.sin(ph + j * .9), cy - 235 - j * 14) for j in range(4)]
            d.line(pts, fill=COL["red"] + (int(200 * a * (p - .6) / .4),), width=5)

def icon_ai(d, cx, cy, p, a, t):
    c = COL["cyan"] + (int(230 * a),)
    d.line([cx, cy - 190, cx, cy - 140], fill=c, width=6)
    d.ellipse([cx - 16, cy - 214, cx + 16, cy - 182], fill=COL["red"] + (int(255 * a * (.5 + .5 * math.sin(t * 8))),))
    d.rounded_rectangle([cx - 150, cy - 140, cx + 150, cy + 90], radius=40, outline=c, width=7)
    blink = 1 if (t % 2.2) > .12 else .15
    for ex in (-60, 60):
        d.rounded_rectangle([cx + ex - 26, cy - 50 - 26 * blink, cx + ex + 26, cy - 50 + 26 * blink], radius=12, fill=COL["red"] + (int(255 * a),))
    d.line([cx - 50, cy + 30, cx + 50, cy + 30], fill=c, width=6)
    # cartes qui s'envolent
    for k in range(7):
        u = (t * .55 + k / 7) % 1
        x = cx + 180 + u * 260 - 40; y = cy + 60 - u * 260 + 40 * math.sin(k * 2.1)
        al = int(255 * a * p * math.sin(u * math.pi))
        d.rounded_rectangle([x, y, x + 110, y + 70], radius=10, fill=COL["amber"] + (al,))
        d.rectangle([x, y + 16, x + 110, y + 28], fill=COL["bg0"] + (al,))

def icon_gov(d, cx, cy, p, a, t):
    c = COL["text"] + (int(200 * a),)
    d.polygon([(cx - 220, cy - 80), (cx, cy - 200), (cx + 220, cy - 80)], outline=c, width=6)
    d.line([cx - 220, cy - 80, cx + 220, cy - 80], fill=c, width=6)
    for k in range(5):
        x = cx - 170 + k * 85
        d.rectangle([x - 14, cy - 60, x + 14, cy + 140], outline=c, width=5)
    d.rectangle([cx - 240, cy + 150, cx + 240, cy + 180], outline=c, width=6)


def icon_cloud(d, cx, cy, p, a, t):
    c = COL["cyan"] + (int(230 * a),)
    # nuage (3 cercles + base)
    for (ox, oy, r) in ((-110, 10, 90), (0, -50, 120), (110, 10, 90)):
        d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r], outline=c, width=7)
    d.rectangle([cx - 160, cy + 20, cx + 160, cy + 98], fill=COL["bg0"] + (255,))
    d.rounded_rectangle([cx - 200, cy + 10, cx + 200, cy + 100], radius=45, outline=c, width=7)
    d.rectangle([cx - 150, cy - 20, cx + 150, cy + 93], fill=COL["bg1"] + (255,))
    # alerte
    pulse = .5 + .5 * math.sin(t * 7)
    al = int(255 * a * min(1, p * 2))
    d.polygon([(cx, cy - 70), (cx - 70, cy + 60), (cx + 70, cy + 60)], fill=COL["red"] + (al,))
    d.rectangle([cx - 7, cy - 30, cx + 7, cy + 20], fill=COL["bg0"] + (al,))
    d.ellipse([cx - 8, cy + 30, cx + 8, cy + 46], fill=COL["bg0"] + (al,))
    r = 200 + 18 * pulse
    d.ellipse([cx - r, cy - r + 20, cx + r, cy + r + 20], outline=COL["red"] + (int(70 * a * p),), width=3)

def icon_gift(d, cx, cy, p, a, t):
    al = int(255 * a)
    for k, (dx, dy, rot) in enumerate(((-90, 20, -8), (90, -10, 8))):
        w, h = 300, 190
        card = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        col = COL["amber"] if k else COL["cyan"]
        cd.rounded_rectangle([10, 10, w + 10, h + 10], radius=22, fill=col + (al,))
        cd.rectangle([10 + w * .62, 10, 10 + w * .62 + 26, h + 10], fill=COL["bg0"] + (int(al * .5),))
        cd.rectangle([10, 10 + h * .45, w + 10, 10 + h * .45 + 26], fill=COL["bg0"] + (int(al * .5),))
        card = card.rotate(rot + 4 * math.sin(t * 2 + k), expand=True, resample=Image.BICUBIC)
        d._image.paste(card, (int(cx + dx - card.width / 2), int(cy + dy - card.height / 2)), card)
    # cadenas rouge
    la = int(255 * a * ease_out(clamp((p - .3) / .4)))
    if la > 0:
        x0, y0 = cx + 120, cy + 40
        d.arc([x0 - 45, y0 - 95, x0 + 45, y0 - 5], 180, 360, fill=COL["red"] + (la,), width=14)
        d.rounded_rectangle([x0 - 65, y0 - 50, x0 + 65, y0 + 60], radius=14, fill=COL["red"] + (la,))
        d.ellipse([x0 - 12, y0 - 10, x0 + 12, y0 + 14], fill=COL["bg0"] + (la,))

def sc_news(d, t, dur, tx, img, sc):
    a = scene_alpha(t, dur)
    chip(d, tx["chip"], 330, COL["red"], 255 * a * ease_out(prog(t, 0, .35)))
    T(d, (W - 150, 330), f"{sc['n']}/{sc.get('of', 3)}", font=font("InterDisplay-Bold.otf", 44), fill=COL["muted"] + (int(255 * a),))
    p = ease_in_out(prog(t, .3, 1.6))
    ia = ease_out(prog(t, .2, .5)) * a
    {"fridge": icon_fridge, "ai": icon_ai, "gov": icon_gov, "cloud": icon_cloud, "gift": icon_gift}[sc["icon"]](d, W / 2, 620, p, ia, t)
    big_f = font("InterDisplay-Black.otf", 150)
    if "count_to" in sc:
        v = sc["count_from"] + (sc["count_to"] - sc["count_from"]) * p
        v = int(round(v))
        txt = tx.get("fmt", sc.get("count_fmt", "{}")).format(v).replace(",", tx.get("sep", ","))
        if "count_fmt" in sc: txt = sc["count_fmt"].format(v)
        glitch_text(d, txt, big_f, 900, COL["red"] if sc["icon"] != "ai" else COL["amber"], 255 * ia, t, .5)
    else:
        sa = ease_out(prog(t, .6, .25))
        if sa > 0:
            f = fit(d, tx["stamp"], "InterDisplay-Black.otf", int(150 + 60 * (1 - sa)), 760)
            w = d.textlength(tx["stamp"], font=f)
            d.rounded_rectangle([(W - w) / 2 - 30, 900 - f.size * .62, (W + w) / 2 + 30, 900 + f.size * .52], radius=16,
                                outline=COL["red"] + (int(255 * a * sa),), width=8)
            ctext(d, tx["stamp"], f, 900, COL["red"], 255 * a * sa, -8)
    ctext(d, tx["label"], fit(d, tx["label"], "InterDisplay-SemiBold.otf", 54), 1010, COL["muted"], 255 * ia)
    draw_rich(d, tx["line"], font("InterDisplay-Bold.otf", 56), 1180, maxw=760, alpha=int(255 * a), accent="red", reveal=prog(t, 1.0, 1.8))
    ctext(d, tx["src"], fit(d, tx["src"], "Inter-Medium.otf", 34), 1340, COL["muted"], 200 * a * ease_out(prog(t, 2.5, .5)))

def render_frame(ep, lang, t):
    img = draw_bg(t).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")  # mode RGBA = vrai mélange alpha
    acc = 0
    for sc in ep["scenes"]:
        if t < acc + sc["dur"] or sc is ep["scenes"][-1]:
            lt = t - acc; tx = sc["text"][lang]; typ = sc["type"]
            if typ == "outro": sc_outro(d, lt, sc["dur"], tx, img)
            elif typ == "intro": sc_intro(d, lt, sc["dur"], tx, img)
            elif typ == "news": sc_news(d, lt, sc["dur"], tx, img, sc)
            break
        acc += sc["dur"]
    draw_brand(d)
    return img.convert("RGB")

# ---------- musique ----------
SR = 44100

def note(m): return 440 * 2 ** ((m - 69) / 12)

def day_index(ep):
    """Jour de la vidéo (depuis le 30 nov. 2026), lu dans l'id (cyberflash_AAAAMMJJ, flash_AAAAMMJJ_HHMM…)."""
    import datetime, re
    m = re.search(r"(20\d\d)(\d\d)(\d\d)", ep.get("id", ""))
    if not m: return 0
    try:
        d = datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return 0
    return (d - datetime.date(2026, 11, 30)).days

def synth_music(ep, total, path, seed=7):
    """Musique conçue pour les haut-parleurs de téléphone : l'essentiel de l'énergie entre 200 Hz et 5 kHz.

    SON CONTINU (demande de Kevin, 13 déc. 2026) : toutes les vidéos (vidéo du jour ET flashs) jouent le même
    morceau sans fin, dans la même tonalité (la mineur) et au même tempo (~100-104 BPM). Chaque vidéo
    COMMENCE et FINIT sur l'accord de la mineur, plein régime, sans fondu d'entrée ni de sortie, et dure un
    nombre entier de mesures : que la personne fasse défiler le profil vers le haut ou vers le bas (ou que la
    vidéo boucle), la vidéo suivante enchaîne en accord, sur le temps, au lieu de repartir d'une intro.
    Ce qui se passe AU MILIEU change d'un jour à l'autre (suite d'accords, motif d'arpège) : c'est une suite
    du même morceau, pas une bande qui recommence. Le champ "mood" n'a plus d'effet sur la musique."""
    rng = np.random.default_rng(seed)
    n = int(total * SR); t = np.arange(n) / SR
    out = np.zeros((n, 2))
    nbars = max(2, int(round(total / 2.353)))          # ≈ 102 BPM, nombre entier de mesures
    bar = total / nbars; beat = bar / 4
    AM, F, C, G, DM, E, EM = ([57, 60, 64, 69], [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67],
                              [50, 53, 57, 62], [52, 56, 59, 64], [52, 55, 59, 64])
    day = day_index(ep)
    phrases = [[F, C, G], [F, DM, E], [C, G, F], [DM, F, G], [F, G, EM], [C, F, E], [DM, G, C]]
    ph = phrases[day % len(phrases)]
    bars = [([AM] + ph)[i % 4] for i in range(nbars)]
    bars[-1] = AM                                       # fin sur la mineur…
    if nbars >= 3: bars[-2] = E                         # …après une cadence (mi majeur → la mineur)
    arps = [[0, 1, 2, 3, 2, 1, 3, 2], [0, 2, 1, 3, 0, 2, 3, 1], [3, 2, 1, 0, 1, 2, 3, 2],
            [0, 1, 3, 1, 2, 1, 3, 1], [0, 3, 2, 3, 1, 3, 2, 3]]
    arp = arps[(day * 3) % len(arps)]
    def saw(f, tt, ph=0.0, nh=8):
        return sum(np.sin(2*np.pi*f*k*tt + ph*k) / k for k in range(1, nh + 1))
    seg = bar
    for i in range(nbars):
        s0 = i * seg; ch = bars[i]
        a, b = int(s0 * SR), min(n, int((s0 + seg + 1.2) * SR))
        if a >= n: break
        tt = np.arange(b - a) / SR
        att = 1.0 if i == 0 else np.minimum(tt / 0.6, 1)   # 1re mesure déjà « en route »
        rel = np.clip((seg + 1.2 - tt) / 1.2, 0, 1) if i < nbars - 1 else 1.0
        env = att * rel
        # nappe (médiums, riche en harmoniques)
        for m in ch:
            for det, pan in ((-0.08, .3), (0.08, .7)):
                f = note(m + 12) * 2 ** (det / 12)
                sig = saw(f, tt, rng.uniform(0, 6.28), 6) * env * 0.022
                out[a:b, 0] += sig * (1 - pan); out[a:b, 1] += sig * pan
        # basse audible sur téléphone (fondamentale + harmoniques)
        f = note(ch[0] - 12)
        bs = (0.35*np.sin(2*np.pi*f*tt) + 0.5*np.sin(4*np.pi*f*tt) + 0.35*np.sin(6*np.pi*f*tt) + 0.2*np.sin(8*np.pi*f*tt)) * env * 0.09
        out[a:b] += bs[:, None]
    # arpège pincé (aigus, porte l'énergie sur mobile)
    start = 0.0                                          # son continu : tout tourne dès la 1re image
    step = beat / 2; k = 0; s = start
    while s < total - 1e-6:
        ch = bars[min(nbars - 1, int(s / seg + 1e-9))]
        m = ch[arp[k % 8]] + 24
        a = int(s * SR); L = int(.35 * SR); b = min(n, a + L)
        tt = np.arange(b - a) / SR
        f = note(m)
        pl = (np.sin(2*np.pi*f*tt) + .5*np.sin(4*np.pi*f*tt) + .25*np.sin(6*np.pi*f*tt)) * np.exp(-tt * 9) * 0.075
        pan = .35 if k % 2 else .65
        out[a:b, 0] += pl * (1 - pan); out[a:b, 1] += pl * pan
        k += 1; s += step
    # pulsation : kick avec attaque (clic) + charleston
    nb = int(round((total - start) / beat))
    for i in range(nb):
        s = start + i * beat
        a = int(s * SR); L = int(.22 * SR); b = min(n, a + L)
        tt = np.arange(b - a) / SR
        fr = 90 + 160 * np.exp(-tt * 35)
        kk = np.sin(2*np.pi*np.cumsum(fr)/SR) * np.exp(-tt * 16) * 0.22
        clk = np.diff(rng.standard_normal(b - a), prepend=0) * np.exp(-tt * 300) * 0.12
        out[a:b] += (kk + clk)[:, None]
        h0 = int((s + beat/2) * SR); hL = int(.05 * SR); h1 = min(n, h0 + hL)
        if h0 < n:
            nz = np.diff(rng.standard_normal(h1 - h0), prepend=0)
            out[h0:h1] += (nz * np.exp(-np.arange(h1-h0)/SR * 80) * 0.06)[:, None]
    # transitions : impact médium + souffle
    acc = 0
    for sc in ep["scenes"][:-1]:
        acc += sc["dur"]
        a = int(acc * SR); b = min(n, a + int(.9 * SR)); tt = np.arange(b - a) / SR
        boom = (np.sin(2*np.pi*(110 + 220*np.exp(-tt*10))*tt) + .4*np.sin(2*np.pi*(330 + 330*np.exp(-tt*10))*tt)) * np.exp(-tt * 6) * 0.18
        out[a:b] += boom[:, None]
        w0 = max(0, a - int(.5 * SR)); wn = np.diff(rng.standard_normal(a - w0), prepend=0)
        wn = wn * np.linspace(0, 1, a - w0) ** 2 * 0.05
        out[w0:a] += wn[:, None]
    # pas de fondu (son continu) : seulement 10 ms aux bords pour éviter un clic
    fade_in = np.minimum(t / .01, 1); fade_out = np.clip((total - t) / .01, 0, 1)
    out *= (fade_in * fade_out)[:, None]
    out /= max(1e-9, np.abs(out).max()) / 0.89
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm.tobytes())

# ---------- pipeline ----------
def main():
    global BG
    ep_path, lang, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    ep = json.load(open(ep_path, encoding="utf-8"))
    BG = make_bg()
    os.makedirs(out_dir, exist_ok=True)
    fps = ep.get("fps", 30)
    total = sum(s["dur"] for s in ep["scenes"])
    base = os.path.join(out_dir, f"{ep['id']}_{lang}")
    if "--preview" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")]
        for x in ts:
            render_frame(ep, lang, x).save(f"{base}_t{x:05.1f}.png")
        return
    wav = base + ".wav"
    synth_music(ep, total, wav)
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-i", wav,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
           "-af", "highpass=f=90,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-shortest", base + ".mp4"]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    nf = int(round(total * fps))
    cover_t = ep["scenes"][0]["dur"] + min(5.0, ep["scenes"][1]["dur"] - .5)
    for i in range(nf):
        tt = i / fps
        fr = render_frame(ep, lang, tt)
        if abs(tt - cover_t) < 0.5 / fps:
            fr.save(base + "_cover.png")
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    os.remove(wav)
    print("OK", base + ".mp4", f"{total:.1f}s", nf, "frames")

if __name__ == "__main__":
    main()
