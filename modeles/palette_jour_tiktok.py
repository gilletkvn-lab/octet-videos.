"""Couleur du JOUR pour la vidéo TikTok FLASH INFO (demande de Kevin, 15 déc. 2026 :
« tu changes la couleur de fond tous les jours pour colorer le profil »).
YouTube et Instagram gardent la couleur de la SEMAINE (palette.py) ; TikTok change chaque jour.
Patch LOCAL : à lancer APRÈS le rendu de l'épisode normal et AVANT tout rendu FLASH INFO (aperçus compris),
puis `git checkout -- engine/` avant le commit (ne jamais commit engine/).
Usage : python3 -I modeles/palette_jour_tiktok.py engine/cyberflash.py AAAA-MM-JJ
(flash.py reprend les couleurs de cyberflash.py ; les bandeaux rouges FLASH INFO restent rouges.)
"""
import datetime, os, re, shutil, sys
P = [  # (nom, bg0, bg1, accent, amber) ; deux jours de suite n'ont jamais la même couleur
 ("Or",              (18,14,4),  (76,58,10),  (255,210,40),  (255,222,60)),
 ("Violet néon",     (14,7,28),  (62,26,108), (186,120,255), (214,160,255)),
 ("Bleu roi",        (4,10,30),  (16,44,120), (90,160,255),  (150,200,255)),
 ("Vert matrix",     (4,16,10),  (12,66,40),  (57,255,136),  (190,255,80)),
 ("Rose électrique", (22,5,16),  (88,18,62),  (255,92,200),  (255,150,215)),
 ("Turquoise",       (3,20,22),  (8,78,80),   (40,235,210),  (150,255,235)),
 ("Cyan nuit",       (8,11,22),  (18,24,46),  (61,224,255),  (255,181,71)),
]
d = sys.argv[2] if len(sys.argv) > 2 else None
day = datetime.date.fromisoformat(d) if d else datetime.date.today()
i = (day - datetime.date(2026, 11, 30)).days % len(P)
name, bg0, bg1, acc, amb = P[i]
f = sys.argv[1]
s = open(f, encoding="utf-8").read()
for k, v in (("bg0", bg0), ("bg1", bg1), ("cyan", acc), ("amber", amb)):
    s, n = re.subn(r'"%s": \(\d+, \d+, \d+\)' % k, '"%s": %r' % (k, v), s, count=1)
    assert n == 1, k
open(f, "w", encoding="utf-8").write(s)
# vide le cache Python du moteur : sinon un ancien .pyc de même taille peut garder les couleurs d'hier
shutil.rmtree(os.path.join(os.path.dirname(os.path.abspath(f)), "__pycache__"), ignore_errors=True)
print("Palette du jour TikTok :", i, name)
