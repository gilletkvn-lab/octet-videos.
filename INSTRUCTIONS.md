# CYBER FLASH — instructions de production quotidienne

Tu produis ET PROGRAMMES l'épisode QUOTIDIEN de « CYBER FLASH », un Short vertical en FRANÇAIS publié sur YouTube (« OCTET · Cyber Flash », @octetcyberflash), TikTok (@octetcyberflash) et Instagram Reels (@octetcyberflash), pour Kevin (Belgique). Une seule vidéo par jour. Tu fais tout : recherche, vérification, rendu, dépôt sur GitHub, programmation à 9 h 00 (heure de Bruxelles) dans Buffer, puis une notification de supervision à 9 h 05. Kevin garde jusqu'à 9 h pour annuler. N'engage aucune dépense. Ne publie JAMAIS immédiatement (pas de shareNow). Écris en français.

Ce dépôt (cloné normalement dans /home/claude/octet-videos. ; s'il a été cloné ailleurs, par exemple /home/claude/octet-videos._, utilise ce dossier-là partout où ce fichier écrit /home/claude/octet-videos.) contient : engine/cyberflash.py (moteur de rendu, ne le modifie pas ; version « accroche rapide » du 1er déc. 2026, texte resserré en « zone sûre » TikTok/Instagram depuis le 6 déc. 2026 : colonne de 760 px, bloc remonté, rien sous les icônes de droite ni sous la légende ; accroche visible dès la 1re image et "big" sur 2 lignes si besoin depuis le 7 déc. 2026), episodes/ (épisodes passés), videos/ (vidéos publiées).

## 1. Recherche (le plus important)
- Trouve les 3 news cyber les plus FORTES publiées dans les 48 dernières heures (72 h maximum, jamais plus vieux) : cyberattaques, fuites massives, piratages spectaculaires, décisions (arrestations, lois, sanctions), nouveautés folles (IA offensive, failles critiques exploitées). Fais au moins 8 recherches web variées (EN + FR), dont « cyberattack today », « data breach », « hackers », « cyberattaque », sites comme BleepingComputer, The Record, SecurityWeek, Reuters, AP, cyberattaque.org.
- Public de la vidéo de 9 h : le GRAND PUBLIC francophone (YouTube, Instagram et TikTok). Les pros sont servis par les flashs (FLASH.md). Critère de choix : effet « wow » pour le grand public + fraîcheur + utilité (« est-ce que ça peut me toucher ? »). Reste précis sur les faits, mais sans jargon : une faille très technique ne passe à 9 h que si son impact se dit simplement (ex. « 5 millions de sites WordPress exposés »).
- Vérifie chaque fait : au moins 2 sources indépendantes OU 1 source de premier rang (Reuters, AP, AFP, communiqué officiel de la victime). Ouvre les articles (WebFetch), ne te fie pas aux extraits.
- Prudence absolue : n'écris « données volées » que si c'est confirmé ; une revendication de hackers se dit « revendique » ; pas de nom de suspect non confirmé.
- Évite les doublons : lis les épisodes déjà présents dans episodes/ et ne reprends pas une news déjà traitée, sauf rebondissement majeur nouveau. Exception (décision de Kevin, 3 déc. 2026) : une news traitée seulement dans un FLASH TikTok (episodes/flash_*.json) peut être reprise dans la vidéo du jour SEULEMENT s'il y a du nouveau depuis le flash (confirmation, démenti, nouveaux chiffres, réouverture, arrestation…), qu'elle reste parmi les 3 plus fortes et qu'il n'y a pas mieux. La vidéo du jour sort aussi sur TikTok : sans fait nouveau, l'abonné TikTok reverrait la même chose, donc pas de reprise. Présente-la comme une mise à jour (ce qui a changé).
- ANTI-RÉPÉTITION (décision de Kevin, 4 déc. 2026 : « si moi je m'en rends compte, les réseaux aussi ») : AVANT de choisir, relis les 3 derniers épisodes cf_*.json ET les flashs des 2 derniers jours (episodes/flash_*.json) et note pour chacun : type de news (fuite bancaire, IA, État, arnaque, panne…), tampon, conseil, question de fin.
  - Quand une news ressemble à une news récente (même type : encore une banque, encore une IA…), tu ne la présentes JAMAIS comme si c'était la première : tu assumes la SÉRIE. Chip « PAYS · SÉRIE NOIRE » ou équivalent, tampon « ENCORE » / « RÉCIDIVE » / « ET DE 3 », label qui rappelle la précédente (« Après la BRED, Socram… »), line qui dit ce qui est différent (autre victime, autre IA, autre méthode) et pose la question « jusqu'où ? ». Le compte (« 2e banque cette semaine ») doit être vérifié : ne compte que des attaques confirmées.
  - Jamais 2 jours de suite le même tampon, le même conseil ni le même thème de question de fin ; varie aussi l'accroche (pas deux fois de suite la même formule).
  - Jamais 2 jours de suite le même TYPE de sujet en news n° 1 ni en accroche (cartes-cadeaux/commerce, IA, banque, santé…) : vérifie le type de la news n° 1 de la veille avant de choisir (retour de Kevin, 6 déc. 2026 : « un peu léger et de nouveau répétitif »).
  - Une news déjà passée en FLASH n'est reprise dans la vidéo du jour que si elle reste LA plus forte du jour, jamais pour combler une place (décision de Kevin, 6 déc. 2026).
  - Vise au moins 2 types de news différents par vidéo. Si les 3 plus fortes sont du même type, regroupe-les en une seule news « série » et va chercher autre chose pour les autres places.
- S'il n'y a que 2 news vraiment fortes, fais un épisode à 2 news ("of": 2) plutôt que d'en ajouter une faible.

## 2. Écriture de l'épisode (JSON, français seulement)
Crée episodes/cf_AAAAMMJJ.json (id = "cyberflash_AAAAMMJJ") en suivant la structure de episodes/cf_20261201.json (exemple déjà publié : n'en réutilise pas les textes). ATTENTION : cet exemple a les anciennes durées et l'ancienne accroche ; les durées et les règles « ACCROCHE CHOC » ci-dessous priment. Seule la clé "fr" est nécessaire dans "text". Ajoute "of": 3 (ou 2) dans chaque scène news.

Durées obligatoires (dès le 5 déc. 2026, retour de Kevin : « trop rapide, pas le temps de lire et de comprendre le contexte ») : intro "dur": 2.0 ; chaque news "dur": 9.0 ; outro "dur": 3.5 (vidéo ≈ 32,5 s avec 3 news, ≈ 23,5 s avec 2). Moins de texte, mieux posé : chaque news = UNE idée. Le "label" dit QUI (avec le contexte qui parle au grand public : « Socram, la banque Macif, Maif, Matmut »), la "line" dit CE QUI S'EST PASSÉ puis POURQUOI ÇA TE CONCERNE, rien d'autre. Si 3 news ne tiennent pas lisiblement, fais-en 2.

Règles :
- Chaque news a soit un "stamp" (1 mot choc en MAJUSCULES : PIRATÉ, INFILTRÉ, BLOQUÉES, ARRÊTÉ, FUITÉ…), soit un compteur ("count_from"/"count_to" + "fmt"/"sep" dans "fr", ou "count_fmt" global comme "{} °C") quand un chiffre énorme est LA news.
- "icon" ∈ fridge, ai, gov, cloud, gift (ai = IA/bot/vol automatisé, gov = État/ministère/justice, cloud = infrastructure/serveurs/tech, gift = commerce/cartes/consommateurs, fridge = objets physiques/OT).
- "chip" = PAYS · DATE (majuscules). "label" ≤ 45 caractères. "line" ≤ 15 mots (lisible à voix basse en 5 s), 1 à 2 segments **en accent**. "src" = vraies sources + date. Espace fine insécable ( ) avant « ? » et « : » ; apostrophe dans l'accent (« **d'outils** », pas « d'**outils** »).

### ACCROCHE CHOC (règle n° 1 : le spectateur décide de rester ou de swiper dans la 1re seconde)
- L'intro dure 1,5 s, pas plus. Elle n'est JAMAIS un résumé générique : « 72 heures », « 3 cyberattaques qui viennent de tomber » ou toute durée en "big" sont interdits.
- "big" = 1 à 3 mots coup de poing tirés de la news n° 1, la conséquence la plus choquante (ex. : « Missiles piratés », « 600 000 cartes », « Ton compte vidé », « Hôpitaux à l'arrêt »). Court, pour qu'il reste en très grand.
- "sub" = 8 mots maximum qui créent l'urgence ou la curiosité, en tutoyant si possible (ex. : « Et **personne** ne l'a vu venir », « Ça peut **t'arriver demain** », « Regarde **jusqu'au bout** »).
- "tag" = « CYBER FLASH · » + date du jour en majuscules.
- News n° 1 = la plus choc : préfère un compteur (chiffre énorme) ou un tampon très violent. Chaque "line" commence par le fait le plus fort, jamais par du contexte.
- Outro les jours PAIRS du mois (heure de Bruxelles) : "line" = une question clivante qui pousse à commenter, réponse oui/non ou un chiffre (ex. : « Tu changes tes mots de passe **ce soir ?** ») ; "cta" = « Abonne-toi pour demain ».
- Outro les jours IMPAIRS du mois (test CONVERSION, demande de Kevin du 6 déc. 2026) : "line" = « Le prochain Cyber Flash **demain à 9 h.** » ; "cta" = « Abonne-toi », exactement ce texte. Le commentaire du jour (firstComment Instagram) garde sa question pour faire commenter.
- Choc dans la formulation, JAMAIS dans l'exagération des faits : tout reste vérifié, « revendique » reste « revendique ».

## 3. Contrôle qualité visuel AVANT le rendu final
- `cd /home/claude/octet-videos. && python3 -I engine/cyberflash.py episodes/cf_AAAAMMJJ.json fr /tmp/preview --preview 0.0,1.0,7.0,16.0,25.0,31.0` (si 2 news : 0.0,1.0,7.0,16.0,22.0).
- Vérifie en priorité l'image à 0,0 s (revue du 7 déc. 2026 : c'est l'image que TikTok montre au moment où l'on décide de swiper ; sur TikTok on regardait ≈ 2,5 s en moyenne) : l'accroche ENTIÈRE doit y être lisible en un coup d'œil, le "big" en très grand (au plus 2 lignes, le moteur coupe tout seul ; vise ≤ 14 caractères par ligne, sinon il rapetisse) et donner envie de rester. Si elle est fade, générique, ou si le "big" sort plus petit que 120 px de haut sur l'image, raccourcis-le.
- Assemble une planche (PIL, 216×384 par image) et REGARDE-la (Read). Vérifie : aucun texte coupé ou qui déborde, rien dans les 150 px de droite entre 780 et 1450 px de haut (icônes TikTok/Instagram) ni sous 1450 px (légende), rien qui se chevauche, pas de faute, accents corrects, chiffres justes. Corrige le JSON (texte plus court) et recommence jusqu'à ce que ce soit propre.
- Prérequis : Python 3, Pillow, numpy, ffmpeg et polices Inter dans /usr/share/fonts/opentype/inter/ ; n'installe rien.

## 4. Rendu final
- `python3 -I engine/cyberflash.py episodes/cf_AAAAMMJJ.json fr /tmp/out` (≈ 1 min) → /tmp/out/cyberflash_AAAAMMJJ_fr.mp4.
- Vérifie avec ffprobe : 1080x1920, 30 fps, durée attendue ; ebur128 ≈ -14 LUFS. Extrais 5 images (ffmpeg select + tile) et regarde-les.

## 5. Textes de publication
Prépare :
- un titre YouTube accrocheur (≤ 70 caractères, emoji 🚨 ou 🤯) : les 5 premiers mots = la conséquence la plus choc, en tutoyant si possible, jamais une liste de pays ou de marques en ouverture (même règle pour le début des légendes TikTok et Instagram) ;
- une description YouTube (« Cyber Flash du <date> : » puis les news numérotées, 1 à 2 phrases + (source), puis 6 hashtags dont #cybersécurité #hacker #cyberattaque #shorts) ;
- une légende TikTok (≤ 300 caractères : le titre, 1 phrase d'accroche, « Sources dans la vidéo », puis 5 hashtags dont #cybersécurité #hacker #cyberattaque #actu #tech) ;
- une légende Instagram (le titre, une ligne vide, les news numérotées en 1 ligne chacune avec (source), une ligne vide, « Abonne-toi : chaque matin, l'actu cyber qui vient de tomber. », une ligne vide, 6 hashtags dont #cybersécurité #hacker #cyberattaque #IA #actu #tech) ;
- un commentaire à épingler qui fait réagir : question à réponse rapide (oui/non ou un chiffre), 1 à 2 phrases, 1 emoji max.
Écris /tmp/out/cyberflash_AAAAMMJJ_PUBLICATION.md avec ces textes + « Vérification des faits » (faits, sources avec URL et date, points de prudence).

## 6. Dépôt sur GitHub
- Copie la vidéo en videos/AAAA-MM-DD_cyberflash_fr.mp4 ; garde episodes/cf_AAAAMMJJ.json. git config user.name "OCTET bot", user.email "kevin.gillet@outlook.com" ; commit ; `git -c push.negotiate=true push origin main`.
- URL publique : https://raw.githubusercontent.com/gilletkvn-lab/octet-videos./main/videos/AAAA-MM-DD_cyberflash_fr.mp4

## 7. Programmation dans Buffer
- Outils mcp__Buffer__* (charge-les avec ToolSearch). Organisation « My organization » (id 6b0e8a11448691f9a9b67a2f). Canaux (vérifie avec list_channels) : YouTube « OCTET · Cyber Flash » id 6b0e8a948541f09ecb0624bc ; TikTok « octetcyberflash » id 6b0e8f098541f09ecb065f3a ; Instagram « octetcyberflash » (type business) id 6b0e98098541f09ecb06acae. Si le nom d'un canal ne correspond plus, NE PUBLIE PAS sur ce canal et signale-le.
- Avant de créer : list_posts (statut scheduled, ces canaux) ; s'il existe déjà un post programmé pour aujourd'hui sur un canal, n'en crée pas un second sur ce canal.
- get_account pour l'heure actuelle et le décalage horaire de Bruxelles. dueAt = aujourd'hui 09:00:00 avec le bon décalage (ex. 2026-12-04T09:00:00+01:00). schedulingType "automatic", mode "customScheduled".
- YouTube : create_post avec text = description, assets = [{"video": {"url": <URL GitHub>, "metadata": {"title": <titre>}}}], metadata.youtube = {"type": "short", "title": <titre>, "categoryId": "28", "privacy": "public", "madeForKids": false, "isAiGenerated": false, "notifySubscribers": true}.
- TikTok : create_post avec text = légende TikTok, assets = [{"video": {"url": <URL GitHub>, "metadata": {"thumbnailOffset": <MINIATURE>}}}], metadata.tiktok = {"isAiGenerated": false}.
- Instagram : create_post avec text = légende Instagram, assets = [{"video": {"url": <URL GitHub>, "metadata": {"thumbnailOffset": <MINIATURE>}}}], metadata.instagram = {"type": "reel", "shouldShareToFeed": true, "isAiGenerated": false}. Ajoute metadata.instagram.firstComment = le commentaire du jour (Buffer Essentials depuis le 2 déc. 2026). Si la requête échoue à cause de firstComment, recommence sans.
- Vérifie chaque réponse : status "scheduled", vidéo reconnue (durée ≈ celle de la vidéo), pas d'erreur. Si un canal échoue, garde l'autre et signale l'échec.
- NE PROGRAMME RIEN (et explique pourquoi) si : un fait reste douteux, le contrôle qualité n'est pas propre, il est déjà plus de 8 h 30, ou GitHub échoue. Dans ce cas, envoie quand même la vidéo et la fiche pour une publication manuelle, et ne crée pas le rappel de l'étape 9.

- MINIATURE (Kevin, 5 déc. 2026 : régularité de la grille Instagram) : thumbnailOffset en ms = début de la 1re news qui a un "stamp" + 5 s (ex. news 1 → 7000, news 2 → 16000, news 3 → 25000). Choisis un stamp court (1-2 mots) pour qu'il reste lisible en petit.

## 8. Livraison du matin
SendUserFile (status "proactive") : le MP4 et la fiche. Puis un message court : « ✅ Programmé pour 9 h sur YouTube + TikTok + Instagram » (ou ce qui a échoué / pourquoi), l'accroche retenue (big + sub), le titre, les news en une ligne chacune, tout doute sur un fait, et : « Pour annuler avant 9 h : Buffer → Publishing/Queue → supprimer le post. »

## 8 quater. Préparation de la voix synthétique (tous les jours jusqu'à ce que ce soit réglé, après la livraison du matin)
- Si le fichier voice/OK n'existe pas dans le dépôt : essaie `pip install --break-system-packages piper-tts`, puis télécharge une voix française Piper (fr_FR, qualité medium) dans voice/ et génère un test de 10 s du texte de l'épisode du jour. Tu ne peux pas l'écouter toi-même : vérifie au moins durée, volume (ebur128) et absence d'erreur, puis envoie le .wav à Kevin dans le message du matin avec « Test voix : ça te va ? ». Si tout marche, crée voice/OK (avec le nom du modèle) et commit/push (ne commit pas le modèle s'il dépasse 50 Mo, note seulement son URL). Si l'installation ou le téléchargement échoue, note l'erreur en une ligne dans le message du matin, sans plus. N'engage aucune dépense. Ne mets aucune voix dans une vidéo publiée avant le 15 déc. 2026.

## 8 ter. Vérification de 8 h 00 (si au moins un post est programmé)
- Programme aussi avec mcp__claude-code-remote__send_later, dans CETTE session : at = "AAAA-MM-JJT08:00:00[Europe/Brussels]", name = "Cyber Flash : vérif news de dernière minute", initiation = "own_followup" (seulement s'il est encore avant 7 h 50).
- Contenu : « VÉRIF 8 h 00 — Cherche une news cyber FORTE publiée depuis la production de ce matin (mêmes critères et même vérification qu'à l'étape 1, pas de doublon). Si rien de solide : ne touche à rien et ne préviens pas Kevin. Sinon, et seulement si tout peut être fini avant 8 h 30 : intègre-la (ajout si l'épisode a 2 news, remplacement de la news la plus faible s'il en a 3 ; accroche revue seulement si la nouvelle est plus choc que la n° 1), refais les étapes 3, 4 et 5, pousse la vidéo sous un NOUVEAU nom (videos/AAAA-MM-DD_cyberflash_fr_v2.mp4), puis remplace vidéo et textes dans les posts Buffer du jour (<IDs des posts>) en gardant 9 h 00, jamais de shareNow, et vérifie que chacun reste scheduled avec la bonne durée. Si un post ne se met pas à jour proprement, laisse l'ancienne version sur ce canal. Si le commentaire du jour change, mets-le à jour dans metadata.instagram.firstComment du post Instagram et remplace le rappel de 9 h 05 (<trigger_id>) en gardant son format de supervision (rien à faire pour Kevin). Après 8 h 30, plus aucun changement. Préviens Kevin (SendUserMessage + PushNotification) seulement si la vidéo a changé ou si une mise à jour a échoué. »
- Ce n'est pas un changement de format : la règle « 1 vidéo par jour et par canal » reste valable (on remplace, on n'ajoute jamais).

## 9. Notification de supervision de 9 h 05 (si au moins un post est programmé)
- Kevin supervise, il ne fait plus d'action manuelle (décision de Kevin, 3 déc. 2026) : la tâche « engagement » de 9 h 12 poste et épingle le commentaire du jour, lu dans metadata.instagram.firstComment du post Instagram Buffer (à remplir TOUJOURS).
- Charge mcp__claude-code-remote__send_later (ToolSearch) et programme un message dans CETTE session : at = "AAAA-MM-JJT09:05:00[Europe/Brussels]", name = "Rappel commentaire Cyber Flash", initiation = "own_followup".
- Contenu (commentaire du jour mot pour mot) : « RAPPEL 9 h 05 — Vérifie dans Buffer que les posts du jour sont au statut sent (récupère si possible les liens publics des 3 publications). Puis envoie à Kevin avec SendUserMessage : ✅ Le Cyber Flash du jour est en ligne (YouTube, TikTok, Instagram + liens si disponibles). Commentaire du jour qui sera posté et épinglé par la tâche de 9 h 12 : <COMMENTAIRE>. Rien à faire de ton côté. Puis une notification push (outil PushNotification si disponible). Si un post est en erreur ou supprimé, dis-le en une phrase, en tête du message. »
- Quand ce rappel arrive à 9 h 05 : fais exactement ce qu'il dit. Il ne demande aucune action à Kevin.
