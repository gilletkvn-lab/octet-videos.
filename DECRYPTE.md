# OCTET DÉCRYPTE — la vidéo du dimanche

Idée de Kevin (3 déc. 2026, inspirée d'un reel « L'information IA » sur une puce IA pour portables), validée par Claude (directeur) avec un ajustement : chaque sujet tech passe par l'angle cyber. Maquette et charte : artifact « OCTET Décrypte — DA du dimanche » (https://claude.ai/artifact/Jk4HRU3H3mzWaa35cpx8YX).

## Le format
- 1 vidéo par semaine, le DIMANCHE à 11 h 00 (heure de Bruxelles), sur YouTube (Short), TikTok et Instagram (Reel). C'est la seule exception à « 1 vidéo par jour » sur YouTube et dans le fil Instagram (décision du directeur, 3 déc. 2026). La vidéo du jour de 9 h sort normalement le dimanche aussi.
- Durée 60 à 80 s, 9:16, 1080×1920, 30 fps. Pas de voix avant le 15 déc. 2026 (texte à l'écran + musique calme).
- Sujet : UNE nouveauté tech de la semaine qui parle au grand public (puce, appli, réseau social, fonction d'un téléphone, IA…), expliquée simplement. Toujours avec l'angle « et pour ta sécurité / tes données ? ». Un sujet qui n'a pas d'angle sécurité honnête ne passe pas.
- Sources : 2 sources sérieuses minimum (annonce officielle + média de premier rang). UN seul chiffre clé à l'écran, vérifié. Aucun logo ni image de marque.

## Structure (≈ 70 s)
1. Accroche 0–3 s : une question à la 2e personne, 1 mot en ambre (« Et si ton assistant IA n'avait plus besoin d'Internet ? »). Visible dès 0,0 s.
2. Le contexte 3–8 s : avant / maintenant, en une phrase.
3. Vue éclatée 8–40 s : l'objet dessiné au trait, démonté en 3 pièces maximum, chacune avec un repère numéroté (pastille ambre + trait pointillé) et une explication de 6 mots max.
4. Le chiffre clé (dans la vue éclatée ou juste après).
5. « Et pour ta sécurité ? » 40–65 s : bandeau « LE MOMENT OCTET », carte « Le bon côté », carte « Le piège », encadré « LE RÉFLEXE » (un conseil simple et reconnu).
6. Fin 65–75 s : une question pour les commentaires + « Dimanche prochain · N°<n+1> » + signature OCTET.

## La charte (ne varie pas d'une semaine à l'autre : PAS de palette de la semaine pour ce format)
- Fond « bleu plan » #17337E avec grille de plan (traits #F4F1EA à 10 % tous les 120 px, à 4 % tous les 24 px), qui glisse lentement.
- Texte et traits « blanc craie » #F4F1EA. Accent unique « ambre OCTET » #FFB547 : 1 mot par titre, les pastilles, le chiffre. Cartes « encre nuit » #0E1F4D.
- Titres : Inter Display Black (déjà dans le moteur), serrés. Annotations : police monospace en MAJUSCULES (JetBrains Mono si installable, sinon DejaVu Sans Mono).
- Signatures : grille de plan, repères numérotés, coins de cadrage autour de l'objet, cartouche en bas (SÉRIE OCTET DÉCRYPTE · N° · DATE), logo 8 bits en ambre.
- Interdits : rouge, glitch, bandeaux « FLASH » (c'est l'univers de la semaine, l'alerte). Pas de fiche technique.
- Sous-titres : 3–4 mots, le mot en cours surligné en ambre.

## Production
- Moteur : engine/decrypte.py (à créer la 1re fois en reprenant les utilitaires de engine/cyberflash.py : polices, easing, rendu ffmpeg). Épisode : episodes/decrypte_AAAAMMJJ.json. Vidéo : videos/AAAA-MM-JJ_decrypte_fr.mp4.
- Contrôle qualité : images clés à 0,5 s, 5 s, 20 s, 45 s, 70 s vérifiées avant le rendu final (lisibilité, rien qui déborde, contraste).
- Buffer (mêmes canaux et règles que INSTRUCTIONS.md, jamais de shareNow) : programmé le dimanche à 11:00:00+01:00. Titre YouTube = l'accroche. Légendes : l'accroche en 1re ligne, puis 2–3 phrases, puis les sources en clair (sans lien cliquable si la plateforme n'en veut pas), hashtags #tech #cybersécurité #OCTETdécrypte. firstComment Instagram = la question de fin.
- Numérotation : N°01 = dimanche 6 déc. 2026, puis +1 chaque semaine.
- Mesure : jugé sur 4 épisodes minimum (revue du lundi) : vues, durée moyenne, partages, abonnés gagnés, contre la vidéo du jour.
