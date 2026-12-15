> PRIORITÉ ABSOLUE (14/12) : les sections « NOUVELLE OFFRE », « DESCRIPTIONS », « CHOIX DES MOMENTS » et « HASHTAGS RECENTRÉS » (RUNBOOK, en bas) PRIMENT sur toute phrase contraire du prompt de la tâche ou du reste du fichier (3 clips 61-75 s, « en 90 sec », voix off, 12:30/18:30/21:30, phrase fixe de description). Offre = 2 courts 8-15 s + 1 long 61-66 s, SANS voix off.

# TELLR — runbook

Chaîne TikTok **TELLR** (@tellr_fr). Signature : **« TELLR. Le live, raconté. »**
Lien YouTube (bio TikTok) : https://www.youtube.com/@Tellr_fr
Bio (fait foi, 29/11, déjà en ligne sur TikTok, sur 2 lignes) :
> Le live, raconté.
> L'actu vue par les créateurs, en 90 sec.

## LIGNE ÉDITORIALE (décidée le 23/11/2026 — fait foi, remplace l'ancienne idée « clips d'entrepreneurs »)
- Le meilleur du live, jeu vidéo compris QUAND C'EST UNE RÉACTION (règle du 28/11, voir CATALOGUE ÉLARGI) : moments drôles, clashs, débats, réactions à l'actu, histoires racontées en live,
  et une catégorie « argent et business » (revenus, marques, deals des streamers, entrepreneurs invités).
- Source = Twitch (seule plateforme vidéo accessible en autonomie, avec Kick à tester). YouTube, TikTok, Instagram : bloqués.
- Français en priorité ; au maximum 1 clip anglais par jour, sous-titré en français.
- DEUX FILTRES obligatoires :
  1. Demande : le clip est dans le haut de `python3 tools/twitch_top.py LAST_WEEK FR` (ou LAST_DAY) — le public l'a déjà clippé et regardé.
  2. Intérêt : après transcription, garder uniquement s'il y a un vrai enjeu (chute drôle, info, chiffre fort, clash, retournement). Sinon, jeter.
  Les clips d'une même séquence (ex. « … 1 », « … 2 », « … 3 ») peuvent être assemblés dans l'ordre pour raconter l'histoire complète.
- Exclure : gameplay pur (sans réaction), contenu sexuel, haine, harcèlement, mineurs mis en cause, drames privés, accusations non prouvées.

## CHARTE (validée le 24/11/2026)
- Couleurs : orange #EF4A23, crème #FFF6EC, encre #1A1A1A. Logo « TellR » + bulle à coins coupés : tools/brand/ (tellr_brand.json + SVG).
- Accroche (0-3 s) : phrase choc dans une GRANDE BULLE ORANGE, texte crème, ligne du haut « NOM · CATÉGORIE » (nom crème, catégorie noire). Toujours dans la zone de sécurité (haut 150 px, côtés 60 px).
- Pendant le clip : badge TellR en haut à droite, crédit « Streamer · Twitch » en haut à gauche, sous-titres en pastille crème avec mot-clé orange.
- Fin : UNIQUEMENT l'écran orange (« À retenir », badge crème + slogan, « Abonne-toi pour la suite »). L'écran crème est abandonné.
- Une seule police (Inter Display) pour tous les textes hors logo.

## RÈGLES DES TEXTES (définitives)
- Bandeau d'ouverture : citation EXACTE prononcée dans l'extrait. Jamais réécrite pour faire cliquer.
- Ligne de contexte : facultative, factuelle, sans exagération ni formule « piège à clics ».
- Noms de marques : la boisson de DJ Snake s'écrit « Oui » (jamais « Wee », erreur de transcription). Vérifier l'orthographe de toute marque citée.
- Sous-titres : fidèles aux propos, sans déformation du sens. Corriger les erreurs évidentes de transcription ; en cas de doute sur un nom propre (marque, personne), ne pas l'écrire.
- Carte de fin « À retenir » : la morale ou la leçon, reformulée par TELLR, + « TELLR. Le live, raconté. ». Aucune autre accroche.
- Toujours créditer le streamer et la plateforme (« Source : Michou · Twitch »). Retrait immédiat si un streamer le demande.

Exemple de référence : clips/tests/tellr_test2_michou.mp4 (+ .json = spec complète).

## POSITIONNEMENT MÉDIA (décidé par Mathieu le 29/11/2026 — fait foi)
- TELLR devient une chaîne média / d'actualité RACONTÉE PAR LES CRÉATEURS. Critère : un créateur ou streamer francophone qui raconte, analyse ou réagit à un sujet (actu générale, politique et société, web et streaming, tech, sport, culture, argent, gaming en réaction), avec un moment fort en 90 s max.
- Sources élargies : revues de presse et analyses en live de créateurs (ex. Samuel Étienne « La Matinée est Tienne », Clément Viktorovitch, HugoDécrypte). Jamais les chaînes de médias institutionnels (L'Humanité, etc.) : ce sont des médias, pas des créateurs. Niches trop étroites (une seule discipline sportive) : non.
- Mesure : viser environ 1 clip sur 3 en actu hors gaming au début, puis ajuster selon les vues (decision dans insights.takeaways du HUB).
- Sujets sensibles (politique, faits d'actualité) : citation EXACTE et contexte factuel vérifié par recherche web, aucune prise de position de la chaîne, jamais de rumeur non sourcée.
- Descriptions YouTube (29/11) : la phrase est « [ANCIENNE PHRASE FIXE SUPPRIMÉE le 14/12 : voir DESCRIPTIONS en bas] », alignée sur la bio.

## CATALOGUE ÉLARGI (demandé par Mathieu le 28/11/2026 — fait foi)
- Raison : la demande est faible sur le périmètre habituel. On élargit les sujets.
- JEU VIDÉO AUTORISÉ pour les RÉACTIONS (rire, surprise, rage, débat, annonce, avis, histoire racontée). Le gameplay pur (action ou performance sans réaction qui porte le moment) reste exclu. Test : sans les images du jeu, le moment garde-t-il son intérêt par ce que dit ou vit le streamer ? Au montage, garder le visage du streamer bien visible (facecam).
- Sujets bienvenus en plus : sport et débriefs de matchs, voyage et IRL, insolite et animaux, cuisine, culture (cinéma, séries, musique, manga), tech, art et création, coulisses de créateurs, jeux de plateau et JdR en émission, échecs (actu et réactions, pas la partie pure).
- Recherche à chaque passage : `tools/twitch_top.py` (catégories élargies) ET `tools/twitch_creators.py LAST_WEEK` (clips par créateur ; compléter sa liste LOGINS avec les nouveaux créateurs repérés). Un même clip peut sortir des deux : vérifier published.json.
- Les DEUX filtres (demande + intérêt après transcription) et les autres exclusions ne changent pas. Regarder aussi les images et écouter : la catégorie Twitch ne suffit pas à trancher entre réaction et gameplay.

---
## TOUT EN AUTOMATIQUE (confirmé par Mathieu le 26/11/2026 — fait foi)
- Plus AUCUN brouillon à publier à la main : chaque vidéo est programmée en publication automatique (draft false, jamais isDraft).
- Mathieu n'a aucune action de publication à faire : ne jamais lui demander de publier, coller une légende ou ajouter un son.
- Si la programmation échoue : réessayer, sinon le signaler dans les alertes du HUB. Ne JAMAIS se rabattre sur un brouillon.
- La charte validée ci-dessus s'applique. Ne jamais toucher aux tâches, dépôts ou comptes de Tamko et de Partners in Vice.

## COMMUNICATION : TOUT PASSE PAR LE HUB, SILENCE SINON (décidé par Mathieu le 30/11/2026 — fait foi)
- Mathieu ne lit pas le récap quotidien : plus de récap dans la conversation de la tâche. Le but : alléger le flux, le moins de bruit possible.
- Réponse finale de la tâche = UNE ligne : « TELLR : OK » quand tout s'est passé normalement. Pas de liste de clips, de stats, de liens ni de commentaires.
- Un VRAI message (2 à 3 phrases, en français) UNIQUEMENT pour une erreur ou un GROS blocage non résolu : TikTok non programmé après réessai, compte Zernio ou Buffer déconnecté ou authentification expirée, impossible de produire 3 clips, dépôt impossible à pousser. Dans ce cas : la même chose en « alerts » du HUB.
- hub/tellr.json : `alerts` = SEULEMENT ces erreurs ou gros blocages (barre « PROBLÈME » rouge dans le HUB ; liste vide = « TOUT EST OK »). Tout le reste (images ou logos visibles, mots grossiers, sujet sensible, décalage automatique d'un Short, demande modeste) va dans `notes` : liste de phrases courtes affichée dans le Log, sans déclencher de problème.
- hub/tellr.json : `analyses` = les analyses que Mathieu recevait dans la conversation ; elles s'affichent dans l'onglet ANALYSES du HUB. Entrée : {"date": "AAAA-MM-JJ", "title", "tag" ("Hebdo", "Hashtags", "Positionnement", "YouTube"…), "summary" (1 à 2 phrases), "points": [constats], "decisions": [garder / arrêter / tester]}. Ajouter une entrée « Hebdo » chaque LUNDI (7 derniers jours : vues et abonnés TikTok et YouTube, actu hors gaming contre gaming en réaction, vues par type et par base de hashtags, décisions) et une entrée quand un échantillon devient exploitable (6 clips par groupe) ou quand quelque chose change nettement. Pas d'entrée les autres jours. Garder les 12 plus récentes. Ne jamais supprimer l'entrée du 30/11 (étude hashtags).
- Pas de Slack. Pas d'autre canal.

## Installation (chaque exécution repart de zéro)
`pip install --break-system-packages -q yt-dlp faster-whisper numpy pillow cairosvg` puis vérifier `ffmpeg` (sinon `apt-get install -y -q ffmpeg`).
Les polices Inter Display sont attendues dans /usr/share/fonts/opentype/inter (sinon les télécharger dans tools/fonts/).

## Sources
- SOURCE PRINCIPALE = release GitHub « sources » (vidéos officielles déposées par Mathieu, ex. Drive de la campagne Yomi Denzel). Lister : `curl -s https://api.github.com/repos/shinkoco/tellr-videos/releases/tags/sources` (champ assets[].name / browser_download_url), puis `curl -L -o src.mp4 <browser_download_url>`. Noter dans published.json la vidéo et les passages déjà utilisés pour ne jamais refaire le même moment. Le relais Mac (relay/) est une option, pas un prérequis.
- SOURCE N°1 = vidéos officielles du Drive de la campagne Yomi Denzel, relayées par le Mac. Liste : relay/drive_index.tsv (nom dans la release → chemin d'origine). Télécharger : `curl -L -o src.mp4 https://github.com/shinkoco/tellr-videos/releases/download/sources/<slug>.mp4`. Le dossier « Clips Interdits » du Drive est exclu : ne jamais utiliser ces passages, même trouvés ailleurs.
- YouTube est BLOQUÉ depuis les serveurs : ne pas télécharger YouTube directement. Passer par le RELAIS MAC (relay/INSTALL.md) :
  1. Trouver les vidéos via la recherche web (URL youtube.com/watch?v=…), les ajouter dans `relay/queue.txt`, commit + push.
  2. Le Mac les dépose dans la release « sources » (7 h et 19 h). Liste : relay/done.txt.
  3. Télécharger avec `curl -L -o src.mp4 https://github.com/shinkoco/tellr-videos/releases/download/sources/<id>.mp4`.
  4. Si une vidéo n'est pas encore relayée, prendre une autre déjà dans done.txt, ou attendre l'exécution suivante (le signaler dans les `notes` du HUB).
- `creators.json` : base des créateurs. Priorité 1 (campagne de clips) d'abord, puis 2, puis 3. Alterner hommes et femmes.
- Trouver la vidéo avec `yt-dlp "ytsearch10:<recherche>" --flat-playlist --print "%(id)s|%(channel)s|%(duration)s|%(title)s"`. Ne garder que la chaîne officielle de la personne ou d'un podcast/média sérieux, en français.
- Quand la chaîne exacte est confirmée, la noter dans creators.json (`chaine`, `verifie: true`).
- JAMAIS d'extraits d'émissions TV (M6, TF1, Canal+…), jamais de fan accounts, jamais de clips déjà montés par d'autres.
- Ne jamais republier un moment déjà publié : vérifier `published.json`.

## Fabrication d'un clip (60 à 90 s)
1. Récupérer la vidéo depuis la release « sources » (voir Sources), puis couper le segment avec ffmpeg.
2. Transcrire (faster-whisper `small`, int8, language="fr", word_timestamps=True).
3. Choisir un passage qui se suffit à lui-même (une idée, une histoire, une leçon), 60 à 90 s, coupé sur des fins de phrase.
4. Repérer le visage sur une image du segment pour le `crop` 9:16 si le cadrage centré coupe la personne.
5. Écrire `spec.json` (voir la docstring de `tools/make_tellr.py`) :
   - `hook` = une VRAIE phrase prononcée dans l'extrait, mot pour mot. Jamais inventée, jamais résumée entre guillemets.
   - `context` = une ligne écrite par TELLR (qui parle, pourquoi c'est intéressant). Factuelle.
   - `captions` = transcription fidèle, 3 à 6 mots par bloc, 1 mot-clé entre *astérisques* par bloc maximum.
   - `zooms` = 2 à 4 punch-ins sur les phrases fortes.
   - `takeaway` = la leçon reformulée par TELLR, sans promesse de gains.
6. Rendu : `python3 tools/make_tellr.py spec.json out.mp4`. Extraire 4 images (début, milieu, zoom, fin) et vérifier : texte lisible, visage non coupé, rien dans les 150 px de droite ni en bas sous la source.

## Règles éditoriales
- Citations fidèles : ne jamais couper une phrase si ça en change le sens. Personnalités controversées OK, légendes neutres (« Il affirme que… »).
- Toujours créditer l'invité et la source (à l'écran et dans la légende).
- Aucune promesse de gains, aucun conseil d'investissement présenté comme tel.
- Ne jamais laisser croire qu'un invité est partenaire de TELLR.

## Publication (active depuis le 25/11/2026)
- 1er jour (25/11) : le clip 12:30 = clips/tests/tellr_test2_michou.mp4 (Michou · Oui de DJ Snake, déjà validé par Mathieu, l'ajouter à published.json). Les 2 autres sont produits normalement.
- TikTok @tellr_fr via Zernio, compte `6b060a9242fa5702dd3fa8a5`. NE JAMAIS publier sur Tamko (`6af7635df038e4d78c1b8569`) ni Partners in Vice (`6afc525031be0a779a30b36e`), qui sont sur le même Zernio.
- 3 vidéos/jour MAX, PUBLICATION AUTOMATIQUE (décidé par Mathieu le 25/11 : les brouillons n'arrivent pas) : posts programmés directement à 12:30, 18:30 et 21:30 (Europe/Paris), PAS de brouillon.
- tiktok_settings : {"draft": false, "privacyLevel": "PUBLIC_TO_EVERYONE", "allowComment": true, "allowDuet": true, "allowStitch": true, "contentPreviewConfirmed": true, "expressConsentGiven": true}. Vidéo = URL raw GitHub du fichier poussé dans clips/AAAA-MM-JJ/.
- La légende va dans le contenu du post (content). Ne PAS remplir channel.drafts dans hub/tellr.json (supprimer la clé : même une liste vide affiche la carte « Brouillons »). Légende : 1 phrase dont les 100 premiers caractères contiennent 1 à 2 expressions-clés naturelles (« Extrait de live : … », « Réaction : … », « Débat : … ») + « 🎥 <Streamer> en live sur Twitch » + 5 hashtags choisis avec `python3 tools/hashtags.py` (voir HASHTAGS.md ; dont #TELLR), sans URL, jamais #shorts.
- Avant d'envoyer, lister les posts Zernio du compte TELLR : ne jamais programmer 2 posts pour le même créneau.
- Retour d'expérience Partners in Vice (22/11) : les gens décrochent vite. Ouvrir sur la phrase choc (le bandeau la porte), couper TOUS les temps morts, viser 61-75 s. Plafond ABSOLU : 90 s (promesse de la bio (ancienne promesse retirée le 14/12)), jamais au-delà, écran de fin compris.

## HUB
- Écrire hub/tellr.json (format de https://github.com/studiomgi/studiomgi.github.io/blob/main/HUB.md) : planning du jour, stats TikTok (Zernio analytics du compte TELLR, 1 appel), alertes préfixées « TELLR : » (UNIQUEMENT les erreurs et gros blocages, voir COMMUNICATION), `notes` (journal sans urgence) et `analyses` (onglet ANALYSES). La page studiomgi.github.io affiche l'onglet TELLR automatiquement.

## RÈGLES AJOUTÉES LE 25/11/2026 (demande de Mathieu — font foi)
- TOUJOURS 3 clips par jour. Ne jamais conclure « pas assez de bons moments » : une journée calme se compense en élargissant la recherche (LAST_WEEK, plus de catégories : Just Chatting, IRL, Talk Shows, Special Events, Sports, Music), en prenant des moments moins viraux mais intéressants, et en CHAÎNANT des clips contigus d'un même direct (tools/twitch_chain.py ; alignement par les mots, recouvrement possible entre clips).
- Durée MINIMUM 61 s (vidéo finale, écran de fin compris), plafond 90 s. Un clip Twitch fait 60 s max : prendre le clip entier + écran de fin (end_secs 4-5) ou chaîner deux clips.
- Outils : tools/twitch_top.py (liste), tools/twitch_dl.py tag=slug (téléchargement signé), tools/twitch_chain.py (clips contigus), tools/transcribe_words.py (mots horodatés ; faster-whisper reçoit un tableau numpy via ffmpeg). make_tellr.py : lancer en arrière-plan (nohup), ~2 min.
- ESPORT = catégorie à part entière (décidé par Mathieu le 25/11) : grosse actualité à sortir (transferts, annonces, clubs, résultats, réactions). Afficher « Esport » dans la bulle. Seul le gameplay pur reste exclu.

- Format HUB (vérifié sur index.html) : today = [{time, platform:"TikTok", title, status:"programmé"}] (PAS « text »). Pas de clé channel.drafts (publication automatique).

- ZONE DE SÉCURITÉ EN LIGNE (corrigée le 25/11 après capture de Mathieu : la barre « Rechercher » TikTok recouvrait le haut) : haut 300 px, côtés 120 px, bas 420 px. tools/make_tellr.py (SAFE_T/L/R) est déjà réglé ; vérifier les 4 images avec cette marge.

## HUB v2 : stats (à remplir à chaque passage, dans hub/tellr.json → "channel")
Principe : peu de stats, seulement celles qui disent si la chaîne grandit et ce que les gens veulent voir. Pas d'Instagram, pas de stats décoratives.
- Ne plus remplir kpis, engagement, best_time, keywords, followers. Garder today, warmup, upcoming, alerts, notes, analyses.
- "growth" : followers (Zernio accounts_get_follower_stats, compte 6b060a9242fa5702dd3fa8a5), goal 1000, followers_delta (écart avec J-7), followers_note (phrase courte), views_7d et views_prev_7d (analytics_get_daily_metrics, attribution received), avg_views (vues moyennes par vidéo), avg_watch (moyenne de igReelsAvgWatchTime/1000 dans analytics_get_analytics, en secondes), avg_note. Pas de YouTube pour TELLR, donc pas de champs yt_*.
- "insights" : groups_title « Par streamer » ; streamers [{label, value, detail:"n clips"}] triés par vues moyennes décroissantes ; formats [{label, value, detail}] (court 61-70 s vs long 71-90 s, avec temps regardé et % vu en entier = completionRate) ; slots [{label:"12:30", value, detail, group:1}] en heure de Paris ; takeaways = 3 à 4 DÉCISIONS (garder / arrêter / tester), signaler si l'échantillon est trop petit (< 9 vidéos) ; top = 3 meilleures vidéos [{title, views, detail}].
- "trend" : 7 derniers jours glissants, labels "jj/mm", series.TikTok = vues par jour (recalculé à chaque passage).
- ANALYSES NUMÉRIQUES (ajouté le 30/11) : remplir aussi "videos" et "followers_history" (sinon l'onglet ANALYSES reste vide). videos = une entrée par clip publié : {date ISO Z, platform "TikTok"|"YouTube", title (celui de published.json), duration (s), type "vidéo", views, likes, comments, shares, saves, watch (igReelsAvgWatchTime/1000), completion (completionRate)} ; TikTok via Zernio analytics_get_analytics (account_id TELLR, from_date = 10 jours), YouTube via Zernio analytics_get_analytics (account_id 6b0d737483564493f4ce38a1) avec shares/saves/watch/completion = null. Mettre à jour les vues des anciens clips à chaque passage (remplacer l'entrée, pas de doublon). followers_history = {"TikTok": [["AAAA-MM-JJ", n], ...]} depuis accounts_get_follower_stats. Premier remplissage fait le 30/11 (20 entrées).
- Ne jamais inventer de chiffre : si Zernio n'a pas encore synchronisé, mettre 0/null et le dire dans la note.

## YOUTUBE (via ZERNIO depuis le 30/11/2026, décision de Mathieu)
- Depuis le 30/11 à 14:00, la chaîne YouTube « TELLR | Le Live Raconté » est connectée à ZERNIO (accountId 6b0d737483564493f4ce38a1), plus à Buffer. Le TikTok Kess Quiz est passé sur Buffer. Ne JAMAIS toucher aux comptes Zernio Tamko, Partners in Vice ni TikTok TELLR par erreur, ni aux chaînes Buffer Tamko Arcade, Partners in Vice.
- Envoi automatique (jamais de brouillon) : Zernio call_tool posts_create_post. FORMAT COMPLET (décidé par Mathieu le 30/11, fait foi) :
  {"content": description (légende + « [ANCIENNE PHRASE FIXE SUPPRIMÉE le 14/12 : voir DESCRIPTIONS en bas] » + 3 hashtags YouTube de tools/hashtags.py, JAMAIS #Shorts),
   "tags": [mots-clés SEO, 15 MAXIMUM (Zernio : au-delà, la découvrabilité peut baisser), 500 caractères cumulés, générés par tools/yt_meta.py],
   "mediaItems":[{"type":"video","url":<URL raw GitHub>}], "scheduledFor":"AAAA-MM-JJThh:mm:00", "timezone":"Europe/Paris",
   "platforms":[{"platform":"youtube","accountId":"6b0d737483564493f4ce38a1","platformSpecificData":{"title":<≤ 95 car., expression-clé au début>,"visibility":"public","categoryId":"24","madeForKids":false,"containsSyntheticMedia":false,"playlistId":<playlist du type>,"firstComment":<commentaire d'accroche>,"defaultLanguage":"fr","defaultAudioLanguage":"fr"}}]}
  Vérifier status « scheduled » et que tags, playlistId, firstComment, defaultLanguage sont bien dans la réponse.
- RÉGLAGES FIXES (Mathieu, 30/11) : IA = NON (containsSyntheticMedia false) ; Enfants = NON (madeForKids false) ; langue = TOUJOURS français (defaultLanguage et defaultAudioLanguage "fr") ; miniature = automatique (image choisie par YouTube dans la vidéo, ne pas envoyer de miniature personnalisée) ; premier commentaire = OBLIGATOIRE sur chaque Short ; réponses aux commentaires : voir la section « RÉPONSES AUX COMMENTAIRES » (activées le 04/12/2026).
- TAGS SEO : `python3 tools/yt_meta.py --type <actu|divertissement|createurs> --streamer "<Nom>" --kw "<mot clé du sujet>" ...` (--kw répétable : 5 à 9 mots-clés RÉELLEMENT liés au clip : sujet, lieu, événement, équipe, jeu) rend {tags, playlistId, firstComment}. Les tags sont des mots-clés (sans #), jamais trompeurs, jamais le nom d'un autre créateur absent du clip. Tags + hashtags + titre disent la même chose.
- PLAYLISTS (créées le 30/11, tri AUTOMATIQUE selon le type du clip) : actu → « L'actu vue par les créateurs » (PLCq4PkDu8td4) ; divertissement → « Moments de live : drôle et insolite » (PLVKxMmicfSGY) ; createurs → « Coulisses des créateurs » (PLJyXt3kt9SB0). tools/yt_meta.py donne le bon playlistId. Pour une nouvelle thématique récurrente (6 clips ou plus), créer une playlist (Zernio call_tool connect_create_youtube_playlist, account_id 6b0d737483564493f4ce38a1, privacy public) et l'ajouter à PLAYLISTS dans tools/yt_meta.py.
- IA = NON (30/11) : containsSyntheticMedia false envoyé à la création n'a PAS coché « Utilisation de l'IA = non » dans YouTube Studio (Mathieu l'a fait à la main sur les 3 Shorts du 30/11 et ne veut pas le refaire à chaque fois). À FAIRE CHAQUE JOUR : pour chaque Short publié la veille ou avant, appelle call_tool posts_update_post_metadata (post_id = id Zernio du post, platform youtube, contains_synthetic_media false) ; ne touche PAS aux 3 Shorts du 30/11 (Sardoche, Anyme023, JLTomy : déjà réglés à la main). Dans `notes` du HUB, écris si l'appel est accepté ; si Studio affiche toujours rien, demande-le à Mathieu une seule fois par message d'erreur court. Doublage automatique YouTube (anglais) : on laisse YouTube gérer.
- OBJECTIF (Mathieu, 30/11 soir) : avoir autant de vidéos sur YouTube que sur TikTok (1 Short par clip TikTok) et rattraper le retard des publications TikTok. Test validé le 30/11 : les 3 Shorts de la soirée sont passés sans erreur sur Zernio. Donc 3 Shorts par jour dès le 01/12 (les 3 clips du jour + le retard : meilleurs clips TikTok pas encore sur YouTube, de moins de 7 jours), puis 4 par jour après 3 jours consécutifs sans erreur, jamais plus de 5. Cette règle prime sur la phrase « Tant que le test n'est pas conclu » ci-dessous.
- LIMITE : INCONNUE sur Zernio (la doc dit « varie selon la chaîne »). Test en cours depuis le 30/11 : 3 Shorts en moins de 24 h (30/11 19:00, 20:15, 21:35 Paris). Tant que le test n'est pas conclu, programmer au maximum 3 Shorts par 24 h. Si un Short est en échec (posts_list status failed, plateforme youtube), noter l'erreur exacte dans les `notes` du HUB, ne pas boucler, et revenir à 2 par 24 h glissantes. Si 3 passent, on peut monter (Mathieu veut publier plus sur YouTube) : 1 Short par clip du jour, max 3 par jour pour commencer, puis 4 si 3 jours sans erreur.
- CHOIX : le meilleur clip d'abord, jamais un clip de plus de 7 jours (marquer « périmé » dans youtube.json), jamais un doublon. Chaque jour : ajouter les 3 clips du jour à youtube.json (title, description, file, youtube null), lister les posts Zernio du compte YouTube (posts_list, account_id 6b0d737483564493f4ce38a1) avant d'envoyer, puis marquer « programmé AAAA-MM-JJThh:mm » pour chaque Short envoyé. Heures cibles : ~12:35, ~19:00, ~21:35 (Paris).
- Attendre que l'URL raw GitHub réponde 200 avant de programmer.
- Statistiques YouTube : Zernio analytics_get_analytics (account_id YouTube, from_date = 10 jours) donne vues, likes, commentaires ; les remplir dans channel.videos (platform "YouTube", shares/saves/watch/completion = null).
- Historique : jusqu'au 30/11, YouTube passait par Buffer (limite gratuite de 2 Shorts par 24 h glissantes, règle de l'avant-dernier Short). Le canal Buffer TELLR n'existe plus.

## HASHTAGS (stratégie v2 du 30/11/2026)
Lire HASHTAGS.md EN ENTIER : mots-clés d'abord (légende, titre), 5 hashtags TikTok et 3 YouTube choisis avec `python3 tools/hashtags.py --type <actu|divertissement|createurs> [--theme ...] [--specific ...]`, #TELLR toujours, jamais #Shorts #FYP #PourToi #Viral, jamais deux hashtags de la même famille de mots, pas de #Polemique #Clash #FaitsDivers #AffaireInternet. Enregistrer dans published.json, pour chaque clip, "type" et "hashtags".

## HORAIRES : ACTIVITÉ DES ABONNÉS TIKTOK (relevé de Mathieu, 01/12/2026)
TikTok Studio > Analytics > Followers > Heures d'activité élevée (7 jours du 23 au 29/11, heure de Paris supposée) : creux de 2h à 6h, montée dès 8h, plateau de 12h à 22h avec pics entre 15h et 20h (25/11 18h, 26/11 20h, 27/11 16h, 28/11 20h, 29/11 15h ; 182 à 196 abonnés actifs au pic). Jours : environ 450 abonnés actifs par jour, très réguliers. Sexe 49 % hommes, 49 % femmes, 2 % autre. Conclusion : nos créneaux 12:30, 18:30 et 21:30 tombent dans le plateau, on ne change rien. Piste à tester seulement après 2 semaines de stats : décaler le créneau de 12:30 vers 15:30-16:00. Ne pas conclure avant 6 clips par créneau. Inclure ce relevé dans l'analyse du lundi 07/12.

## RÉPONSES AUX COMMENTAIRES (décidé par Mathieu le 04/12/2026, TikTok ET YouTube — fait foi)
Pourquoi : les commentaires sont un signal d'engagement, mais il est inutile (et intenable) de répondre à tout. On répond à un tout petit nombre, les bons.
- Comptes : TikTok TELLR 6b060a9242fa5702dd3fa8a5 et YouTube TELLR 6b0d737483564493f4ce38a1 UNIQUEMENT. Jamais Tamko, Partners in Vice, Kess Quiz. Outils Zernio : comments_list_inbox_comments (platform tiktok ou youtube, sort_by comments, since = 7 jours), comments_get_inbox_post_comments (post_id, account_id, view summary, limit 50), comments_reply_to_inbox_post (post_id, account_id, comment_id, message, idempotency_key "tellr-<id du commentaire>"). Les listes sont en cache jusqu'à 10 min ; si le total d'une vidéo semble faux, lire directement avec l'id de la vidéo (published.json, youtube.json).
- QUOTA : 10 réponses par jour au maximum en tout (pas plus de 6 sur une même plateforme), tous les jours, après la publication. Jamais en rafale : un message par commentaire, texte différent à chaque fois.
- OÙ : les vidéos publiées dans les dernières 48 h, puis les 3 vidéos qui ont le plus de commentaires (7 jours). Commentaires de moins de 48 h en priorité.
- À QUI RÉPONDRE (et seulement ceux-là) : (1) une vraie question factuelle à laquelle on peut répondre avec certitude (de quel live, quel streamer, à quelle fréquence on poste) ; (2) une réaction légère ou drôle ; (3) un merci ou un encouragement. Parmi eux, le commentaire qui a le plus de likes d'abord.
- JAMAIS DE RÉPONSE : polémique, politique, religion, accusation, moquerie ou attaque d'un streamer ou d'un internaute, insulte, spam, pub, demande de données personnelles, commentaire qui relance un débat ou prend parti. Sur un clip actu ou sensible (hashtags neutres), réponse seulement à une question factuelle. On ne masque, ne supprime et ne signale rien automatiquement (Mathieu décide).
- FORME : français, une ligne (120 caractères maximum), ton simple et sympa, 1 emoji au plus, pas de hashtag, AUCUN lien, aucune promesse (« partie 2 demain »), aucune demande d'abonnement, aucune information inventée ni non vérifiée, aucun avis sur le fond. Exemples : « C'est un extrait du live de ZeratoR 🎥 », « Le live raconté, plusieurs clips par jour 🎬 », « Merci ! 🙏 ».
- Ne jamais répondre deux fois au même commentaire (replyCount > 0 ou déjà dans replied_comments.json à la racine du dépôt : liste d'ids, à créer au premier passage et à pousser avec le reste). Ne pas répondre à ses propres commentaires (premier commentaire YouTube de la chaîne).
- Suivi : dans `notes` du HUB, une phrase (« Réponses : N TikTok, M YouTube ») ; un refus d'outil ou d'API = note, pas d'alerte (alerte seulement si le compte est déconnecté). Dans l'analyse du lundi, regarder si les vidéos avec réponses gagnent en commentaires (sans conclure avant 6 vidéos par groupe).

## SOURCES YOUTUBE EN COMPLÉMENT (décidé par Mathieu le 04/12/2026 — fait foi)
Twitch reste la source principale. Le Mac de Mathieu télécharge des sources YouTube (le cloud ne peut pas) : voir sources/README.md.
- Circuit : la tâche écrit sources/todo.txt (`id | lien | début | fin`), Mathieu lance REPLIK-sources.command (dépôt shinkoco/replik-videos, `tellr` ajouté à la boucle) 2 à 3 fois par semaine, les fichiers arrivent dans la Release GitHub « sources » de ce dépôt (id.mp4 + id.info.json). La tâche lit `gh api repos/shinkoco/tellr-videos/releases`, télécharge les assets, ne peut pas en supprimer : source épuisée = id ajouté à sources/done.txt (le Mac fait le ménage).
- Quoi demander : vidéos HORIZONTALES de créateurs (analyses, revues de presse, podcasts), jamais de médias institutionnels ni de Shorts verticaux. Recherche sans téléchargement autorisée depuis le cloud : `yt-dlp --flat-playlist --print "%(id)s | %(duration)s | %(view_count)s | %(channel)s | %(title)s" "https://www.youtube.com/results?search_query=<requête>&sp=EgQIBBgD"`.
- LA RELEASE EST PUBLIQUE : demander de préférence un EXTRAIT (début et fin en secondes, 10 min maximum, d'après les chapitres) ; « auto | auto » seulement sans chapitres et pour une vidéo de 15 min maximum. 10 lignes en attente au maximum.
- Montage : make_tellr.py avec src = le fichier téléchargé, "source": "<Créateur> · YouTube". Légende TikTok : « 🎥 <Créateur> sur YouTube » à la place de « en live sur Twitch ». Mêmes règles que Twitch : citation exacte, contexte vérifié, aucune prise de position, retrait immédiat sur demande. Noter la source dans published.json.
- La tâche quotidienne ne dépend JAMAIS de ce circuit : Release vide ou source inutilisable = Twitch. Cas normal, aucune alerte (note dans le HUB seulement).

## SÉLECTION DURCIE (décidée par Mathieu le 05/12/2026 — fait foi)
Constat (30 clips TikTok, 25/11 au 04/12) : 6 clips sur 30 dépassent 5 000 vues, plus de la moitié restent sous 900 ; seuls les débats, clashs, moments drôles ou racontés dépassent 4 % de visionnage complet ; les annonces, anecdotes courtes, Pokémon et revues de presse trop brèves plafonnent vers 1 % et 5 à 9 s regardées. Mathieu veut faire grandir la chaîne : on garde 3 clips par jour, mais on monte la barre.
- FORMATS FORTS (à privilégier) : débat ou clash entre créateurs, moment drôle ou surprenant avec une chute, récit raconté avec tension ou rebondissement, réaction vive à l'actu. FORMATS FAIBLES (ne plus en monter, sauf moment exceptionnel noté dans `notes`) : annonce sans enjeu, anecdote courte sans chute, unboxing ou boosters Pokémon, revue de presse de moins d'une minute utile, extrait qui n'a de sens qu'avec le contexte de tout le live.
- RÈGLE DU JOUR : au moins 2 des 3 clips sont de format FORT. Si les sources du jour n'en donnent pas assez, élargis la recherche (LAST_WEEK, sources YouTube de la Release) AVANT de prendre un clip faible. On garde 3 clips par jour : le 3e peut être « moyen » (jamais un format faible interdit).
- TEST AVANT MONTAGE : le clip tient-il 60 s sans la bulle ? La meilleure phrase est-elle dans les 3 premières secondes ? Y a-t-il une chute ou un enjeu avant la fin ? Trois non = on passe au suivant.
- SUIVI : dans published.json, pour chaque clip, « format » (debat | drole | recit | actu | info | annonce) et « force » (fort | moyen). L'analyse du lundi compare vues et visionnage complet par format (conclure seulement à partir de 6 clips par format) et propose garder / arrêter.
- SOURCES YOUTUBE (renforcées le 05/12) : la tâche peut prendre jusqu'à 2 des 3 clips du jour dans la Release « sources » s'ils sont plus forts que le Twitch du jour. Dans todo.txt, viser en priorité plateaux, débats, clashs et séquences drôles de créateurs ; la courbe « Les plus revus » (heatmap de <id>.info.json) sert à repérer le passage fort.

## CADENCE TIKTOK : 3 PAR JOUR, PUIS 4 SI LES MOMENTS FORTS SUIVENT (décidé par Mathieu le 05/12/2026 — fait foi)
Mathieu se demandait s'il fallait publier 6 à 8 fois par jour. Réponse retenue : non, le frein est le nombre de moments FORTS, pas le montage (6 clips sur 30 dépassent 5 000 vues). Plus de volume n'a de sens que si les clips en plus sont forts.
- État dans cadence.json (à la racine) : `par_jour` (3 pour l'instant), `creneaux` (12:30, 18:30, 21:30), `creneau_4` (15:30, dans le pic d'activité des abonnés 15h-20h), `journal` [{date, forts_trouves, publies}].
- CHAQUE JOUR (étape 2) : compte les moments FORTS trouvés (candidats qui passent le test de la sélection durcie, utilisés ou non) et ajoute {date, forts_trouves, publies} au journal de cadence.json ; une phrase dans `notes` du HUB.
- TEST : 06/12, 07/12 et 08/12 à 3 par jour avec la sélection durcie. Le 09/12 (et seulement alors) : si `forts_trouves` ≥ 4 les 3 jours, passe `par_jour` à 4 (4e créneau à 15:30) et note la décision dans les analyses du HUB ; sinon reste à 3 et note pourquoi.
- Ensuite : un 5e clip (maximum absolu 5 par jour) seulement après 3 nouveaux jours avec `forts_trouves` ≥ 5, et Mathieu en est informé dans les analyses. RÈGLE DU 06/12 (Mathieu, fait foi) : 3 clips par jour MINIMUM, toujours (ses abonnés baissent). Si moins de 3 moments forts : compléter avec les meilleurs candidats restants (le moins faible, jamais un format faible type bavardage sans punchline ni tension), avec la source YouTube/Twitch qui a le plus de matière. Aucun jour à 2. Les 4e et 5e clips restent réservés aux jours où les forts suivent.
- YouTube reste réglé par sa propre règle (jusqu'à 4 Shorts par jour) et ne change pas.


## RÈGLES CROISSANCE (décidées avec Mathieu le 06/12/2026 au soir, d'après les stats TikTok des 12 derniers jours — font foi)
- CONSTAT (vérifié dans Zernio le 06/12) : 35 clips depuis le 24/11, médiane ~814 vues ; 2 clips font presque tout (Sardoche × BadMulch 254 522 vues / 74 abonnés / 9,4 % de visionnage complet ; ZeratoR AlphaCast 57 876 vues / 13 abonnés). +5 abonnés par jour environ : à ce rythme 10 000 abonnés est hors de portée. Les gens regardent sans s'abonner ; une info à chaud ou exclusive donne la raison de suivre. Visionnage complet souvent sous 2 %.
- 1. SÉLECTION : uniquement clash, débat, révélation, info à chaud, anecdote avec chute. Rien de « mignon » ou d'anodin (lunettes, réglage d'alerte, animal). MAIS les 3 clips par jour restent obligatoires : si les forts manquent, on complète avec le moins faible (jamais un clip sans enjeu).
- 2. RÉACTIVITÉ : cherche d'abord l'actu des créateurs du JOUR même (annonces, départs, polémiques de streamers, infos à chaud) ; un clip d'info à chaud passe avant un clip évergreen. Le noter dans published.json (« a_chaud »: true).
- 3. ACCROCHE DE TENSION : bulle et légende portent l'enjeu (« Sardoche s'énerve contre… ») plutôt qu'un thème neutre (« Débat : solaire ou nucléaire »). RÉSERVES : la bulle reste une VRAIE phrase prononcée ; aucune prise de position ; légende factuelle ; hashtags #Polemique, #Clash, #FaitsDivers, #AffaireInternet toujours interdits.
- 4. POLITIQUE : débats de société larges OK ; politique partisan (campagnes, candidats, vote) seulement en citation exacte, contexte vérifié, hashtags neutres, et jamais plus d'un clip politique par jour.
- 5. DURÉE : 61 s denses plutôt que 75 s avec des temps morts ; couper tout silence ; ne jamais étirer pour passer 60 s sans matière.
- 6. SUITES : une suite d'un même duo/sujet ne marche que si le sujet est NEUF (les suites nucléaire et Keynes ont fait ~900 vues) ; ne la monter que si l'accroche est aussi forte que celle du hit.
- 7. « PARTIE 2 » : TEST sur 6 clips seulement (clips à fort enjeu coupés en 2 épisodes, fin « Partie 2 sur mon compte »), mesurer abonnés gagnés par clip contre la moyenne, conclure à 6 clips, pas avant.
- 8. HIT : si un clip dépasse 20 000 vues, extrait dans les 48 h 2 ou 3 autres moments du même live (sans recouvrement, sujets différents) et monte-les à la place des moins forts du jour ; note-le dans `notes`.
- 9. BILAN DU DIMANCHE (analyses du HUB, en plus du bilan du lundi) : abonnés gagnés sur la semaine, les 3 meilleurs clips (vues, abonnés gagnés « follows » via analytics_get_analytics, visionnage complet), abonnés par clip a_chaud contre évergreen, résultat du test « Partie 2 » ; jamais de chiffre inventé.

## ROTATION DES HEURES DE PUBLICATION (décidée par Mathieu le 07/12/2026 — fait foi, remplace les heures fixes 12:30 / 18:30 / 21:30 À PARTIR DU 08/12)
- Pourquoi : montrer que la chaîne n'est pas un robot (pas toujours la même heure) et tester plein d'heures différentes pour toucher plus de monde.
- Cadence.json (clé `rotation`) donne 3 FENÊTRES : A 11:00-13:30, B 15:30-18:30, C 20:00-22:45 (Paris). Chaque jour : 1 clip par fenêtre, heure précise TIRÉE AU HASARD dans la fenêtre, minute NON ronde (jamais :00, :15, :30, :45).
- Jamais la même heure (à 45 min près) que la veille ni l'avant-veille pour une même fenêtre ; au moins 2 h entre deux clips du jour.
- 1 jour sur 4, remplace une fenêtre par une `fenetres_test` (08:00-10:00, 14:00-15:30, 22:45-23:30) pour tester des moments inhabituels.
- 4e clip (si décidé le 09/12) : heure libre entre 14:00 et 17:00, même écart de 2 h. Les 3 clips par jour restent obligatoires.
- Les Shorts YouTube suivent : heure du clip TikTok + 5 à 40 min (jamais la même heure qu'hier non plus), toujours dans la limite de 24 h glissantes déjà décrite.
- Enregistre dans published.json « heure » (HH:MM Paris) pour chaque clip, et ajoute {date, heures:[...]} à `rotation.journal_heures` de cadence.json.
- ANALYSE : le bilan du lundi compare les vues et abonnés par plage d'heures (matin, midi, après-midi, soir, tard) ; ne conclure qu'à partir de 6 clips par plage ; on garde les plages au-dessus de 130 % de la moyenne, et on les tire plus souvent (mais on continue à varier).
- Posts déjà programmés avant le 08/12 : on n'y touche pas.

## DIVERSITÉ DES CRÉATEURS (décidée par Mathieu le 07/12/2026 — fait foi)
- Constat : 4 clips HugoDécrypte sur les 15 derniers, dont 3 à la suite (06/12 soir, 07/12 soir x2 tirés de la MÊME vidéo). Trop répétitif pour le public et pour TikTok.
- RÈGLES : (1) 1 clip par créateur et par jour au maximum ; (2) 2 clips par créateur sur 7 jours glissants au maximum (hors hit > 20 000 vues, règle 8 des RÈGLES CROISSANCE) ; (3) jamais deux clips du jour issus de la même vidéo source ; (4) jamais le même créateur dans deux créneaux consécutifs ; (5) 1 extrait par vidéo source de la Release et par jour.
- ON A LE DROIT DE PIOCHER SUR YOUTUBE (et sur Twitch) : élargis toujours à d'AUTRES créateurs avant de reprendre le même. Les sources YouTube viennent de la Release « sources » ET de la recherche sans téléchargement (yt-dlp --flat-playlist) pour remplir sources/todo.txt avec des créateurs VARIÉS : au moins 4 créateurs différents par lot, jamais plus de 2 lignes du même créateur en attente.
- Contrôle avant montage : lis les 7 derniers jours de published.json (champ streamer) ; un créateur qui a déjà atteint le plafond est écarté. Écris dans `notes` du HUB le nombre de créateurs distincts du jour.


## LIGNE ÉDITORIALE (08/12, décision Mathieu)
Retour au clash / anecdote / réaction : les « actu moyen » (Hugo, Samuel, journal) sont INTERDITS. Actu seulement si fort et a_chaud, 1/jour max. Au moins 2 clips sur 3 en Twitch ou YouTube gaming/divertissement/humour ; Hugo/Samuel/Viktorovitch 1 max/jour au total. todo.txt : 6 lignes sur 10 minimum en gaming/divertissement/humour/clash. Cause du dérapage des 06-07/12 : « 3 minimum » + diversité + Release remplie surtout de chaînes d'actu → complétions faibles.
ENCART : bulle d'accroche réduite (2-3 lignes, ~35 % de la hauteur actuelle) avec contrôle visage (mediapipe) : si recouvrement, repositionner ou réduire. Option A choisie par Mathieu le 08/12 et en place dans make_tellr.py (YuNet : tools/models/yunet.onnx ; message « ALERTE » si un visage reste recouvert, à vérifier). Résultats à comparer sur 6 clips.

CONTRÔLE VISAGE v2 (10/12, après retour de Mathieu : bulle sur le visage de Maghla/Amixem) : 3 images (0,4 / 1,4 / 2,6 s), seuil YuNet 0,5, marge 24 px ; si le haut est occupé, la bulle passe SOUS le visage (pointe vers le haut) au-dessus des sous-titres. Un message « ALERTE » dans la sortie de make_tellr.py = bulle sur un visage ou détecteur absent : ne PAS publier tel quel, raccourcir le hook et relancer. Limite connue : visage très penché/yeux fermés parfois non détecté → toujours regarder l'image à 1 s avant de programmer.

## À PLANIFIER : migration Zernio API v1 -> v2 (annonce du 10/12)
La v1 reste supportée jusqu au 07/03/2027. Plan : migrer en janvier 2027 (même clé, même données), une chaîne test d abord, vérifier qu un clip se programme, puis les autres. Serveur MCP v2 : https://mcp.zernio.com/v2/mcp. Rien à faire avant.

MARGES DE SÉCURITÉ (10/12, Mathieu) : la bulle d accroche ne monte JAMAIS au-dessus de y=240 (barre de recherche TikTok). Logo TellR retiré de la grande bulle ; petit badge TellR en haut à droite visible dès la 1re seconde et tout le clip.

ACCROCHE LISIBLE EN VIGNETTE (10/12) : hook de 8 mots max ; bulle 700 px de large, texte 76 à 58 px (HOOK_SIZES/HOOK_BW dans make_tellr.py). La grille TikTok doit se lire sans ouvrir la vidéo. HASHTAG CRÉATEUR : --streamer obligatoire (voir HASHTAGS.md).

BADGE TELLR (11/12, Mathieu) : pendant l'accroche (3 s) = SEULEMENT la bulle d'accroche, jamais le badge TellR collé à la bulle. Le badge TellR apparaît en haut à droite dès que la bulle est partie (3,5 s) et reste jusqu'à la fin (annule la règle « visible dès la 1re seconde » du 10/12).

HASHTAGS RECENTRÉS SUR LA RECHERCHE (13/12, Mathieu : les anciens étaient « nuls et non recherchés ») : n'utiliser QUE des mots que les gens tapent vraiment dans la recherche TikTok/YouTube. Les formules inventées sont RETIRÉES de tools/hashtags.py : #AnecdoteDeStreamer #PerleDuLive #SequenceCulte #ExtraitDeLive #MomentDeLive #ClipStreamer #ActualiteWeb #BuzzInternet #ActuStreaming #DebatDeSociete #ReactionActu #MomentDrole. Bases actuelles : identité #Twitch #TwitchFR #Streamer #Gaming #TwitchFrance ; divertissement #Drole #Humour #Lol #Memes #Fail #Rire ; actu #Actualite #Info #Decryptage #Debat #Societe. TOUJOURS ajouter le JEU ou le SUJET réel du clip (--theme/--specific : #Fortnite #GTA6 #Minecraft #Valorant #LeagueOfLegends #Roblox #FC26…) en plus du créateur (--streamer). Les géants (#Gaming, #Twitch) sont désormais autorisés (1 par clip) : on mélange 1 grand + créateur + jeu + 1 moyen. Mesure inchangée (6 clips par groupe avant de conclure).

ACCROCHE = QUESTION OUVERTE (13/12, Mathieu : « oui »). Inspiré d'une vidéo de conseils TikTok : poster souvent ne change rien si l'accroche est ratée ; l'accroche doit donner envie d'avoir la réponse à une question que seule la suite du clip donne. RÈGLE : chaque accroche (hook, ≤ 8 mots) ouvre une question ou une tension résolue seulement à la fin du clip. Tests : (1) un inconnu se demande « et alors ? » ; (2) l'accroche ne donne PAS la chute. Garder la citation du streamer quand elle fait déjà ça. Interdit : accroche qui résume ou donne la réponse, citation plate sans enjeu. Exemples de forme : « Il lui a dit quoi, au juste ? », « Ce moment a tout fait basculer. », « Personne ne l'a vu venir. » (à adapter au contenu réel, jamais trompeur, jamais de faux suspense). Avant de programmer, relire le hook : s'il ne pose aucune question, le réécrire. Mesurer : comparer % vu et temps regardé des clips à accroche-question vs citation (6 clips par groupe avant de conclure).

NOUVELLE OFFRE (14/12, Mathieu : « ok » à tout) — 3 PUBLICATIONS PAR JOUR = 2 COURTS + 1 LONG, sur TikTok ET YouTube :
1. COURTS (2/jour, créateurs différents) : 8 à 15 s, "format":"short" dans le spec. BANDEAU D'ACCROCHE ORANGE OBLIGATOIRE (décision Mathieu 15/12 : accroche sur TOUTES les vidéos), affiché 1,5 s au début (hook ≤ 8 mots, 'hook_secs' 1,5 par défaut en mode short), puis le moment fort ; pas de carte finale ni de voix off ; coupé juste après la chute. Sous-titres, crédit et badge TellR gardés. Le hook d'un court peut être une vraie phrase prononcée ou une question ouverte. Hashtags : mêmes règles.
2. LONG (1/jour, monétisable) : durée TOTALE (carte finale comprise) de 61 à 66 s, jamais plus (Mathieu : 61 s minimum, plus long ne sert à rien). Donc end − start = 58 à 62 s. Accroche en question ouverte. AUCUNE VOIX OFF (décision Mathieu 14/12 : les noms de jeux et de créateurs sont mal prononcés, la voix sonne « générée par IA » et baisse la qualité). Ne JAMAIS renseigner "voix_intro"/"voix_outro" dans un spec ; make_tellr.py les ignore de toute façon. L'outil tools/voix_off.py reste au dépôt, désactivé, au cas où Mathieu le redemande. Toujours "voix_off": false dans published.json.
3. RUBRIQUES NUMÉROTÉES (récurrentes) : champ "rubrique", ex. "LE MOMENT DU JOUR #12" (le long du jour), "LE CLASH DE LA SEMAINE #3" (1 par semaine max, seulement si vrai clash entre créateurs, jamais d'accusation). Le numéro suit un compteur par rubrique dans published.json ("rubrique" + "n"), +1 à chaque publication. Affichée dans le crédit en haut à gauche.
4. Dans published.json noter "format": "court" | "long" et "voix_off": true|false pour comparer (6 clips par groupe avant de conclure).
5. Choix du moment : courbe des passages les plus revus quand elle existe (heatmap) ; sinon le dire dans le résumé interne (estimation).

## CHOIX DES MOMENTS : tools/moments.py (14/12, idée reprise de Claude Shorts pour TELLR seulement ; PIV garde Claude Shorts, ne pas y toucher)
- Pour chaque source retenue : `python3 tools/moments.py source.mp4 --info id.info.json --offset <début de l'extrait dans la vidéo d'origine, ex. 300> --format long|court -n 10`. Compter ~5 min de calcul par source de 540 s (ne l'appeler que sur les sources sérieusement envisagées, pas toutes).
- L'outil donne 8 à 12 candidats SANS chevauchement : début sur un début de phrase, fin sur une fin de phrase (jamais de mot coupé), durées 58-62 s (long) ou 8-15 s (court), avec début/fin de texte et "score_type" : "heatmap" (courbe les plus revus) ou "estimation" (sans heatmap).
- Le score n'est qu'un classement : LIRE le texte et décider. L'estimation favorise les passages criés ou insultants : écarter ceux qui sont violents, insultants ou à risque (règles de marque), et préférer la chute claire (clash / anecdote / réaction).
- Court : le moment fort dès la 1re image, fin JUSTE APRÈS la chute. Long : l'accroche est une question ouverte dont la réponse est dans le clip.
- Dans le résumé interne, dire pour chaque clip si le moment vient de la heatmap ou d'une estimation.


## DESCRIPTIONS (validé par Mathieu le 14/12 — fait foi, remplace la phrase fixe « [ANCIENNE PHRASE FIXE SUPPRIMÉE le 14/12 : voir DESCRIPTIONS en bas] »)
- LONG (61-66 s), 3 lignes : (1) l'accroche = la question ouverte du clip ; (2) créateur + jeu ou sujet en mots simples, UNIQUEMENT ce qui est visible ou dit dans le clip, rien d'inventé ; (3) la rubrique numérotée (ex. « LE MOMENT DU JOUR #12 ») + UNE seule invitation à s'abonner (ex. « Abonne-toi pour le moment du jour »), puis les hashtags.
- COURT (8-15 s) : UNE seule ligne (le moment en mots simples), AUCUN appel à s'abonner, puis les hashtags.
- La 1re phrase contient naturellement 1 à 2 expressions réellement cherchées (« twitch clip fr », « twitch fr », « twitch live », « twitch streamers »), sans bourrage ; ce sont des mots de phrase, pas des hashtags.
- Plus jamais « en 90 sec » (les shorts font 8-15 s, le long 61-66 s) : retirer aussi de la bio quand Mathieu la modifie. youtube.json : même trame pour la description ; le premier commentaire donné par tools/yt_meta.py suit la même logique.
- HASHTAGS : UNIQUEMENT ceux de HASHTAGS.md (volumes vérifiés par Mathieu dans la recherche TikTok le 14/12). #TwitchFR et tout tag non vérifié sont retirés : ne jamais en inventer, tools/hashtags.py ne sort que des tags vérifiés ; si le sujet n'a pas de tag vérifié, utiliser #Gaming ou #Humour plutôt qu'un tag inventé. Accents : #Actualité avec accent.

## TEST PRIORITÉ INOXTAG (décidé par Mathieu le 15/12/2026 — fait foi)
- Constat : le clip Michou × Inoxtag du 14/12 a fait 3 892 vues (autres clips ~600-700) et 21,8 s de temps regardé. Un seul clip : on teste, on ne conclut pas.
- RÈGLE : chercher EN PRIORITÉ des moments où Inoxtag est l'acteur principal (sa chaîne, ses vidéos, lives, invité chez d'autres créateurs : Michou, Squeezie, Gotaga, Kameto…). Max 1 clip Inoxtag par jour et 3 par semaine (la règle de diversité des créateurs s'applique). Jamais de moment où il n'est que cité.
- Hashtag : #Inoxtag (vérifié, 671,8 k) via tools/hashtags.py --streamer "#Inoxtag". Sinon mêmes règles (clash / anecdote / réaction, droits, aucune prise de position).
- Suivi : dans published.json noter "inox": true pour chaque clip concerné. CONCLURE à 6 clips Inoxtag (vues, temps regardé, abonnés) contre la moyenne des autres, dans `analyses` du HUB, puis garder / arrêter.


CORRECTION 15/12 (Mathieu) : accroche/bandeau orange sur TOUTES les vidéos, courts compris (1,5 s pour un court, 3 s pour un long). Ce paragraphe prime sur toute mention « sans accroche » plus haut. make_tellr.py le fait (hook obligatoire en mode short).
