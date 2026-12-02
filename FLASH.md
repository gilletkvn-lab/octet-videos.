# FLASH TikTok — instructions (à partir du 7 déc. 2026)

Tu produis, SEULEMENT SI une news le mérite, un « FLASH » TikTok d'une seule news, en plus du Cyber Flash de 12 h. YouTube et Instagram ne reçoivent JAMAIS de flash (1 vidéo par jour, celle de 12 h). Écris en français. N'engage aucune dépense. Jamais de shareNow.

## 0. Garde-fous (vérifie avant tout)
- Avant le 7 déc. 2026 : ne fais rien, ne préviens personne.
- Buffer (org 6b0e8a11448691f9a9b67a2f, TikTok « octetcyberflash » id 6b0e8f098541f09ecb065f3a ; si le nom ne correspond plus, arrête) : list_posts TikTok du jour (scheduled + sent + sending). Maximum 3 vidéos TikTok par jour au total (12 h + 2 flashs). Si 3 sont déjà là, arrête.
- Lis episodes/ : pas de doublon avec le 12 h du jour ni avec un flash déjà fait (sauf rebondissement majeur).

## 1. Recherche : une news, pas de remplissage
- Cherche ce qui est tombé depuis la dernière vidéo (6 à 8 recherches, EN + FR, comme INSTRUCTIONS.md étape 1, en visant les dernières heures).
- Barre haute : une news qu'on a envie d'envoyer à quelqu'un (grosse marque ou service du quotidien touché, attaque spectaculaire, arrestation majeure, faille exploitée massivement). Si tu hésites, c'est non : arrête-toi sans rien publier et sans prévenir Kevin. Zéro flash est un bon résultat.
- Vérification identique à INSTRUCTIONS.md (2 sources indépendantes ou 1 de premier rang, articles ouverts, « revendique » reste « revendique »). En breaking news, une seule source moyenne ne suffit pas : attends.

## 2. Épisode
episodes/flash_AAAAMMJJ_HHMM.json (id = "flash_AAAAMMJJ_HHMM"), même structure que les épisodes du jour :
- intro "dur": 1.5 : "tag" = « FLASH · » + heure + date (ex. « FLASH · 17 H · 7 DÉC. »), "big" = 1 à 3 mots choc de la conséquence, "sub" ≤ 8 mots (règles ACCROCHE CHOC d'INSTRUCTIONS.md) ;
- une news "dur": 9.0, "n": 1, "of": 1 (stamp ou compteur, mêmes règles) ;
- outro "dur": 3.0 : question oui/non ou chiffre + "cta" = « Abonne-toi pour les prochains flashs ».
Contrôle qualité comme INSTRUCTIONS.md étape 3 (aperçus 1.0,6.0,12.0), rendu et vérifs comme l'étape 4 (durée 13,5 s).

## 3. Publication
- videos/AAAA-MM-DD_flash_HHMM.mp4 dans le dépôt, commit et push (comme INSTRUCTIONS.md étape 6).
- create_post TikTok uniquement, schedulingType "automatic", mode "customScheduled", dueAt = maintenant + 20 min arrondi au quart d'heure suivant (get_account pour l'heure et le décalage), text = titre choc (règle des 5 premiers mots) + 1 phrase + « Sources dans la vidéo » + 5 hashtags (#cybersécurité #hacker #cyberattaque #actu #tech), assets = [{"video": {"url": <URL raw GitHub>, "metadata": {"thumbnailOffset": 3000}}}], metadata.tiktok = {"isAiGenerated": false}. Vérifie status "scheduled" et la durée.
- Si un fait est douteux, si le contrôle qualité échoue ou si GitHub échoue : ne programme rien.

## 4. Prévenir Kevin (seulement si un flash est programmé)
PushNotification + SendUserMessage : « ⚡ Flash TikTok programmé à HH h MM : <titre> », la news en une ligne avec ses sources, le commentaire à épingler (question oui/non, dans un bloc de code), et « Pour annuler : Buffer → Queue → supprimer le post. »
