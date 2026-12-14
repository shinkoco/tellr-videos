#!/usr/bin/env python3
"""Voix off TELLR gratuite (Piper, voix Siwis, la même que Kess Quiz). Usage : voix_off.py "texte" out.wav
Le modèle (63 Mo) est téléchargé au premier appel dans tools/models/voix/ (ignoré par git)."""
import os, subprocess, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "voix")
M = os.path.join(D, "fr_FR-siwis-medium.onnx")
URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/siwis/medium/"

def say(text, out):
    os.makedirs(D, exist_ok=True)
    for f in ("fr_FR-siwis-medium.onnx", "fr_FR-siwis-medium.onnx.json"):
        p = os.path.join(D, f)
        if not os.path.exists(p) or os.path.getsize(p) < 1000:
            subprocess.run(["curl", "-sL", "-m", "300", "-o", p, URL + f], check=True)
    subprocess.run([sys.executable, "-m", "piper", "-m", M, "-f", out], input=text.encode(), check=True, stderr=subprocess.DEVNULL)
    return out

if __name__ == "__main__":
    say(sys.argv[1], sys.argv[2]); print("OK", sys.argv[2])
