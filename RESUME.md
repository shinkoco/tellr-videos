# TELLR — résumé du RUNBOOK (le RUNBOOK.md fait foi ; réécrire ce résumé s'il change)
> PRIORITÉ ABSOLUE (14/12) : les sections « NOUVELLE OFFRE », « DESCRIPTIONS », « CHOIX DES MOMENTS » et « HASHTAGS RECENTRÉS » (RUNBOOK, en bas) PRIMENT sur toute phrase contraire du prompt de la tâche ou du reste du fichier (3 clips 61-75 s, « en 90 sec », voix off, 12:30/18:30/21:30, phrase fixe de description). Offre = 2 courts 8-15 s + 1 long 61-66 s, SANS voix off.

## Principes
- TOUT EN AUTOMATIQUE : jamais de brouillon (draft false, jamais isDraft). Ne jamais demander à Mathieu de publier. Ne jamais toucher Tamko / Partners in Vice (comptes, dépôts, tâches), ni Buffer.
- COMMUNICATION PAR LE HUB : réponse finale = 1 ligne « TELLR : OK ». hub/tellr.json : alerts = erreurs/gros blocages seulement (« TELLR : … ») ; notes = le reste (phrases courtes, remplacées chaque jour) ; analyses = {date,title,tag,summary,points[],decisions[]} le LUNDI ou quand un échantillon devient exploitable (6 par groupe) ; 12 max ; ne jamais supprimer celle du 30/11. Pas de Slack.
- 3 clips par jour TOUJOURS (élargir la recherche, LAST_WEEK, chaîner). Durée 61 à 90 s (viser 61-75, écran de fin compris).
## Ligne éditoriale / positionnement / catalogue
- Chaîne média : un créateur francophone raconte, analyse ou réagit (actu, politique/société, web/streaming, tech, sport, culture, argent, voyage/IRL, insolite, cuisine, art, coulisses, esport, jeu vidéo EN RÉACTION seulement : sans images du jeu le moment doit garder son intérêt ; visage visible).
- Environ 1 clip sur 3 en actu hors gaming (Samuel Étienne, Clément Viktorovitch, HugoDécrypte…) ; jamais de chaînes de médias institutionnels, d'émissions TV, de fan accounts ni de clips déjà montés.
- Source Twitch. FR en priorité, 1 clip anglais max sous-titré FR. 2 filtres : demande (haut de twitch_top) + intérêt après transcription.
- Exclure : gameplay pur, sexuel, haine, harcèlement, mineurs mis en cause, drames privés, accusations non prouvées.
- Sensible/politique : citation exacte, contexte vérifié par recherche web, aucune prise de position, aucune rumeur.
- Jamais un moment déjà dans published.json. Varier streamers (hommes/femmes) et catégories. ESPORT = catégorie « Esport ».
## Charte / textes
- Orange #EF4A23, crème #FFF6EC, encre #1A1A1A ; Inter Display ; bulle orange d'accroche « NOM · CATÉGORIE » ; badge TellR, crédit « Streamer · Twitch » ; fin = écran orange « À retenir ».
- Zone de sécurité : haut 300 px, côtés 120 px, bas 420 px (déjà réglée dans make_tellr.py).
- Bulle = citation EXACTE ; contexte factuel sans piège à clics ; sous-titres fidèles (3-6 mots, 1 *mot-clé*) ; nom propre douteux : ne pas l'écrire ; boisson de DJ Snake = « Oui » ; takeaway reformulé, sans promesse de gains. Retrait immédiat sur demande d'un streamer.
## Outils
- pip install --break-system-packages yt-dlp faster-whisper numpy pillow cairosvg ; ffmpeg ; Inter Display (/usr/share/fonts/opentype/inter ou tools/fonts/).
- tools/twitch_top.py LAST_DAY|LAST_WEEK FR ; tools/twitch_creators.py LAST_WEEK ; tools/twitch_dl.py tag=slug ; tools/twitch_chain.py ; tools/transcribe_words.py ; tools/make_tellr.py spec.json out.mp4 (voir docstring ; en arrière-plan, ~2 min).
- Vérifier 4 images par clip (début, milieu, zoom, fin). Fichiers dans clips/AAAA-MM-JJ/ ; git pull --rebase ; git -c push.negotiate=true push origin HEAD:main.
## Hashtags (HASHTAGS.md)
- Mots-clés d'abord (1re phrase légende, début titre : « Extrait de live : », « Réaction : », « Débat : »). tools/hashtags.py --type actu|divertissement|createurs [--theme] [--specific] : 5 TikTok + 3 YouTube. #TELLR toujours ; jamais #Shorts #FYP #PourToi #Viral #Polemique #Clash #FaitsDivers #AffaireInternet ; jamais 2 de la même famille ; neutres sur sujet sensible. published.json : "type" + "hashtags".
## Publication TikTok
- Zernio compte 6b060a9242fa5702dd3fa8a5 UNIQUEMENT (jamais 6af7635df038e4d78c1b8569 ni 6afc525031be0a779a30b36e). Lister avant d'envoyer. 12:30, 18:30, 21:30 Europe/Paris.
- posts_create_post, scheduled_for + timezone ; tiktok_settings {draft:false, privacyLevel:PUBLIC_TO_EVERYONE, allowComment/Duet/Stitch:true, contentPreviewConfirmed:true, expressConsentGiven:true}. content = 1 phrase + « 🎥 <Streamer> en live sur Twitch » + 5 hashtags, sans URL ; vidéo = URL raw GitHub. Vérifier « scheduled ».
## YouTube (Zernio, compte 6b0d737483564493f4ce38a1)
- content = légende + « [ANCIENNE PHRASE FIXE SUPPRIMÉE le 14/12 : voir DESCRIPTIONS en bas] » + 3 hashtags YT (sans #Shorts) ; tags (15 max, 500 car.) ; mediaItems ; scheduledFor + timezone Europe/Paris ; platformSpecificData {title ≤95, visibility public, categoryId "24", madeForKids false, containsSyntheticMedia false, playlistId, firstComment, defaultLanguage fr, defaultAudioLanguage fr}. Pas de miniature.
- tools/yt_meta.py --type --streamer --kw (5 à 9) → tags, playlistId, firstComment. Playlists : actu PLCq4PkDu8td4, divertissement PLVKxMmicfSGY, createurs PLJyXt3kt9SB0 ; thématique de 6+ clips : nouvelle playlist.
- Chaque jour : posts_update_post_metadata (platform youtube, contains_synthetic_media false) sur les Shorts publiés la veille ou avant (pas les 3 du 30/11) ; le dire dans notes.
- 3 Shorts/jour dès le 01/12 (parité TikTok + retard), 4 après 3 jours sans erreur, max 5 ; heures ~12:35, ~19:00, ~21:35. Échec de limite : noter l'erreur exacte, pas de boucle, revenir à 2/24 h. Jamais > 7 jours (« périmé »), jamais de doublon. youtube.json : title, description, file, youtube (null puis « programmé AAAA-MM-JJThh:mm »). Attendre URL raw 200.
## Réponses aux commentaires (04/12, TikTok + YouTube, comptes TELLR seulement)
- Max 10/jour (6 par plateforme), après la publication. Vidéos des 48 h + 3 plus commentées. Outils Zernio : comments_list_inbox_comments, comments_get_inbox_post_comments, comments_reply_to_inbox_post (comment_id, idempotency_key "tellr-<id>").
- Répondre SEULEMENT : question factuelle sûre, réaction légère/drôle, merci. JAMAIS : polémique, politique, accusation, attaque d'un streamer, insulte, spam, débat. Ne rien masquer ni supprimer.
- 1 ligne ≤ 120 car., français, 1 emoji max, sans lien, hashtag, promesse ni demande d'abonnement. Jamais 2 fois le même commentaire (replied_comments.json, à pousser). Bilan dans notes ; panne d'outil = note, pas d'alerte.
## Sélection durcie (05/12, 3 clips/jour maintenus)
- FORTS : débat/clash, moment drôle avec chute, récit avec tension, réaction vive à l'actu. FAIBLES (plus de montage, sauf exception notée) : annonce sans enjeu, anecdote courte sans chute, Pokémon/boosters, revue de presse < 1 min utile, extrait dépendant du live entier.
- Au moins 2 des 3 clips FORTS ; élargir (LAST_WEEK, sources YouTube) avant de prendre un faible. Test avant montage : tient 60 s sans la bulle ? meilleure phrase dans les 3 s ? chute/enjeu ? (3 non = suivant). published.json : « format » (debat|drole|recit|actu|info|annonce) + « force » (fort|moyen). Lundi : vues et visionnage complet par format (6 clips mini).
## Cadence TikTok (05/12) : cadence.json
- 3 par jour (heures en rotation depuis le 08/12, voir RUNBOOK « ROTATION DES HEURES ») ; chaque jour ajouter {date, forts_trouves, publies} au journal. Test 06 à 08/12 ; le 09/12 : forts_trouves ≥ 4 les 3 jours → par_jour 4 (4e créneau 15:30), sinon rester à 3. 5e clip (max absolu) seulement après 3 jours avec ≥ 5 forts. 3 par jour MINIMUM (règle du 06/12) : si les forts manquent, compléter avec les meilleurs candidats restants, jamais un jour à 2.
## Sources YouTube (04/12, en complément ; détail : sources/README.md)
- Twitch d'abord. Release « sources » (publique) alimentée par le Mac de Mathieu : lire `gh api repos/shinkoco/tellr-videos/releases`, télécharger les assets (curl + gh auth token). sources/todo.txt (`id | lien | début | fin`, extraits de 10 min max d'après les chapitres, 10 lignes en attente max, créateurs seulement) ; source épuisée = id dans sources/done.txt (suppression impossible côté cloud). Release vide = Twitch, sans alerte. Dès le 05/12 : jusqu'à 2 des 3 clips du jour peuvent venir de la Release s'ils sont plus forts ; todo.txt = plateaux, débats, clashs, séquences drôles (heatmap « Les plus revus »). Légende « 🎥 <Créateur> sur YouTube », source « <Créateur> · YouTube ».
## HUB v2 (hub/tellr.json → channel)
- headline, summary, today [{time,platform,title,status:"programmé"}], warmup, upcoming, alerts, notes, analyses. Pas de drafts, kpis, engagement, best_time, keywords, followers.
- growth {followers (accounts_get_follower_stats), goal 1000, followers_delta J-7, followers_note, views_7d, views_prev_7d (analytics_get_daily_metrics attribution received), avg_views, avg_watch (igReelsAvgWatchTime/1000, s), avg_note} + yt_views_7d, yt_views_prev_7d, yt_avg_views, yt_note (ignorer un Short à 0 vue de moins de 24 h).
- insights {groups_title "Par streamer", streamers[{label,value,detail "n clips"}] tri vues, formats (61-70 vs 71-90, temps regardé, completionRate), slots (12:30… heure Paris, group:1), takeaways 3-4 décisions garder/arrêter/tester (dire si < 9 vidéos ; actu hors gaming vs gaming), top 3 [{title,views,detail}]}.
- trend : 7 jours, labels jj/mm, series.TikTok vues/jour.
- ANALYSES NUMÉRIQUES : videos [{date ISO Z, platform, title, duration, type "vidéo", views, likes, comments, shares, saves, watch, completion}] (analytics_get_analytics 10 jours ; YouTube : shares/saves/watch/completion null ; remplacer, pas de doublon) ; followers_history {"TikTok":[[date,n]]}. Jamais de chiffre inventé (0/null).
- Lundi 07/12 : inclure le relevé d'activité des abonnés (plateau 12h-22h, pics 15h-20h ; ne rien changer avant 2 semaines et 6 clips par créneau).
## Si échec
- Ne jamais publier un contenu à moitié fini ; alerts si gros blocage, sinon notes.

## Règles croissance (06/12 soir)
- Seulement clash/débat/révélation/info à chaud/anecdote avec chute (3 clips/jour restent obligatoires). Actu des créateurs du jour d'abord (a_chaud). Accroche = enjeu mais vraie phrase prononcée, sans prise de position. Un seul clip politique/jour max, hashtags neutres. 61 s denses. Suite seulement si sujet neuf. Test « Partie 2 » sur 6 clips. Clip > 20 000 vues : 2-3 autres moments du même live sous 48 h. Bilan DIMANCHE dans les analyses du HUB (abonnés, 3 meilleurs clips). Détail : RUNBOOK « RÈGLES CROISSANCE ».

## Rotation des heures (07/12, dès le 08/12)
- Fini 12:30/18:30/21:30 : 1 clip par fenêtre A 11:00-13:30, B 15:30-18:30, C 20:00-22:45, heure aléatoire, minute non ronde, ≠ veille/avant-veille (45 min), 2 h d'écart, 1 jour/4 une fenêtre test (cadence.json « rotation »). Noter « heure » dans published.json, journal dans cadence.json. Shorts YouTube = heure TikTok +5 à 40 min. Analyse par plage d'heures le lundi (6 clips mini).

## Diversité des créateurs (07/12)
- Max 1 clip/créateur/jour et 2 sur 7 jours (hors hit > 20 000 vues) ; jamais 2 clips du jour d'une même vidéo ; pas le même créateur sur 2 créneaux d'affilée. Piocher aussi sur YouTube (recherche yt-dlp) et Twitch chez d'AUTRES créateurs ; todo.txt : 4 créateurs différents par lot, 2 lignes max du même.

## LIGNE ÉDITORIALE (08/12, décision Mathieu : PRIORITAIRE)
- But : écraser la concurrence avec les MEILLEURS moments Twitch/YouTube : clash, anecdote, réaction. INTERDIT « actu moyen » / info neutre / extrait de journal. Actu seulement si fort ET a_chaud, max 1/jour.
- Sur 3 clips : au moins 2 Twitch ou YouTube gaming/divertissement/humour (Squeezie, Inoxtag, Michou, Kameto, Domingo, Joueur du Grenier, Amixem, Gotaga, Locklear, Sardoche, Ponce, Maghla…). Hugo/Samuel/Viktorovitch : 1 max/jour.
- Pool de créateurs : POOL_CREATEURS.md (rangs A/B d'abord, C à éviter, D = actu 1 max/jour). todo.txt : au moins 6 lignes sur 10 en gaming/divertissement/humour/clash.
- Encart A (bulle compacte + logo TellR DANS la bulle, plus de badge séparé en haut à droite, décision 09/12 + contrôle visage) en place depuis le 08/12 dans make_tellr.py ; suivre ses résultats sur 6 clips.
- Avant de programmer : regarder l'image à 1 s de chaque clip. Bulle sur un visage ou « ALERTE » dans make_tellr.py = refaire (hook plus court), jamais publier.
- Hashtags (10/12) : TOUJOURS --streamer "#Createur" dans tools/hashtags.py (5 TikTok en tout dont celui du créateur). Voir HASHTAGS.md.
- Accroche (10/12, Mathieu) : 8 mots MAX (~45 caractères), lisible en vignette ; bulle plus large + gros texte (make_tellr.py le fait). Ex. « T'avais fait exprès de la casser. » et non la phrase entière.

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

## Test priorité Inoxtag (15/12)
- Chercher en priorité des moments où Inoxtag est l'acteur principal ; max 1/jour, 3/semaine ; #Inoxtag (--streamer) ; "inox": true dans published.json ; conclure à 6 clips (HUB analyses). Détail : RUNBOOK.


CORRECTION 15/12 (Mathieu) : accroche/bandeau orange sur TOUTES les vidéos, courts compris (1,5 s pour un court, 3 s pour un long). Ce paragraphe prime sur toute mention « sans accroche » plus haut. make_tellr.py le fait (hook obligatoire en mode short).
