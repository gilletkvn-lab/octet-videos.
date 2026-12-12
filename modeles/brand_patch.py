"""Pastille « nom de l'entreprise » aux couleurs de la marque (règle de Kevin, 11-12 déc. 2026).
Patch LOCAL du moteur, comme la couleur de la semaine : à lancer avant tout rendu,
puis `git checkout -- engine/` avant le commit (ne jamais commit engine/).
Usage : python3 -I modeles/brand_patch.py engine/cyberflash.py
Dans une scène news : "text"."fr"."brand" = nom court de l'entreprise ;
"brand_bg" / "brand_fg" = couleurs RVB de la marque ; "brand_ol" (optionnel) = contour si fond sombre.
"""
import sys
f = sys.argv[1]
s = open(f, encoding="utf-8").read()
old = '''    ctext(d, tx["label"], fit(d, tx["label"], "InterDisplay-SemiBold.otf", 54), 1010, COL["muted"], 255 * ia)'''
new = '''    if tx.get("brand"):
        bf = fit(d, tx["brand"], "InterDisplay-Black.otf", 62, 680)
        bw = d.textlength(tx["brand"], font=bf) + 50
        bg = tuple(sc.get("brand_bg", (255, 255, 255))); fg = tuple(sc.get("brand_fg", (0, 0, 0)))
        ol = tuple(sc["brand_ol"]) + (int(255 * ia),) if sc.get("brand_ol") else None
        d.rounded_rectangle([(W - bw) / 2, 1030 - 44, (W + bw) / 2, 1030 + 40], radius=22, fill=bg + (int(255 * ia),), outline=ol, width=4 if ol else 0)
        ctext(d, tx["brand"], bf, 1027, fg, 255 * ia)
    else:
        ctext(d, tx["label"], fit(d, tx["label"], "InterDisplay-SemiBold.otf", 54), 1010, COL["muted"], 255 * ia)'''
if 'tx.get("brand")' in s:
    print("Pastille marque : déjà en place")
else:
    assert old in s, "ligne label introuvable"
    open(f, "w", encoding="utf-8").write(s.replace(old, new))
    print("Pastille marque : OK")
