# Pool de créateurs TELLR (08/12/2026, liste de Mathieu)
Sources : classement Influence4You des youtubeurs FR (14/01/2026, par abonnés) et Gaming Campus (streamers Twitch, relevé du 11/11/2026).
Règles : max 1 clip/créateur/jour, 2/7 jours ; au moins 2 des 3 clips du jour dans les rangs A et B ; clash / anecdote / réaction uniquement.

## A — Streamers/youtubeurs à lives et moments forts (priorité)
Squeezie (20 M YT, 5,9 M Twitch), Michou et MichouOff, Inoxtag, Amixem, Gotaga, Anyme, Locklear, Kameto, Domingo, Aminematue, Doigby, Mastu, Joyca, Mister V, Nico Capone, LeBouseuh, Zack Nani, ZeratoR, RebeuDeter, JL Tomy, Wankil Studio, Joueur du Grenier, Sardoche, Maghla.

## B — Humour / culture web / divertissement (sur vidéos longues, pas de sketchs courts)
Adel Sami / Adel Amira (analyse culture pop), Cyprien, Norman, Mcfly et Carlito, Tonyczh, Neo & Swan, Dimerci TV, SEB, ANDY, Kevin Tran, Anas, Jeanfils, Natoo, CYRILmp4, IbraTV, Hugoposé, Dr Nozman.

## C — À éviter pour TELLR (pas de moment parlé exploitable ou format déjà clippé)
Tibo InShape (fitness), Tuvok12 (compilations de fails d'autres), Lama Faché (mystères), Rémi Gaillard, Furious Jumper, FastGoodCuisine, Sarah Lezito, L'atelier de Roxane, Bigorneaux & Coquillages.

## D — Actu / débat (1 max par jour, a_chaud et fort seulement)
HugoDécrypte, Samuel Étienne, Clément Viktorovitch, Jean Massiet.

Méthode : trouver la vidéo avec `yt-dlp --flat-playlist --print "%(id)s|%(channel)s|%(duration)s|%(view_count)s|%(title)s" "ytsearch6:<nom>"` ; préférer les rediffs de lives (« Replay », « VOD ») ; fenêtre de 9 min d'après la heatmap (`yt-dlp -j --no-download`, champ heatmap). La connexion au proxy refuse parfois : attendre 10 s et réessayer.
