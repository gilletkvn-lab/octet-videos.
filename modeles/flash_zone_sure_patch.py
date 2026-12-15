"""Zone sûre TikTok pour le moteur des flashs (retour de Kevin, 15 déc. 2026 : texte coupé à droite).
TikTok recadre les côtés (~50 px) et pose ses icônes à droite (≈ 930-1080 px, entre 780 et 1450 px de haut).
Patch LOCAL, comme la couleur de la semaine : à lancer avant tout rendu FLASH INFO (aperçus compris),
puis `git checkout -- engine/` avant le commit (ne jamais commit engine/).
Usage : python3 -I modeles/flash_zone_sure_patch.py engine/flash.py
Effet : phrase et sources dans une colonne de 760 px (comme cyberflash.py depuis le 6 déc.),
boîtes du bas ≤ 760 px, tampon ≤ 800 px.
"""
import sys
f = sys.argv[1]
s = open(f, encoding="utf-8").read()
R = [
    ('cf.fit(d, s1, "Inter-Black.otf", 40, 900)', 'cf.fit(d, s1, "Inter-Black.otf", 40, 760)'),
    ('cf.fit(d, lab, "InterDisplay-Black.otf", 60, 900)', 'cf.fit(d, lab, "InterDisplay-Black.otf", 60, 700)'),
    ('w2 = min(W - 120, d.textlength(lab, font=f2) + 60)', 'w2 = min(760, d.textlength(lab, font=f2) + 60)'),
    ('1230, maxw=900, alpha', '1230, maxw=760, alpha'),
    ('int(190 + 80 * (1 - sa)), 940)', 'int(190 + 80 * (1 - sa)), 800)'),
    ('cf.ctext(d, sc["src"], F("Inter-Medium.otf", 32), 1420,', 'cf.ctext(d, sc["src"], cf.fit(d, sc["src"], "Inter-Medium.otf", 32, 760), 1420,'),
]
if "zone sûre" in s or 'maxw=760, alpha' in s:
    print("Zone sûre flash : déjà en place"); sys.exit()
for a, b in R:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(f, "w", encoding="utf-8").write(s)
print("Zone sûre flash : OK")
