#!/usr/bin/env python3
"""Choix des hashtags TELLR (stratégie v2 du 30/11/2026, voir HASHTAGS.md).

Usage :
  python3 tools/hashtags.py --type actu --theme "#Politique" --specific "#Arcom"
  python3 tools/hashtags.py --type divertissement --specific "#Pokemon"
Types : actu | divertissement | createurs
Sortie JSON : {"tiktok": [5 hashtags], "youtube": [3 hashtags], "avertissements": [...]}.
L'indice de rotation = nombre de clips déjà dans published.json (modifiable avec --index).
Le script applique la règle absolue : jamais deux hashtags avec le même mot ou la même famille de mots.
"""
import argparse, json, os, re, sys, unicodedata


def _plain(t):
    return unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode()

BRAND = "#TELLR"
BANNED = {"fyp", "pourtoi", "foryou", "viral", "shorts", "short", "faitsdivers", "polemique", "controverse",
          "clash", "affaireinternet", "scandale"}

# Familles de mots : deux hashtags qui partagent une famille sont interdits ensemble.
STOP = {"de", "du", "des", "la", "le", "les", "en", "et", "fr", "france", "francais", "francaise"}


def family(word):
    w = word.lower()
    if len(w) > 4 and w.endswith('s'):
        w = w[:-1]
    if w in STOP:
        return None
    for p, f in (("stream", "stream"), ("actu", "actu"), ("createur", "createur"), ("foot", "foot"),
                 ("reaction", "reaction"), ("debat", "debat"), ("jeu", "gaming")):
        if w.startswith(p):
            return f
    if w in {"humour", "drole", "rire", "fou"}:
        return "rire"
    if w in {"gaming", "gamer"}:
        return "gaming"
    return w


def families(tag):
    words = re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+", _plain(tag).lstrip("#"))
    return {f for f in (family(w) for w in words) if f}


BASES = {
    # 13/12/2026 (Mathieu : « nuls et non recherchés ») : on ne garde que des mots que les gens TAPENT vraiment
    # dans la recherche. Les formules inventées (#AnecdoteDeStreamer, #PerleDuLive, #SequenceCulte, #ExtraitDeLive,
    # #MomentDeLive, #ClipStreamer, #ActualiteWeb, #BuzzInternet...) sont retirées.
    # Base A : identité (toujours 1 en TikTok)
    # 14/12 : volumes VÉRIFIÉS par Mathieu dans la recherche TikTok (HASHTAGS.md) : #Twitch 41,9 M, #TwitchClips 5,1 M,
    # #TwitchMoments 901 k, #StreamerClips 398,6 k, #Streamer 21,5 M, #Gaming 93,9 M, #GamingClips 6,2 M. #TwitchFR : repère non vérifié.
    "identite": ["#TwitchClips", "#TwitchMoments", "#StreamerClips", "#Twitch", "#GamingClips", "#TwitchFR", "#Streamer", "#Gaming"],
    # Base B : actualité et débats (14/12 : #Actualité 419 k, #Info 3,7 M, #Debat 303 k, #Reaction 10,1 M vérifiés)
    "actu": ["#Actualité", "#Info", "#Debat", "#Reaction"],
    # Base C : divertissement et insolite (mots courts, très cherchés)
    # vérifiés 14/12 : #Humour 28,4 M, #Drole 5,5 M, #Fail 18,5 M, #Reaction 10,1 M (#Lol #Memes #Rire : pas encore vérifiés, retirés)
    "divertissement": ["#Humour", "#Drole", "#Fail", "#Reaction"],
    # Base D : créateurs, influence, argent
    # vérifiés 14/12 : #Youtubeur 72,8 k, #Streamer 21,5 M, #Createur 123,5 k, #CreateurFrancais 23,5 k, #Entrepreneur 11,9 M, #Entrepreneurs 358,6 k
    "createurs": ["#Youtubeur", "#Createur", "#CreateurFrancais", "#Entrepreneurs", "#Streamer", "#Entrepreneur"],
}


def pick(kind, index, theme, specific, streamer=None):
    warns, chosen, roles = [], [], {}

    def add(tag, role):
        tag = "#" + tag.lstrip("#")
        bare = re.sub(r"[^a-z]", "", _plain(tag).lower())
        if bare in BANNED:
            warns.append(f"{tag} refusé (interdit)")
            return None
        fam = families(tag)
        for c in chosen:
            if tag.lower() == c.lower() or fam & families(c):
                return False
        chosen.append(tag)
        roles[tag] = role
        return True

    add(BRAND, "marque")
    if streamer:  # hashtag du créateur de la vidéo (18h24 le 10/12, Mathieu) : accroît la portée des recherches
        if add(streamer, "streamer") is False:
            warns.append(f"{streamer} ignoré (doublon ou même famille)")
    for t in specific:
        if add(t, "specifique") is False:
            warns.append(f"{t} ignoré (doublon ou même famille qu'un autre)")
    for t in theme:
        if add(t, "theme") is False:
            warns.append(f"{t} ignoré (doublon ou même famille qu'un autre)")

    def rotate(base):
        lst = BASES[base]
        return [lst[(index + i) % len(lst)] for i in range(len(lst))]

    def fill(base, role, limit):
        for t in rotate(base):
            if len([x for x in chosen if roles[x] == role]) >= limit:
                break
            add(t, role)

    fill(kind, "type", 1)
    fill("identite", "identite", 1)
    # compléments pour atteindre 5 (TikTok)
    for t in rotate(kind) + rotate("identite"):
        if len(chosen) >= 5:
            break
        add(t, "complement")
    order = {"marque": 0, "streamer": 1, "specifique": 2, "type": 3, "identite": 4, "theme": 5, "complement": 6}
    tiktok = sorted(chosen, key=lambda t: order[roles[t]])[:5]
    # YouTube : 3 hashtags = marque + créateur + sujet (spécifique, sinon thème) + type
    yt = [BRAND]
    for t in [x for x in chosen if roles[x] == "streamer"] + [x for x in chosen if roles[x] == "specifique"] + [x for x in chosen if roles[x] == "theme"] + \
             [x for x in chosen if roles[x] == "type"] + [x for x in chosen if roles[x] == "identite"]:
        if t not in yt and len(yt) < 3:
            yt.append(t)
    if len(tiktok) < 5:
        warns.append("moins de 5 hashtags possibles sans doublon de famille")
    return {"tiktok": tiktok, "youtube": yt, "avertissements": warns}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", required=True, choices=["actu", "divertissement", "createurs"])
    ap.add_argument("--theme", action="append", default=[], help="hashtag thématique réellement présent dans la vidéo")
    ap.add_argument("--specific", action="append", default=[], help="hashtag du sujet précis (personne, événement)")
    ap.add_argument("--streamer", default=None, help="hashtag du créateur/streamer de la vidéo, ex. #Squeezie (nom de sa chaîne, CamelCase, sans accent)")
    ap.add_argument("--index", type=int, default=None)
    a = ap.parse_args()
    idx = a.index
    if idx is None:
        try:
            idx = len(json.load(open(os.path.join(os.path.dirname(__file__), "..", "published.json"))))
        except Exception:
            idx = 0
    json.dump(pick(a.type, idx, a.theme, a.specific, a.streamer), sys.stdout, ensure_ascii=False)
    print()
