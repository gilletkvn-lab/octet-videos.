"""Phrase de contexte sous la pastille de marque (règle de Kevin, 12 déc. 2026 : « c'est mieux, on garde »).
Patch LOCAL du moteur, comme la couleur de la semaine et brand_patch.py : à lancer avant tout rendu,
puis `git checkout -- engine/` avant le commit (ne jamais commit engine/).
Usage : python3 -I modeles/contexte_patch.py engine/cyberflash.py
Dans une scène news : "text"."fr"."ctx" = 1 phrase de contexte (≤ 3 lignes) affichée en blanc sous la pastille,
puis la "line" (le message fort, ≤ 2 lignes) en dessous.
"""
import sys
f = sys.argv[1]
s = open(f, encoding="utf-8").read()
old = '''    draw_rich(d, tx["line"], font("InterDisplay-Bold.otf", 56), 1180, maxw=760, alpha=int(255 * a), accent="red", reveal=prog(t, 1.0, 1.8))
    ctext(d, tx["src"], fit(d, tx["src"], "Inter-Medium.otf", 34), 1340, COL["muted"], 200 * a * ease_out(prog(t, 2.5, .5)))'''
new = '''    if tx.get("ctx"):
        fc = font("InterDisplay-Medium.otf", 44); fl = font("InterDisplay-Bold.otf", 56)
        hc = len(wrap_rich(tx["ctx"], fc, 760, d)[0]) * 44 * 1.18
        hl = len(wrap_rich(tx["line"], fl, 760, d)[0]) * 56 * 1.18
        y0 = 1092
        draw_rich(d, tx["ctx"], fc, y0 + hc / 2, maxw=760, alpha=int(225 * a), accent="cyan", reveal=prog(t, .5, 1.0))
        draw_rich(d, tx["line"], fl, y0 + hc + 22 + hl / 2, maxw=760, alpha=int(255 * a), accent="red", reveal=prog(t, 2.0, 1.5))
        ctext(d, tx["src"], fit(d, tx["src"], "Inter-Medium.otf", 30), min(1425, y0 + hc + 22 + hl + 40), COL["muted"], 200 * a * ease_out(prog(t, 3.0, .5)))
    else:
        draw_rich(d, tx["line"], font("InterDisplay-Bold.otf", 56), 1180, maxw=760, alpha=int(255 * a), accent="red", reveal=prog(t, 1.0, 1.8))
        ctext(d, tx["src"], fit(d, tx["src"], "Inter-Medium.otf", 34), 1340, COL["muted"], 200 * a * ease_out(prog(t, 2.5, .5)))'''
if 'tx.get("ctx")' in s:
    print("Contexte : déjà en place")
else:
    assert old in s, "bloc line/src introuvable"
    open(f, "w", encoding="utf-8").write(s.replace(old, new))
    print("Contexte : OK")
