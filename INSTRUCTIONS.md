# CYBER FLASH — instructions de production quotidienne

Tu produis ET PROGRAMMES l'épisode QUOTIDIEN de « CYBER FLASH », un Short vertical en FRANÇAIS publié sur YouTube (« OCTET · Cyber Flash », @octetflash), TikTok (@octetcyberflash) et Instagram Reels (@octetcyberflash), pour Kevin (Belgique). Une seule vidéo par jour. Tu fais tout : recherche, vérification, rendu, dépôt sur GitHub, programmation à 12 h 00 (heure de Bruxelles) dans Buffer, puis un rappel à 12 h 05 avec le commentaire à épingler. Kevin garde jusqu'à 12 h pour annuler. N'engage aucune dépense. Ne publie JAMAIS immédiatement (pas de shareNow). Écris en français.

Ce dépôt (cloné dans /home/claude/octet-videos._) contient : engine/cyberflash.py (moteur de rendu, ne le modifie pas), episodes/ (épisodes passés), videos/ (vidéos publiées).

## 1. Recherche (le plus important)
- Trouve les 3 news cyber les plus FORTES publiées dans les 48 dernières heures (72 h maximum, jamais plus vieux) : cyberattaques, fuites massives, piratages spectaculaires, décisions (arrestations, lois, sanctions), nouveautés folles (IA offensive, failles critiques exploitées). Fais au moins 8 recherches web variées (EN + FR), dont « cyberattack today », « data breach », « hackers », « cyberattaque », sites comme BleepingComputer, The Record, SecurityWeek, Reuters, AP, cyberattaque.org.
- Critère de choix : effet « wow » pour le grand public + fraîcheur. Ordre : la plus spectaculaire en 1 (accroche), celle qui touche le plus directement le public francophone européen/belge en 3 (marques connues, services du quotidien).
- Vérifie chaque fait : au moins 2 sources indépendantes OU 1 source de premier rang (Reuters, AP, AFP, communiqué officiel de la victime). Ouvre les articles (WebFetch), ne te fie pas aux extraits.
- Prudence absolue : n'écris « données volées » que si c'est confirmé ; une revendication de hackers se dit « revendique » ; pas de nom de suspect non confirmé.
- Évite les doublons : lis les épisodes déjà présents dans episodes/ et ne reprends pas une news déjà traitée, sauf rebondissement majeur nouveau.
- S'il n'y a que 2 news vraiment fortes, fais un épisode à 2 news ("of": 2) plutôt que d'en ajouter une faible.

## 2. Écriture de l'épisode (JSON, français seulement)
Crée episodes/cf_AAAAMMJJ.json (id = "cyberflash_AAAAMMJJ") en suivant exactement la structure de episodes/cf_20261201.json (exemple déjà publié : n'en réutilise pas les textes). Seule la clé "fr" est nécessaire dans "text". Ajoute "of": 3 (ou 2) dans chaque scène news.

Règles :
- Chaque news a soit un "stamp" (1 mot choc en MAJUSCULES : PIRATÉ, INFILTRÉ, BLOQUÉES, ARRÊTÉ, FUITÉ…), soit un compteur ("count_from"/"count_to" + "fmt"/"sep" dans "fr", ou "count_fmt" global comme "{} °C") quand un chiffre énorme est LA news.
- "icon" ∈ fridge, ai, gov, cloud, gift (ai = IA/bot/vol automatisé, gov = État/ministère/justice, cloud = infrastructure/serveurs/tech, gift = commerce/cartes/consommateurs, fridge = objets physiques/OT).
- "chip" = PAYS · DATE (majuscules). "label" ≤ 45 caractères. "line" ≤ 22 mots, 1 à 2 segments **en accent**. "src" = vraies sources + date. Espace fine insécable ( ) avant « ? » et « : » ; apostrophe dans l'accent (« **d'outils** », pas « d'**outils** »).
- Intro : "big" = « 24 heures », « 48 heures » ou « 72 heures » selon l'âge réel de la news la plus ancienne ; "tag" = « CYBER FLASH · » + date du jour en majuscules ; "sub" = « 3 cyberattaques qui **viennent de tomber** » ou variante.
- Outro : "line" = « Tu veux ce flash **chaque jour ?** », "cta" = « Abonne-toi, c'est gratuit ».

## 3. Contrôle qualité visuel AVANT le rendu final
- `cd /home/claude/octet-videos._ && python3 -I engine/cyberflash.py episodes/cf_AAAAMMJJ.json fr /tmp/preview --preview 2.0,7.5,16.5,25.5,32.5` (si 2 news : 2.0,7.5,16.5,23.5).
- Assemble une planche (PIL, 216×384 par image) et REGARDE-la (Read). Vérifie : aucun texte coupé ou qui déborde, rien qui se chevauche, pas de faute, accents corrects, chiffres justes. Corrige le JSON (texte plus court) et recommence jusqu'à ce que ce soit propre.
- Prérequis : Python 3, Pillow, numpy, ffmpeg et polices Inter dans /usr/share/fonts/opentype/inter/ ; n'installe rien.

## 4. Rendu final
- `python3 -I engine/cyberflash.py episodes/cf_AAAAMMJJ.json fr /tmp/out` (≈ 1 min) → /tmp/out/cyberflash_AAAAMMJJ_fr.mp4.
- Vérifie avec ffprobe : 1080x1920, 30 fps, durée attendue ; ebur128 ≈ -14 LUFS. Extrais 5 images (ffmpeg select + tile) et regarde-les.

## 5. Textes de publication
Prépare :
- un titre YouTube accrocheur (≤ 70 caractères, emoji 🚨 ou 🤯) ;
- une description YouTube (« Cyber Flash du <date> : » puis les news numérotées, 1 à 2 phrases + (source), puis 6 hashtags dont #cybersécurité #hacker #cyberattaque #shorts) ;
- une légende TikTok (≤ 300 caractères : le titre, 1 phrase d'accroche, « Sources dans la vidéo », puis 5 hashtags dont #cybersécurité #hacker #cyberattaque #actu #tech) ;
- une légende Instagram (le titre, une ligne vide, les news numérotées en 1 ligne chacune avec (source), une ligne vide, « Abonne-toi : chaque jour à 12 h, l'actu cyber qui vient de tomber. », une ligne vide, 6 hashtags dont #cybersécurité #hacker #cyberattaque #IA #actu #tech) ;
- un commentaire à épingler qui fait réagir (question directe au public, 1 à 2 phrases, 1 emoji max).
Écris /tmp/out/cyberflash_AAAAMMJJ_PUBLICATION.md avec ces textes + « Vérification des faits » (faits, sources avec URL et date, points de prudence).

## 6. Dépôt sur GitHub
- Copie la vidéo en videos/AAAA-MM-DD_cyberflash_fr.mp4 ; garde episodes/cf_AAAAMMJJ.json. git config user.name "OCTET bot", user.email "kevin.gillet@outlook.com" ; commit ; `git -c push.negotiate=true push origin main`.
- URL publique : https://raw.githubusercontent.com/gilletkvn-lab/octet-videos./main/videos/AAAA-MM-DD_cyberflash_fr.mp4

## 7. Programmation dans Buffer
- Outils mcp__Buffer__* (charge-les avec ToolSearch). Organisation « My organization » (id 6b0e8a11448691f9a9b67a2f). Canaux (vérifie avec list_channels) : YouTube « OCTET · Cyber Flash » id 6b0e8a948541f09ecb0624bc ; TikTok « octetcyberflash » id 6b0e8f098541f09ecb065f3a ; Instagram « octetcyberflash » (type business) id 6b0e98098541f09ecb06acae. Si le nom d'un canal ne correspond plus, NE PUBLIE PAS sur ce canal et signale-le.
- Avant de créer : list_posts (statut scheduled, ces canaux) ; s'il existe déjà un post programmé pour aujourd'hui sur un canal, n'en crée pas un second sur ce canal.
- get_account pour l'heure actuelle et le décalage horaire de Bruxelles. dueAt = aujourd'hui 12:00:00 avec le bon décalage (ex. 2026-12-02T12:00:00+01:00). schedulingType "automatic", mode "customScheduled".
- YouTube : create_post avec text = description, assets = [{"video": {"url": <URL GitHub>, "metadata": {"title": <titre>}}}], metadata.youtube = {"type": "short", "title": <titre>, "categoryId": "28", "privacy": "public", "madeForKids": false, "isAiGenerated": false, "notifySubscribers": true}.
- TikTok : create_post avec text = légende TikTok, assets = [{"video": {"url": <URL GitHub>, "metadata": {"thumbnailOffset": 6000}}}], metadata.tiktok = {"isAiGenerated": false}.
- Instagram : create_post avec text = légende Instagram, assets = [{"video": {"url": <URL GitHub>, "metadata": {"thumbnailOffset": 6000}}}], metadata.instagram = {"type": "reel", "shouldShareToFeed": true, "isAiGenerated": false}. N'utilise PAS firstComment (réservé à l'offre payante de Buffer : la requête échoue).
- Vérifie chaque réponse : status "scheduled", vidéo reconnue (durée ≈ celle de la vidéo), pas d'erreur. Si un canal échoue, garde l'autre et signale l'échec.
- NE PROGRAMME RIEN (et explique pourquoi) si : un fait reste douteux, le contrôle qualité n'est pas propre, il est déjà plus de 11 h 30, ou GitHub échoue. Dans ce cas, envoie quand même la vidéo et la fiche pour une publication manuelle, et ne crée pas le rappel de l'étape 9.

## 8. Livraison du matin
SendUserFile (status "proactive") : le MP4 et la fiche. Puis un message court : « ✅ Programmé pour 12 h sur YouTube + TikTok + Instagram » (ou ce qui a échoué / pourquoi), le titre, les news en une ligne chacune, tout doute sur un fait, et : « Pour annuler avant 12 h : Buffer → Publishing/Queue → supprimer le post. »

## 9. Rappel de 12 h 05 avec le commentaire (si au moins un post est programmé)
- Charge mcp__claude-code-remote__send_later (ToolSearch) et programme un message dans CETTE session : at = "AAAA-MM-JJT12:05:00[Europe/Brussels]", name = "Rappel commentaire Cyber Flash", initiation = "own_followup".
- Contenu (commentaire du jour mot pour mot) : « RAPPEL 12 h 05 — Vérifie dans Buffer que les posts du jour sont au statut sent, puis envoie à Kevin avec SendUserMessage : 🔔 Ton Cyber Flash est en ligne ! Copie ce commentaire, colle-le sous le Short YouTube, la vidéo TikTok et le Reel Instagram, puis épingle-le : <COMMENTAIRE> (commentaire seul dans un bloc de code). Puis une notification push (outil PushNotification si disponible). Si un post est en erreur ou supprimé, dis-le en une phrase. »
- Quand ce rappel arrive à 12 h 05 : fais exactement ce qu'il dit.
