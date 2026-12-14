# Hashtags et mots-clés TELLR — stratégie v2 (30/11/2026, fait foi)
Remplace la rotation de 10 combinaisons du 28/11. Sources : étude de Mathieu du 30/11 (hashtags_source.txt = ancienne version du 28/11 ; étude du 30/11 résumée ici et dans l'onglet ANALYSES du HUB), recoupée avec les consignes TikTok et YouTube.

## Principes
1. LES MOTS-CLÉS D'ABORD. TikTok lit la légende (surtout les 100 premiers caractères), le texte à l'écran et les paroles ; YouTube lit le titre et la description. Les hashtags renforcent ces mots, ils ne distribuent rien. Donc : la première phrase de la légende TikTok et le début du titre YouTube contiennent 1 ou 2 expressions que les gens cherchent, écrites naturellement (« Extrait de live : … », « Réaction : … », « Débat : … », « Réaction à l'actu : … »). Jamais de bourrage, jamais de formule piège à clics.
2. 5 hashtags en TikTok, 3 en YouTube. YouTube n'affiche que les 3 premiers hashtags de la description (au-dessus du titre) et ignore tous les hashtags au-delà de 15.
3. Jamais #FYP #PourToi #Viral. JAMAIS #Shorts (ni TikTok ni YouTube).
4. RÈGLE ABSOLUE (28/11) : jamais deux hashtags avec le même mot ou la même famille de mots dans une publication (Twitch, Stream, Live, Actu, Débat, Réaction, Moment, Humour/Drôle/Rire, Internet, Culture, Créateur, Gaming/Jeux, Foot, Clip). Exemples interdits : #ExtraitDeLive + #MomentDeLive ; #ClipStreamer + #StreamerFR ; #Debat + #DebatDeSociete. Le script tools/hashtags.py applique cette règle.
5. TAILLE. TELLR a environ 1 100 abonnés : privilégier les hashtags de niche (10 000 à 500 000 publications) plutôt que les géants. Repères non officiels (HashtagRadar et Hashtag Sonar, fin novembre) : #TwitchFR 202 k publications (3,9 Md de vues), #TwitchFrance 32,7 k, #TwitchMoments 539 k, #TwitchClips 2,7 M, #Streamer 9,2 M, #Twitch 20,7 M. #Twitch et #Streamer sortent de la rotation par défaut ; #TwitchClips et #TwitchMoments restent possibles quand le clip le justifie.
6. PERTINENCE. Un hashtag de thème n'est utilisé que si le sujet est réellement dans la vidéo. Pas de #Gaming sur un drama, pas d'humour sur une actu sérieuse.
7. EXCLUSIONS ÉDITORIALES. Jamais #FaitsDivers #Polemique #Controverse #Clash #AffaireInternet #Scandale : ils vont contre nos exclusions (drames privés, accusations non prouvées, harcèlement). Sur un sujet politique ou sensible : uniquement des hashtags neutres (#Actualite #Debat #Decryptage #Politique #Societe + le sujet). #DramaTwitch seulement pour un différend public entre streamers, présenté factuellement.
8. FORMAT. Sans espace, sans accent, sans tiret, en CamelCase (#TwitchFR, #MomentDrole). L'étude contenait des erreurs à ne pas reproduire : « #debat twitch », « #fou rireenlive ».
9. Les hashtags dont le volume n'est pas vérifié sont des TESTS, pas des acquis (seuls #TwitchFR, #TwitchFrance, #TwitchClips, #TwitchMoments ont des repères chiffrés). La mesure tranche (voir plus bas).

## Les bases (tools/hashtags.py contient les mêmes listes)
- Base A, identité (1 par publication TikTok) : #TwitchFR #StreamerFR #CultureInternet #TwitchFrance #ExtraitDeLive #ClipStreamer #ActualiteWeb #MomentDeLive
- Base B, actualité et débats : #Actualite #Decryptage #Debat #ReactionActu #Societe #ActuStreaming #BuzzInternet #DebatDeSociete
- Base C, divertissement et insolite : #MomentDrole #Insolite #SequenceCulte #FouRire #Fail #PerleDuLive #AnecdoteDeStreamer
- Base D, créateurs et argent : #CreateursFrancais #EconomieDesCreateurs #CreateurDeContenu #Entrepreneuriat #Influenceur #BusinessEnLigne
- Base E, thèmes (UNIQUEMENT si le sujet est dans la vidéo) : sport #Football #PSG #Mercato #FootballFR #Esport ; culture #CulturePop #Pokemon #Manga #Cinema #Series #Musique ; jeu vidéo #JeuxVideo #GamingFR #ActuGaming ; société et actu #Politique #Societe #Economie ; argent #Entrepreneuriat.
- Spécifiques : le sujet, la personne ou l'événement précis quand un hashtag existe (ex. #Arcom, #PSG). Jamais inventé au hasard.

## Comment choisir (à chaque clip)
1. Classer le clip : actu (revue de presse, analyse, débat, réaction à l'actu), divertissement (drôle, insolite, anecdote) ou createurs (créateurs, argent, business).
2. Lancer : `python3 tools/hashtags.py --type <actu|divertissement|createurs> --streamer "#NomDuCreateur" [--theme "#Football"] [--specific "#PSG"]` (theme et specific répétables). La sortie donne les 5 hashtags TikTok et les 3 hashtags YouTube, déjà contrôlés (famille de mots, interdits, doublons). L'indice de rotation est le nombre de clips de published.json.
3. RÈGLE DU 10/12 (Mathieu) : TOUJOURS le hashtag du créateur/streamer dont vient le clip (--streamer), pour attraper les recherches sur son nom : #Squeezie #Michou #Amixem #Anyme #Domingo #Locklear #Gotaga #Kameto #HugoDecrypte… (nom de sa chaîne, CamelCase, sans accent, jamais inventé : s'il n'existe pas ou est douteux, vérifier dans l'app). 5 hashtags TikTok EN TOUT : #TELLR + créateur + spécifique/type + identité/thème. YouTube (3) = #TELLR + créateur + sujet ou type. Exception sensible : sur un clip politique ou une accusation, pas de hashtag d'une personne visée, seulement celui de la chaîne source.
4. Relire : remplacer un hashtag qui ne colle pas au sujet, puis relancer. #TELLR reste toujours.

## Mesure (pour recentrer et percer dans la niche)
- À chaque clip, enregistrer dans published.json : "type" (actu | divertissement | createurs) et "hashtags" (les 5 TikTok).
- Bilan dans l'onglet ANALYSES du HUB, chaque lundi : vues moyennes par type, par base (A, B, C, D) et par hashtag. Conclure seulement à partir de 6 clips par groupe. Retirer un hashtag s'il a servi au moins 6 fois et reste sous 60 % de la moyenne générale ; promouvoir (le garder plus souvent) celui qui reste au-dessus de 130 %. Écrire la décision (garder / retirer / tester) dans l'analyse, jamais de chiffre inventé.
- Facultatif, à faire par Mathieu dans l'app : tendances hashtags France dans le TikTok Creative Center et « Recherches des followers » de Creator Search Insights (accessible, selon Metricool, à partir de 1 000 abonnés : non vérifié). Les tâches ne s'en servent pas.

## HASHTAGS À VÉRIFIER DANS L'APP (01/12/2026)
#HumourDeStreamer retiré (Mathieu : il n'existe pas sur YouTube, et rien ne prouve son volume sur TikTok). Seuls #TwitchFR, #TwitchFrance, #TwitchClips et #TwitchMoments ont des repères chiffrés ; tous les autres des bases A à E sont des TESTS issus d'une étude non vérifiée. Vérification à faire dans l'app TikTok : saisir le mot dans la recherche, ouvrir l'onglet Hashtags, regarder le nombre de vues ; sur YouTube, cliquer le hashtag d'une vidéo publiée et voir s'il existe d'autres vidéos. Un hashtag à moins de 10 000 vues TikTok, ou sans autre vidéo sur YouTube, sort des bases. Ne jamais inventer un hashtag.

HASHTAGS RECENTRÉS SUR LA RECHERCHE (13/12, Mathieu : les anciens étaient « nuls et non recherchés ») : n'utiliser QUE des mots que les gens tapent vraiment dans la recherche TikTok/YouTube. Les formules inventées sont RETIRÉES de tools/hashtags.py : #AnecdoteDeStreamer #PerleDuLive #SequenceCulte #ExtraitDeLive #MomentDeLive #ClipStreamer #ActualiteWeb #BuzzInternet #ActuStreaming #DebatDeSociete #ReactionActu #MomentDrole. Bases actuelles : identité #Twitch #TwitchFR #Streamer #Gaming #TwitchFrance ; divertissement #Drole #Humour #Lol #Memes #Fail #Rire ; actu #Actualite #Info #Decryptage #Debat #Societe. TOUJOURS ajouter le JEU ou le SUJET réel du clip (--theme/--specific : #Fortnite #GTA6 #Minecraft #Valorant #LeagueOfLegends #Roblox #FC26…) en plus du créateur (--streamer). Les géants (#Gaming, #Twitch) sont désormais autorisés (1 par clip) : on mélange 1 grand + créateur + jeu + 1 moyen. Mesure inchangée (6 clips par groupe avant de conclure).

## VOLUMES VÉRIFIÉS DANS LA RECHERCHE TIKTOK (14/12, captures de Mathieu, onglet Hashtags ; nombre de publications)
- Identité / Twitch : #twitch 41,9 M · #twitchclips 5,1 M · #twitchmoments 901,1 k · #twitchtok 715,6 k · #twitchstream 265,9 k · #twitchcommunity 108,7 k · #twitchgaming 108,6 k · #twitchmoment 45,1 k · #twitchlive 52,2 k · #twitchfrancais 5,8 k · #twitchdrama 6 k (évité : proche de #Drama/#Clash).
- Streamer : #streamer 21,5 M · #streamers 1,2 M · #streamerclips 398,6 k · #streamerlife 298,4 k · #streamerclip 170,5 k · #streamerdrama 13,3 k (évité).
- Gaming : #gaming 93,9 M · #gamingclips 6,2 M · #game 57,2 M · #fortnite 77,7 M · #fortniteclips 15,2 M · #fortnitememes 5,3 M · #fortnitecommunity 499,1 k.
- Humour : #humour 28,4 M. (#drole, #lol, #memes, #fail, #rire : PAS ENCORE VÉRIFIÉS.)
- Créateurs : #michou 491,5 k · #inoxtag 671,8 k · #gotaga 70,1 k · #kameto 34,5 k. Variantes avec emoji, fautes ou quelques dizaines de publications : à ignorer. Autres créateurs : taper le nom dans la recherche avant de l'utiliser.
- Les suggestions de recherche TikTok (mots que les gens tapent) : « twitch clip fr », « twitch fr », « twitch live », « twitch streamers ». Les utiliser dans la PREMIÈRE PHRASE de la légende (mots-clés), pas comme hashtags.
- Reste à vérifier par Mathieu : actu / débat / réaction (#actualite, #info, #debat, #reaction), humour (#drole, #lol, #memes, #fail, #mdr), entrepreneurs (#entrepreneur, #youtubeur, #createurdecontenu).
Règle : un hashtag de cette liste a un volume réel ; ceux de plus de 20 M sont des « géants » (1 par clip maximum). Préférer le moyen (50 k à 5 M) : #twitchclips, #twitchmoments, #streamerclips, #gamingclips, #fortniteclips + le créateur.

## VOLUMES VÉRIFIÉS, SUITE (14/12, 2e série de captures de Mathieu)
- Actu : #actualité 419,1 k (avec accent : c'est la forme qui a du volume ; #actualités 100,2 k) · #info 3,7 M · #debat 303,1 k.
- Réaction : #reaction 10,1 M · #reactions 766,7 k · #reactionvideo 746,2 k · #react 23,2 M.
- Humour : #drole 5,5 M · #fail 18,5 M · #fails 1,4 M.
- Créateurs : #entrepreneur 11,9 M · #entrepreneurs 358,6 k · #entrepreneurtok 308,2 k · #entrepreneurtips 117,1 k · #youtubeur 72,8 k · #createur 123,5 k · #createurfrancais 23,5 k · #createurtiktok 17,1 k · #createurs 10,7 k · #contenu 95,2 k.
- NON retrouvés dans les captures donc RETIRÉS des bases : #Decryptage #Societe #Influenceur #Entrepreneuriat #CreateurDeContenu #Lol #Memes #Rire (à revérifier si besoin).
- ACCENTS : sur TikTok, utiliser la forme AVEC accent quand c'est elle qui a le volume (#Actualité). tools/hashtags.py gère les accents dans le contrôle des familles de mots. Ne jamais mettre d'accent sur un hashtag dont la forme sans accent est celle vérifiée.
