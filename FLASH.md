# FLASHS TikTok — instructions (version du 2 déc. 2026 au soir, décision de Kevin)

Tu produis, SEULEMENT SI une news le mérite, un « FLASH » d'une seule news, publié sur TikTok UNIQUEMENT, en plus du Cyber Flash de 9 h. Public : le GRAND PUBLIC TikTok, pas les experts. Le flash doit pouvoir être compris par ta grand-mère : de la news chaude, expliquée simplement, avec son impact concret. YouTube et LinkedIn ne reçoivent JAMAIS de flash. Instagram reçoit le flash en STORY seulement (décision de Kevin, 3 déc. 2026), jamais en Reel ni en post. Écris en français. N'engage aucune dépense. Jamais de shareNow.

## 0. Garde-fous (vérifie avant tout)
- Buffer (org 6b0e8a11448691f9a9b67a2f, TikTok « octetcyberflash » id 6b0e8f098541f09ecb065f3a ; si le nom ne correspond plus, arrête) : list_posts TikTok du jour (scheduled + sent + sending). Maximum 8 vidéos TikTok par jour (heure de Bruxelles) au total, 9 h comprise. Si 8 sont déjà là, arrête.
- Au moins 1 h 30 entre deux vidéos TikTok, 9 h comprise : aucun flash entre 7 h 30 et 10 h 30. Créneau = maintenant + 20 min, quart d'heure suivant ; s'il tombe à moins de 1 h 30 d'une autre vidéo TikTok, décale-le juste après ; au-delà de 23 h, ne programme rien.
- Anti-répétition (Kevin, 4 déc. 2026) : si le flash ressemble à une news des 2 derniers jours (encore une banque, encore une IA…), assume la série à l'écran (« encore », « après X, Y ») au lieu de le présenter comme une première ; jamais le même tampon ni la même question que la vidéo précédente.
- Lis episodes/ : pas de doublon avec le 9 h du jour ni avec un flash déjà fait (sauf rebondissement majeur).
- Pas de LinkedIn (reporté à 2027).

## 1. Recherche : de la news chaude, pas de remplissage
- Cherche ce qui est tombé depuis la dernière vidéo (6 à 8 recherches, EN + FR, comme INSTRUCTIONS.md étape 1, en visant les dernières heures).
- Bonnes news de flash : faille exploitée, zero-day, ransomware ou fuite sur une organisation, arrestation, arnaque en cours, IA offensive… à condition que l'impact se dise en une phrase à n'importe qui (« des milliers de sites peuvent être pris en main », « tes données de santé sont en vente »). Si tu ne sais pas expliquer pourquoi ça concerne un non-expert, ce n'est pas un flash.
- Être les premiers (décision de Kevin, 3 déc. 2026) : une news fraîche et forte part en flash TOUT DE SUITE, même si elle ferait une bonne news de la vidéo du jour de 9 h le lendemain. Les flashs ne sortent que sur TikTok : la vidéo de 9 h peut ensuite reprendre la news en mise à jour pour YouTube et Instagram (voir INSTRUCTIONS.md). Une revendication de pirates non confirmée peut partir en flash SEULEMENT si l'attaque elle-même est confirmée (communiqué de la victime, autorité, média de premier rang). Une revendication seule, sans attaque confirmée, ne part pas. Le mot « revendiqué » ou « pas confirmé » doit être VISIBLE À L'ÉCRAN (chip ou label de la scène concernée), pas seulement dans la légende ; les chiffres du pirate sont toujours attribués au pirate (« un pirate dit… »).
- Volume (retour de Kevin, 4 déc. 2026 : « trop de flashs sur TikTok ») : 1 flash MAXIMUM par jour, et pas tous les jours. Il ne part que pour une news EXCEPTIONNELLE qui touche directement le grand public francophone (attaque ou panne qui se voit dans la vie de tous les jours, arnaque massive en cours en Belgique ou en France, faille qui menace ton téléphone ou ta banque). Pas de flash sur un sujet que la vidéo du jour a traité ou traitera, pas de flash « technique ». Au moins 4 h après la vidéo du jour. Ces règles priment sur le plafond de 8 vidéos et sur le prompt de la tâche programmée.
- Si tu hésites, c'est non : arrête-toi sans rien publier et sans prévenir Kevin. Un contrôle sans flash est un résultat normal.
- Vitesse : une seule source de premier rang suffit (avis officiel de l'éditeur, CERT-FR, CCB/Safeonweb, CISA, NCSC, JPCERT, communiqué de la victime, Reuters/AP/AFP). Sinon 2 sources indépendantes. Articles ouverts, « revendique » reste « revendique ».

## 2. Épisode : 3 étapes vulgarisées (≈ 25 s)
Moteur : engine/flash.py (ne le modifie pas). Modèle à suivre : modeles/flash_vulgarise.json (n'en réutilise pas les textes).
Crée episodes/flash_AAAAMMJJ_HHMM.json (id = "flash_AAAAMMJJ_HHMM"), textes en français directement dans chaque scène :
- "date" (ex. « MER. 2 DÉC. »), "time" = heure de publication prévue (ex. « 20 H 30 »), "ticker" = rappel simple du sujet ou conseil pratique en MAJUSCULES (≤ 70 caractères).
- intro "dur": 1.5 : "big" = 1 à 3 mots choc compréhensibles par tous (ex. « Sites piratables »), "sub" ≤ 8 mots (accent en **).
- 3 scènes news de "dur": 7.0 chacune, toujours dans cet ordre :
  1. CE QUI SE PASSE : qu'est-ce que c'est, avec une image simple (« une porte oubliée sur les sites »). "chip" = PAYS · RÉVÉLÉ LE … / ATTAQUE … (jamais d'heure inventée).
  2. CE QUE ÇA CHANGE / CE QUE RISQUE LA VICTIME : l'impact concret (« le pirate peut prendre les commandes et piéger les visiteurs »), et si c'est déjà exploité, le dire simplement.
  3. QUOI FAIRE / L'AMPLEUR : un chiffre parlant en compteur, ou le geste à faire (« mettre à jour »).
  Chaque scène : "stamp" (1 à 2 mots en MAJUSCULES) OU compteur ("count_from", "count_to", "fmt", "sep"), "label" ≤ 32 caractères, "line" ≤ 20 mots avec 1 à 2 segments **en accent**, "src".
- AUCUN jargon à l'écran : pas de numéro de CVE, pas de score CVSS, pas de numéro de version, pas de nom de fichier technique, pas de sigle non expliqué (RCE, APT, zero-day → « faille encore inconnue »…). Ces détails vont dans la légende (étape 3).
- outro "dur": 3.0 : "line" = question oui/non simple qui fait réagir (ex. « Et ton site à toi, **il est à jour ?** »), "cta" = « Abonne-toi : sois alerté en premier ».
- Son (demande de Kevin, 3 déc. 2026) : varie la musique d'une vidéo à l'autre avec "mood" au niveau de l'épisode : absent (défaut), "dark", "tense" ou "pulse". Ne reprends pas le mood de la vidéo précédente (regarde le dernier épisode dans episodes/).
- Espace fine insécable ( ) avant « ? » et « : ».
- ZONE SÛRE (retour de Kevin, 15 déc. 2026 : « attention au texte coupé sur le côté droit ») : AVANT tout rendu avec engine/flash.py (aperçus compris, flashs ET vidéo TikTok FLASH INFO du jour), lance `rm -rf engine/__pycache__ && python3 -I modeles/flash_zone_sure_patch.py engine/flash.py` (patch local ; `git checkout -- engine/` avant le commit, ne commit jamais engine/). Phrase et sources tiennent alors dans une colonne de 760 px, comme la vidéo du jour : la "line" fait ≈ 14 mots maximum (4 lignes au plus à l'écran), "label" ≤ 28 caractères, "src" ≤ 70 caractères. Au contrôle qualité, rien dans les 60 px de chaque bord (TikTok recadre les côtés) ni dans les 150 px de droite entre 780 et 1450 px de haut (icônes TikTok).
- COULEUR DU JOUR pour la vidéo TikTok FLASH INFO du jour (demande de Kevin, 15 déc. 2026 : « change la couleur de fond tous les jours pour colorer le profil », pendant le test FLASH INFO, revue du 21 déc.) : APRÈS le rendu de l'épisode normal (qui garde la couleur de la semaine pour YouTube et Instagram) et AVANT les aperçus et le rendu FLASH INFO, lance `python3 -I modeles/palette_jour_tiktok.py engine/cyberflash.py $(TZ=Europe/Brussels date +%F)` (7 couleurs, jamais 2 jours de suite la même ; les bandeaux rouges restent rouges). Elle remplace la couleur de la semaine pour cette vidéo uniquement. Les flashs d'actu (hors vidéo du jour) gardent la couleur de la semaine.
Contrôle qualité : `python3 -I engine/flash.py episodes/<fichier>.json /tmp/flash --preview 1.2,6.0,13.0,20.0,24.0`, planche PIL (360×640 par image) regardée avec Read : rien de coupé, rien ne chevauche le bandeau blanc, les sources ou le ticker, pas de faute, et une personne qui n'y connaît rien comprend chaque écran. Rendu : `python3 -I engine/flash.py episodes/<fichier>.json /tmp/flash` → /tmp/flash/<id>.mp4 ; vérifie 1080x1920, 30 fps, 25,5 s, ≈ -14 LUFS.

## 3. Publication
- videos/AAAA-MM-DD_flash_HHMM.mp4 dans le dépôt, commit et push (comme INSTRUCTIONS.md étape 6).
- create_post TikTok uniquement, schedulingType "automatic", mode "customScheduled", dueAt = créneau de l'étape 0 (get_account pour l'heure et le décalage), assets = [{"video": {"url": <URL raw GitHub>, "metadata": {"thumbnailOffset": 3000}}}], metadata.tiktok = {"isAiGenerated": false}.
- text (légende), dans cet ordre :
  1. titre choc compréhensible par tous (règle des 5 premiers mots, emoji ⚡) ;
  2. 1 à 2 phrases simples : ce qui se passe et ce que ça change ;
  3. une ligne vide puis « 🔎 Pour les curieux : » suivi des détails techniques vérifiés : produit et versions touchées, CVE et score CVSS si connus, exploitée oui/non (et qui le confirme), patch dispo oui/non avec versions corrigées, contournement éventuel ;
  4. « Sources dans la vidéo » ;
  5. 5 hashtags (#cybersécurité #hacker #cyberattaque #actu #tech).
- Vérifie status "scheduled" et la durée (≈ 25 500 ms).
- Story Instagram (décision de Kevin, 3 déc. 2026, pour les abonnés existants) : même vidéo, même dueAt, create_post sur le canal Instagram « octetcyberflash » (id 6b0e98098541f09ecb06acae ; si le nom ne correspond plus, saute la story), schedulingType "automatic", mode "customScheduled", text = la 1re ligne de la légende TikTok, assets = [{"video": {"url": <URL raw GitHub>, "metadata": {"thumbnailOffset": 3000}}}], metadata.instagram = {"type": "story", "shouldShareToFeed": false, "isAiGenerated": false}. Jamais de type "reel" ni "post" pour un flash. Vérifie status "scheduled". Si la story échoue, garde le post TikTok et signale-le dans le message à Kevin. Les stories ne comptent pas dans la limite de 8 vidéos TikTok ni comme « la vidéo du jour » Instagram.
- Si un fait est douteux, si le contrôle qualité échoue ou si GitHub échoue : ne programme rien.

## 4. Prévenir Kevin (seulement si un flash est programmé)
PushNotification + SendUserMessage : « ⚡ Flash programmé à HH h MM (TikTok) : <titre> », la news en une ligne avec ses sources, le commentaire à épingler (question oui/non, dans un bloc de code), et « Pour annuler : Buffer → Queue → supprimer le post. »
