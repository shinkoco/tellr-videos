#!/usr/bin/env python3
"""Choix des meilleurs moments d'une source TELLR (idée reprise de Claude Shorts, sans son code).
Usage : python3 tools/moments.py source.mp4 [--info id.info.json --offset 300] [--format long|court] [-n 10] [--out m.json]
 - transcrit la source (faster-whisper, gratuit, mots horodatés ; ~2-3 min pour 540 s),
 - découpe en phrases, puis propose N candidats (8 à 12 conseillés) SANS chevauchement :
     long  : end - start entre 58 et 62 s (clip final 61-66 s avec carte finale),
     court : 8 à 15 s, début sur une phrase, fin JUSTE APRÈS la chute (dernière phrase entière),
 - le début est calé sur un début de phrase, la fin sur une fin de phrase : jamais de mot coupé,
 - score = courbe « les plus revus » (heatmap de id.info.json, --offset = début de l'extrait dans la vidéo
   d'origine, ex. 300 pour l'extrait 300-900 s) ; sans heatmap : score estimé (rythme de parole + ! ? + mots forts)
   et l'indique ("score":"estimation").
La tâche lit ensuite les extraits de texte, choisit (le texte et le contexte décident, pas seulement le score) et
note dans son résumé interne si le moment est « heatmap » ou « estimation »."""
import argparse, json, re, subprocess, sys
import numpy as np

def transcribe(path):
    from faster_whisper import WhisperModel
    m = WhisperModel("small", compute_type="int8")
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "0", "-i", path, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                                     capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(a, language="fr", word_timestamps=True, vad_filter=True)
    words = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    return words, len(a) / 16000

def sentences(words):
    """Phrases = coupure sur . ! ? ou pause > 0.6 s."""
    out, cur = [], []
    for i, (s, e, w) in enumerate(words):
        cur.append((s, e, w))
        gap = words[i + 1][0] - e if i + 1 < len(words) else 9
        if re.search(r"[.!?…]$", w) or gap > 0.6:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return [dict(start=c[0][0], end=c[-1][1], text=" ".join(x[2] for x in c)) for c in out]

def heat_fn(info, offset):
    if not info: return None
    hm = json.load(open(info)).get("heatmap") or []
    if not hm: return None
    def f(a, b):
        v = [h["value"] for h in hm if h["end_time"] > a + offset and h["start_time"] < b + offset]
        return float(np.mean(v)) if v else 0.0
    return f

def est_score(sents, a, b):
    t = " ".join(s["text"] for s in sents if s["start"] >= a and s["end"] <= b)
    n = max(1, len(t.split()))
    return (len(t.split()) / max(1, b - a)) / 3 + 0.15 * (t.count("!") + t.count("?")) + 0.002 * n

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("--info"); ap.add_argument("--offset", type=float, default=0)
    ap.add_argument("--format", default="long"); ap.add_argument("-n", type=int, default=10); ap.add_argument("--out")
    a = ap.parse_args()
    lo, hi = (58, 62) if a.format == "long" else (8, 15)
    words, dur = transcribe(a.src); S = sentences(words)
    hf = heat_fn(a.info, a.offset)
    cands = []
    for i, s in enumerate(S):
        for j in range(i, len(S)):
            st, en = s["start"], S[j]["end"]
            if en - st > hi: break
            if en - st >= lo:
                sc = hf(st, en) if hf else est_score(S, st, en)
                cands.append(dict(start=round(st - 0.1 if st > 0.1 else st, 2), end=round(en + 0.15, 2), score=round(sc, 3), i=i, j=j))
    cands.sort(key=lambda c: -c["score"]); keep = []
    for c in cands:
        if all(c["end"] <= k["start"] or c["start"] >= k["end"] for k in keep): keep.append(c)
        if len(keep) >= a.n: break
    for k in keep:
        seg = S[k["i"]:k["j"] + 1]
        k["debut_texte"] = " ".join(" ".join(x["text"] for x in seg).split()[:18])
        k["fin_texte"] = " ".join(" ".join(x["text"] for x in seg).split()[-12:])
        k["score_type"] = "heatmap" if hf else "estimation"; del k["i"], k["j"]
    res = dict(source=a.src, format=a.format, duree_source=round(dur, 1), candidats=keep)
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if a.out: open(a.out, "w", encoding="utf-8").write(txt)
    print(txt)

if __name__ == "__main__": main()
