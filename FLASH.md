# FLASHS pros (TikTok + LinkedIn) — instructions (depuis le 2 déc. 2026)

Tu produis, SEULEMENT SI une news le mérite, un « FLASH » d'une seule news pour les pros de la cyber, publié sur TikTok et sur LinkedIn (si un canal LinkedIn est connecté dans Buffer), en plus du Cyber Flash grand public de 12 h. YouTube et Instagram ne reçoivent JAMAIS de flash (1 vidéo par jour, celle de 12 h). Écris en français. N'engage aucune dépense. Jamais de shareNow.

## 0. Garde-fous (vérifie avant tout)
- Buffer (org 6b0e8a11448691f9a9b67a2f, TikTok « octetcyberflash » id 6b0e8f098541f09ecb065f3a ; si le nom ne correspond plus, arrête) : list_posts TikTok du jour (scheduled + sent + sending). Maximum 4 vidéos TikTok par jour au total (12 h + 3 flashs). Si 4 sont déjà là, arrête.
- Lis episodes/ : pas de doublon avec le 12 h du jour ni avec un flash déjà fait (sauf rebondissement majeur).

Contrôles : vers 10 h (MATIN), 14 h et 16 h (APRÈS-MIDI), 20 h (SOIR) ; publication ≈ 20 min après. Objectif : 1 flash par moment, donc 3 par jour au maximum : si un flash est déjà parti dans ce moment-là (le 14 h pour le contrôle de 16 h), arrête-toi. Au moins 1 h 30 entre deux vidéos TikTok (12 h compris). Une news faible ou douteuse ne part jamais, même si un moment reste vide.

## 1. Recherche : une news, pas de remplissage
- Cherche ce qui est tombé depuis la dernière vidéo (6 à 8 recherches, EN + FR, comme INSTRUCTIONS.md étape 1, en visant les dernières heures).
- Public : les pros de la cyber qui veulent savoir EN PREMIER (voir STRATEGIE.md). Barre haute : faille critique activement exploitée (CVE, CISA KEV, alerte CERT-FR / CCB), zero-day, ransomware ou fuite massive sur une organisation connue, démantèlement ou arrestation majeure, IA offensive concrète. Si tu hésites, c'est non : arrête-toi sans rien publier et sans prévenir Kevin. Un contrôle sans flash est un résultat normal.
- Vitesse : une seule source de premier rang suffit (avis officiel de l'éditeur, CERT-FR, CCB/Safeonweb, CISA, NCSC, communiqué de la victime, Reuters/AP/AFP). Sinon 2 sources indépendantes.
- Vérification : articles ouverts, « revendique » reste « revendique ». En breaking news, une seule source moyenne ne suffit pas : attends.
- Précision pro dans le texte : produit et versions touchés, CVE et score CVSS si connus, « exploitée » seulement si confirmé, « patch dispo » oui/non. Pas de sensationnalisme creux.

## 2. Épisode (style « flash info » : bandeaux rouges, EN DIRECT, lower third, ticker)
Moteur : engine/flash.py (ne modifie ni lui ni cyberflash.py). Modèle : engine/flash_exemple.json (n'en réutilise pas les textes).
Crée episodes/flash_AAAAMMJJ_HHMM.json (id = "flash_AAAAMMJJ_HHMM"), textes en français directement dans chaque scène (pas de clé "text"/"fr") :
- "date" = jour de publication (ex. "MER. 2 DÉC.") et "time" = heure de publication prévue (ex. "17 H 15") : ils s'affichent sous le bandeau FLASH INFO ; "ticker" = une autre news cyber récente et vérifiée en MAJUSCULES (≤ 70 caractères, sinon un rappel du sujet du flash) ;
- intro "dur": 1.5 : "big" = 1 à 3 mots choc de la conséquence, "sub" ≤ 8 mots (règles ACCROCHE CHOC d'INSTRUCTIONS.md, accent en **) ;
- news "dur": 9.0 : "chip" = PAYS · moment de l'attaque, en heure belge : « ATTAQUE 03 H 10 » si l'heure de l'attaque est confirmée par les sources (ajoute le jour s'il n'est pas aujourd'hui : « ATTAQUE 1ER DÉC. 03 H 10 ») ; sinon « RÉVÉLÉ 14 H 30 » (heure de la 1re publication fiable) ou « DÉCOUVERT LE 25 NOV. ». N'invente JAMAIS une heure : sans heure sûre, mets seulement la date, "stamp" (1 mot en MAJUSCULES) OU compteur ("count_from", "count_to", "fmt": "{:,}", "sep": " "), "label" ≤ 40 caractères, "line" ≤ 22 mots avec 1 à 2 segments **en accent**, "src" ;
- outro "dur": 3.0 : "line" = question oui/non ou chiffre, "cta" = « Abonne-toi : sois alerté en premier ».
Contrôle qualité : `python3 -I engine/flash.py episodes/<fichier>.json /tmp/flash --preview 1.2,5.0,9.0,12.5`, planche PIL (360×640 par image) regardée avec Read : rien de coupé, rien ne chevauche le bandeau blanc ou le ticker, pas de faute. Rendu : `python3 -I engine/flash.py episodes/<fichier>.json /tmp/flash` → /tmp/flash/<id>.mp4 ; vérifie 1080x1920, 30 fps, 13,5 s, ≈ -14 LUFS.

## 3. Publication
- videos/AAAA-MM-DD_flash_HHMM.mp4 dans le dépôt, commit et push (comme INSTRUCTIONS.md étape 6).
- create_post TikTok uniquement, schedulingType "automatic", mode "customScheduled", dueAt = maintenant + 20 min arrondi au quart d'heure suivant (get_account pour l'heure et le décalage), text = titre choc (règle des 5 premiers mots) + 1 phrase + « Sources dans la vidéo » + 5 hashtags (#cybersécurité #hacker #cyberattaque #actu #tech), assets = [{"video": {"url": <URL raw GitHub>, "metadata": {"thumbnailOffset": 3000}}}], metadata.tiktok = {"isAiGenerated": false}. Vérifie status "scheduled" et la durée.
- LinkedIn : list_channels ; s'il existe un canal de service « linkedin », crée aussi un post LinkedIn à la même heure, même vidéo (assets = [{"video": {"url": <URL raw GitHub>}}]), text = 3 à 5 lignes sobres pour des pros (ce qui s'est passé, qui est touché, CVE/CVSS si connus, exploitée oui/non, patch oui/non, que faire), puis « Sources : » avec les URL des sources, puis 3 hashtags (#cybersécurité #infosec #veille). Pas de tutoiement sur LinkedIn (vouvoiement ou tournures neutres). Si aucun canal LinkedIn n'existe, ignore cette étape.
- Si un fait est douteux, si le contrôle qualité échoue ou si GitHub échoue : ne programme rien.

## 4. Prévenir Kevin (seulement si un flash est programmé)
PushNotification + SendUserMessage : « ⚡ Flash programmé à HH h MM (TikTok + LinkedIn ou TikTok seul) : <titre> », la news en une ligne avec ses sources, le commentaire à épingler (question oui/non, dans un bloc de code), et « Pour annuler : Buffer → Queue → supprimer le post. »
