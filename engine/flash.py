#!/usr/bin/env python3
"""OCTET FLASH — Shorts TikTok style « flash info » (bandeaux rouges, lower third, ticker).

Usage : python3 -I engine/flash.py <episode.json> <out_dir> [--preview t1,t2,...]
Réutilise les briques de cyberflash.py (polices, texte riche, musique) sans le modifier.
Épisode : {"id", "date": "MER. 2 DÉC.", "time": "17 H 15", "ticker": "...", "scenes": [intro, news, outro]} (texte en français, sans clé de langue)
  intro : {"type":"intro","dur":1.5,"big":"...","sub":"..."}
  news  : {"type":"news","dur":9.0,"chip":"PAYS · ATTAQUE 03 H 10" (ou « RÉVÉLÉ 14 H 30 »),"stamp":"PIRATÉ" | "count_from"/"count_to"/"fmt"/"sep",
           "label":"...","line":"... **accent** ...","src":"Sources : ..."}
  outro : {"type":"outro","dur":3.0,"line":"... **?**","cta":"..."}
"""
import json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cyberflash as cf  # noqa: E402
from PIL import ImageDraw  # noqa: E402

W, H = cf.W, cf.H
RED = (226, 30, 48)
DARK = (12, 14, 22)
WHITE = (245, 246, 250)
F = cf.font
ease, prog, clamp = cf.ease_out, cf.prog, cf.clamp


def text(d, xy, s, f, col, a=255):
    cf.T(d, xy, s, font=f, fill=col + (int(a),))


def top_bar(d, t, ep, a=1.0):
    """Bandeau « FLASH INFO » + EN DIRECT + heure."""
    k = ease(prog(t, 0, .35)) * a
    if k <= 0: return
    y0, h = 250, 110
    w = W * k
    d.rectangle([0, y0, w, y0 + h], fill=RED + (int(255 * a),))
    d.polygon([(w, y0), (w + 40 * k, y0), (w, y0 + h)], fill=RED + (int(255 * a),))
    f = F("InterDisplay-BlackItalic.otf", 74)
    text(d, (60, y0 + 12), "FLASH INFO", f, WHITE, 255 * a * k)
    # EN DIRECT clignotant
    on = (t * 1.6) % 1 < .6
    fx = F("Inter-Bold.otf", 38)
    lbl = "EN DIRECT"
    lw = d.textlength(lbl, font=fx)
    x = W - 170 - lw
    if on:
        d.ellipse([x - 44, y0 + 40, x - 16, y0 + 68], fill=WHITE + (int(255 * a * k),))
    text(d, (x, y0 + 30), lbl, fx, WHITE, 255 * a * k)
    # heure, sous le bandeau
    ft = F("Inter-Bold.otf", 36)
    stamp = " · ".join(v for v in (ep.get("date", ""), ep.get("time", "")) if v)
    bw = 60 + d.textlength(stamp, font=ft) + 40
    d.rectangle([0, y0 + h, bw, y0 + h + 60], fill=DARK + (int(235 * a * k),))
    text(d, (60, y0 + h + 8), stamp, ft, WHITE, 255 * a * k)
    # balayage lumineux
    sx = ((t * 700) % (W + 600)) - 300
    d.polygon([(sx, y0), (sx + 60, y0), (sx + 20, y0 + h), (sx - 40, y0 + h)], fill=(255, 255, 255, int(45 * a * k)))


def ticker(d, t, ep, a=1.0):
    y0, h = 1500, 76
    d.rectangle([0, y0, W, y0 + h], fill=DARK + (int(240 * a),))
    d.rectangle([0, y0, 250, y0 + h], fill=RED + (int(255 * a),))
    msg = "   ●   ".join([ep.get("ticker", ""), "OCTET · CYBER FLASH", "ABONNE-TOI POUR LES PROCHAINS FLASHS"]) + "   ●   "
    f = F("Inter-Bold.otf", 38)
    mw = d.textlength(msg, font=f)
    off = (t * 190) % mw
    x = 260 - off
    while x < W:
        text(d, (x, y0 + 14), msg, f, WHITE, 230 * a)
        x += mw
    d.rectangle([0, y0, 250, y0 + h], fill=RED + (int(255 * a),))
    text(d, (34, y0 + 14), "DERNIÈRE", F("Inter-Black.otf", 38), WHITE, 255 * a)


def lower_third(d, t, sc, a):
    """Boîte rouge (pays · date) + boîte blanche (titre) + phrase."""
    k = ease(prog(t, .9, .45)) * a
    if k <= 0: return
    s1 = sc["chip"]
    f1 = cf.fit(d, s1, "Inter-Black.otf", 40, 900)
    w1 = d.textlength(s1, font=f1) + 60
    y = 890
    d.rectangle([60, y, 60 + w1 * k, y + 70], fill=RED + (int(255 * k),))
    if k > .6: text(d, (90, y + 10), s1, f1, WHITE, 255 * k)
    # boîte blanche avec le label
    f2 = F("InterDisplay-Black.otf", 60)
    lab = sc["label"].upper()
    f2 = cf.fit(d, lab, "InterDisplay-Black.otf", 60, 900)
    w2 = min(W - 120, d.textlength(lab, font=f2) + 60)
    kk = ease(prog(t, 1.1, .45)) * a
    d.rectangle([60, y + 70, 60 + w2 * kk, y + 170], fill=WHITE + (int(255 * kk),))
    if kk > .6: text(d, (90, y + 82), lab, f2, DARK, 255 * kk)
    # phrase détaillée
    cf.draw_rich(d, sc["line"], F("InterDisplay-Bold.otf", 54), 1230, maxw=900, alpha=int(255 * a),
                 accent="red", reveal=prog(t, 1.6, 2.0))


def big_number(d, t, sc, a):
    p = cf.ease_in_out(prog(t, .3, 2.0))
    if "count_to" in sc:
        v = int(round(sc["count_from"] + (sc["count_to"] - sc["count_from"]) * p))
        s = sc.get("fmt", "{}").format(v).replace(",", sc.get("sep", ","))
        cf.glitch_text(d, s, F("InterDisplay-Black.otf", 190), 690, WHITE, 255 * a * ease(prog(t, .2, .3)), t, .7)
    else:
        sa = ease(prog(t, .3, .25)) * a
        if sa <= 0: return
        f = cf.fit(d, sc["stamp"], "InterDisplay-BlackItalic.otf", int(190 + 80 * (1 - sa)), 940)
        w = d.textlength(sc["stamp"], font=f)
        d.rectangle([(W - w) / 2 - 40, 690 - f.size * .6, (W + w) / 2 + 40, 690 + f.size * .55], fill=RED + (int(255 * sa),))
        cf.ctext(d, sc["stamp"], f, 690, WHITE, 255 * sa, -10)


def sc_intro(d, t, dur, sc, ep):
    a = clamp((dur - t) / .2)
    # flash blanc puis plein écran rouge
    if t < .1:
        d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(255 * (1 - t / .1))))
    d.rectangle([0, 0, W, H], fill=RED + (int(235 * a),))
    for i in range(14):  # bandes diagonales qui défilent
        x = (i * 160 + t * 900) % (W + 600) - 300
        d.polygon([(x, 0), (x + 60, 0), (x - 340, H), (x - 400, H)], fill=(255, 255, 255, int(18 * a)))
    f = F("InterDisplay-BlackItalic.otf", 120)
    s = "FLASH INFO"
    sl = ease(prog(t, 0, .25))
    w = d.textlength(s, font=f)
    text(d, ((W - w) / 2 + (1 - sl) * -400, 600), s, f, WHITE, 255 * a * sl)
    d.rectangle([(W - w) / 2, 760, (W - w) / 2 + w * sl, 772], fill=WHITE + (int(255 * a),))
    cf.glitch_text(d, sc["big"], F("InterDisplay-Black.otf", 150), 930, WHITE, 255 * a * ease(prog(t, .15, .3)), t, 1.2)
    cf.draw_rich(d, sc["sub"], F("InterDisplay-Bold.otf", 64), 1110, alpha=int(255 * a), accent="amber", reveal=prog(t, .3, .5))


def sc_news(d, t, dur, sc, ep):
    a = min(ease(t / .25), clamp((dur - t) / .3))
    top_bar(d, t + 1, ep)
    big_number(d, t, sc, a)
    lower_third(d, t, sc, a)
    cf.ctext(d, sc["src"], F("Inter-Medium.otf", 32), 1420, cf.COL["muted"], 200 * a * ease(prog(t, 2.5, .5)))
    ticker(d, t, ep)


def sc_outro(d, t, dur, sc, ep):
    a = min(ease(t / .3), clamp((dur - t) / .6))
    top_bar(d, t + 10, ep)
    cf.draw_rich(d, sc["line"], F("InterDisplay-Black.otf", 86), 840, alpha=int(255 * a), accent="red", reveal=prog(t, .1, 1.0))
    ca = ease(prog(t, 1.0, .5)) * a
    f = F("InterDisplay-Bold.otf", 48)
    w = d.textlength(sc["cta"], font=f) + 80
    y = 1150
    d.rectangle([(W - w) / 2, y, (W + w) / 2, y + 96], fill=RED + (int(255 * ca),))
    cf.ctext(d, sc["cta"], f, y + 48, WHITE, 255 * ca)
    ticker(d, t + 9, ep)


def render_frame(ep, t):
    img = cf.draw_bg(t).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")
    acc = 0
    for sc in ep["scenes"]:
        if t < acc + sc["dur"] or sc is ep["scenes"][-1]:
            fn = {"intro": sc_intro, "news": sc_news, "outro": sc_outro}[sc["type"]]
            fn(d, t - acc, sc["dur"], sc, ep)
            break
        acc += sc["dur"]
    cf.draw_brand(d)
    return img.convert("RGB")


def main():
    ep_path, out_dir = sys.argv[1], sys.argv[2]
    ep = json.load(open(ep_path, encoding="utf-8"))
    ep.setdefault("mood", "dark")
    cf.BG = cf.make_bg()
    os.makedirs(out_dir, exist_ok=True)
    fps = ep.get("fps", 30)
    total = sum(s["dur"] for s in ep["scenes"])
    base = os.path.join(out_dir, ep["id"])
    if "--preview" in sys.argv:
        for x in [float(v) for v in sys.argv[sys.argv.index("--preview") + 1].split(",")]:
            render_frame(ep, x).save(f"{base}_t{x:05.1f}.png")
        return
    wav = base + ".wav"
    cf.synth_music(ep, total, wav)
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", wav,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-shortest", base + ".mp4"]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(round(total * fps))):
        p.stdin.write(render_frame(ep, i / fps).tobytes())
    p.stdin.close(); p.wait()
    os.remove(wav)
    print("OK", base + ".mp4", f"{total:.1f}s")


if __name__ == "__main__":
    main()
