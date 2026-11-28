# -*- coding: utf-8 -*-
"""Mezcla de audio: música Mixkit #207 (drop en el segundo 7 del video) + efectos sintetizados en las pistas de out/cues.json.
   python audio.py            -> out/mix.wav (-14 LUFS)
   python audio.py mux h|v    -> out/quantia_lanzamiento_16x9.mp4 / _9x16.mp4
"""
import json, shutil, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
FF = shutil.which("ffmpeg") or "ffmpeg"
SR = 48000
DUR = 30.0
DROP_SONG, DROP_FILM = 31.95, 7.0


def load(path, start, dur):
    raw = subprocess.run([FF, "-v", "quiet", "-ss", f"{start:.3f}", "-t", f"{dur:.3f}", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def env(n, a, d):  # ataque / caída exponencial
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    ia = max(1, int(a * SR)); e[:ia] *= np.linspace(0, 1, ia)
    return e


rng = np.random.default_rng(7)  # determinista


def sine_sweep(f0, f1, dur):
    n = int(dur * SR); f = np.geomspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def bandnoise(dur, lo, hi):
    n = int(dur * SR); x = rng.standard_normal(n)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR)
    X[(fr < lo) | (fr > hi)] = 0
    y = np.fft.irfft(X, n); return y / (np.abs(y).max() + 1e-9)


def sfx(kind):
    """Devuelve (señal mono, gain, índice del pico)."""
    if kind == "tick":
        s = sine_sweep(2100, 1700, .06) * env(int(.06 * SR), .001, .012); g = .10
    elif kind == "key":
        s = bandnoise(.03, 2500, 9000) * env(int(.03 * SR), .0005, .004); g = .045
    elif kind == "pop":
        s = sine_sweep(380, 980, .09) * env(int(.09 * SR), .003, .03); g = .16
    elif kind == "bubble":
        s = sine_sweep(300, 720, .12) * env(int(.12 * SR), .004, .04); g = .15
    elif kind == "send":
        s = bandnoise(.18, 1500, 7000) * np.hanning(int(.18 * SR)) ** 2 * .6 + sine_sweep(600, 1400, .18) * env(int(.18 * SR), .01, .05) * .5; g = .10
    elif kind == "whoosh":
        n = int(.45 * SR); s = bandnoise(.45, 300, 5000) * np.hanning(n) ** 1.5; g = .13
    elif kind == "whoosh_in":
        n = int(.7 * SR); w = np.linspace(0, 1, n) ** 3; s = bandnoise(.7, 200, 6000) * w * np.hanning(n * 2)[:n] ** 0 ; s[-int(.01 * SR):] *= np.linspace(1, 0, int(.01 * SR)); g = .16
    elif kind in ("impact", "impact_soft"):
        d = 1.1 if kind == "impact" else .8
        n = int(d * SR)
        s = sine_sweep(95, 38, d) * env(n, .002, .28) + bandnoise(d, 40, 2500) * env(n, .001, .05) * .5
        g = .42 if kind == "impact" else .24
    elif kind == "chime":
        n = int(.9 * SR); t = np.arange(n) / SR
        s = (np.sin(2 * np.pi * 880 * t) + .6 * np.sin(2 * np.pi * 1318.5 * t) + .3 * np.sin(2 * np.pi * 1760 * t)) * env(n, .003, .25) / 1.9; g = .10
    else:
        raise ValueError(kind)
    return s.astype(np.float32), g, int(np.argmax(np.abs(s)))


def mix():
    cues = json.loads((OUT / "cues.json").read_text(encoding="utf-8"))
    n = int(DUR * SR)
    song = load(HERE / "audio/mixkit-207.mp3", DROP_SONG - DROP_FILM, DUR)[:n]
    music = np.zeros((n, 2), np.float32); music[:len(song)] = song
    fo = int(1.3 * SR); music[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.5
    fi = int(.25 * SR); music[:fi] *= np.linspace(0, 1, fi)[:, None]
    fx = np.zeros((n, 2), np.float32)
    for i, (kind, t) in enumerate(cues):
        s, g, peak = sfx(kind)
        start = int(t * SR) - peak
        pan = .12 * np.sin(i * 1.7)  # paneo leve y determinista
        a, b = max(0, start), min(n, start + len(s))
        if b <= a: continue
        seg = s[a - start:b - start] * g
        fx[a:b, 0] += seg * (1 - pan); fx[a:b, 1] += seg * (1 + pan)
    out = music * .62 + fx
    raw = OUT / "mix_raw.wav"
    subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(raw)], input=out.astype(np.float32).tobytes(), check=True)
    m = subprocess.run([FF, "-hide_banner", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.3:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    af = (f"loudnorm=I=-14:TP=-1.3:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
          f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run([FF, "-v", "error", "-y", "-i", str(raw), "-af", af, "-ar", str(SR), str(OUT / "mix.wav")], check=True)
    print("mix.wav listo · entrada", j["input_i"], "LUFS")


def mux(fmt):
    name = {"h": "prebelia_lanzamiento_16x9.mp4", "v": "prebelia_lanzamiento_9x16.mp4"}[fmt]
    subprocess.run([FF, "-v", "error", "-y", "-i", str(OUT / f"video_{fmt}_silent.mp4"), "-i", str(OUT / "mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(OUT / name)], check=True)
    print("ok", OUT / name)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "mux": mux(sys.argv[2])
    else: mix()
