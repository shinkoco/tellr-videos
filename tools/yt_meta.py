#!/usr/bin/env python3
"""Métadonnées YouTube d'un Short TELLR (Zernio) : tags SEO (500 car. max), playlist, premier commentaire.
Usage : python3 tools/yt_meta.py --type actu|divertissement|createurs --streamer "Nom" [--kw "mot clé" ...]
Rend un JSON {tags, playlistId, firstComment}. Les tags sont des MOTS-CLÉS (pas des hashtags), séparés, sans # ;
les clips sont toujours en français, IA = non, enfants = non (réglés dans posts_create_post)."""
import argparse, json
PLAYLISTS = {  # créées le 30/11/2026 sur la chaîne YouTube TELLR (compte Zernio 6b0d737483564493f4ce38a1)
 "actu": "PLCq4PkDu8td4",            # L'actu vue par les créateurs
 "divertissement": "PLVKxMmicfSGY",  # Moments de live : drôle et insolite
 "createurs": "PLJyXt3kt9SB0",       # Coulisses des créateurs
}
BASE = ["TELLR", "Le Live Raconté", "extrait de live", "clip Twitch", "Twitch France", "streamer français",
        "créateurs de contenu", "live Twitch", "moment de live", "clip de stream"]
BYTYPE = {
 "actu": ["actualité", "actu des créateurs", "actu streaming", "revue de presse", "débat", "réaction", "analyse", "actu en 90 secondes"],
 "divertissement": ["moment drôle", "clip drôle", "insolite", "humour de streamer", "best of Twitch", "réaction de streamer", "moment inattendu"],
 "createurs": ["coulisses", "vie de streamer", "culture web", "culture internet", "créateur de contenu français", "histoire de stream"],
}
COMMENT = {
 "actu": "Et toi, tu en penses quoi ? Dis-le en commentaire 👇 TELLR raconte l'actu vue par les créateurs, en 90 secondes : abonne-toi pour la suite.",
 "divertissement": "Tu aurais réagi comment ? Dis-le en commentaire 👇 TELLR, le live raconté : abonne-toi pour les meilleurs moments de live, en 90 secondes.",
 "createurs": "Tu connaissais cette histoire ? Raconte-nous en commentaire 👇 TELLR, le live raconté : abonne-toi pour la suite.",
}
MAX_TAGS = 15  # Zernio (30/11) : au-delà de 15 tags, la découvrabilité peut baisser
def build(kind, streamer, kws):
    """15 tags maximum : streamer, jusqu'à 6 mots-clés du sujet, puis types et base, par ordre de priorité."""
    order = [streamer] + list(kws)[:6] + BYTYPE[kind][:4] + ["TELLR", "Le Live Raconté", "extrait de live",
             "clip Twitch", "Twitch France", "streamer français", f"{streamer} Twitch"] + BYTYPE[kind][4:] + BASE
    tags, seen = [], set()
    for t in order:
        k = t.strip().lower()
        if not k or k in seen: continue
        seen.add(k); tags.append(t.strip())
        if len(tags) == MAX_TAGS: break
    chars = sum(len(t) + (3 if " " in t else 1) for t in tags)
    return {"tags": tags, "playlistId": PLAYLISTS[kind], "firstComment": COMMENT[kind], "chars": chars}
if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--type", required=True, choices=list(PLAYLISTS))
    a.add_argument("--streamer", required=True)
    a.add_argument("--kw", action="append", default=[])
    a = a.parse_args()
    print(json.dumps(build(a.type, a.streamer, a.kw), ensure_ascii=False))
