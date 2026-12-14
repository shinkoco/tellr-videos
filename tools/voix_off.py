#!/usr/bin/env python3
"""Voix off TELLR = LA VOIX CLONÉE DE MATHIEU, version ÉNERGIQUE (échantillon enregistré par lui le 14/12, ref_energique.*) ; Qwen3-TTS gratuit.
Usage : python3 tools/voix_off.py "texte" out.wav
Premier appel d'une session : crée l'environnement /tmp/qw (uv, PyPI uniquement) puis télécharge le modèle ;
compter quelques minutes, puis ~1-2 min par voix off courte. JAMAIS de voix de remplacement : si ça échoue,
say() lève une erreur et le clip est fait SANS voix off (décision Mathieu 14/12 : c'est sa voix ou rien)."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "voix_ref", "ref_energique.wav")
RT = open(os.path.join(HERE, "voix_ref", "ref_energique.txt"), encoding="utf-8").read().strip()
PY = "/tmp/qw/bin/python"

def _env():
    if os.path.exists(PY):
        return
    subprocess.run(["uv", "venv", "/tmp/qw"], check=True)
    subprocess.run(["uv", "pip", "install", "--python", PY, "qwen-tts", "soundfile", "numpy"], check=True)

CODE = r'''
import sys, numpy as np, soundfile as sf, torch
from qwen_tts import Qwen3TTSModel
text, out, ref, rt = sys.argv[1:5]
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.float32)
w, sr = m.generate_voice_clone(text=text, language="French", ref_audio=ref, ref_text=rt)
d = np.asarray(w[0]).squeeze()
i = np.where(np.abs(d) > 0.01)[0]
d = d[max(0, i[0] - int(.03 * sr)): min(len(d), i[-1] + int(.12 * sr))]
sf.write(out, d, sr)
'''

def say(text, out):
    _env()
    subprocess.run([PY, "-c", CODE, text, out, REF, RT], check=True)
    return out

if __name__ == "__main__":
    say(sys.argv[1], sys.argv[2]); print("OK", sys.argv[2])
