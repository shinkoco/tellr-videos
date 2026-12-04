# Sources YouTube de TELLR (téléchargées depuis le Mac de Mathieu)

Twitch reste la source principale. YouTube bloque les téléchargements depuis le cloud, pas depuis un ordinateur perso.
Circuit (le même que REPLIK, script REPLIK-sources.command du dépôt shinkoco/replik-videos, avec `tellr` dans la boucle) :
1. La tâche écrit les liens dans `todo.txt` (format `id | lien | début | fin`) et pousse.
2. Mathieu double-clique sur le script (2 à 3 fois par semaine) : le Mac télécharge chaque source (1080p max) et son `<id>.info.json` dans la Release GitHub « sources » de ce dépôt (hors historique git).
3. La tâche lit la Release : `gh api repos/shinkoco/tellr-videos/releases`, puis télécharge chaque asset (`curl -L -H "Accept: application/octet-stream" -H "Authorization: token $(gh auth token)" <asset.url>`). Elle ne peut PAS supprimer d'asset : quand une source est épuisée, elle ajoute son id dans `done.txt` et le Mac fait le ménage.
4. Release vide = la tâche prend Twitch, sans rien changer d'autre. La tâche quotidienne ne dépend JAMAIS de ce circuit.
