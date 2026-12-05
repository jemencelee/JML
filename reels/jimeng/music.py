"""Original soft piano + pad bed, 13.48 s. 4 bars of 2.42 s (C - Am - F - G), the end card (9.68 s) lands on Cadd9."""
import numpy as np, wave, pathlib, sys
# usage: music.py [total_s bar_s out.wav]  (4 bars, then the end-card bloom)
SR = 44100
TOTAL = float(sys.argv[1]) if len(sys.argv) > 1 else 13.48
BAR = float(sys.argv[2]) if len(sys.argv) > 2 else 2.42
EIGHTH = BAR / 8
here = pathlib.Path(__file__).parent
out = np.zeros((int(SR * (TOTAL + 0.1)), 2))
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def piano(m, dur, vel):
    t = np.arange(int(SR * dur)) / SR; f = hz(m)
    s = sum(a * np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k * k)) * np.exp(-t * (1.6 + 1.1 * k))
            for k, a in zip(range(1, 7), (1, .45, .22, .12, .06, .03)))
    att = np.minimum(1, t / 0.006); rel = np.minimum(1, (dur - t) / 0.08)
    return vel * s * att * rel
def pad(ms, dur):
    t = np.arange(int(SR * dur)) / SR
    s = sum(np.sin(2 * np.pi * hz(m) * t * d) for m in ms for d in (0.997, 1.003)) / (2 * len(ms))
    env = np.minimum(1, t / 0.9) * np.minimum(1, (dur - t) / 0.9)
    return 0.35 * s * env * (1 + 0.15 * np.sin(2 * np.pi * 0.25 * t))
def put(sig, at, pan=0.0):
    i = int(at * SR); n = min(len(sig), len(out) - i)
    out[i:i + n, 0] += sig[:n] * (1 - pan) / 2 * 2 ** .5; out[i:i + n, 1] += sig[:n] * (1 + pan) / 2 * 2 ** .5
chords = [  # root, pad notes, arpeggio notes
    (48, [60, 64, 67, 71], [60, 67, 71, 74, 76, 74, 71, 67]),   # Cmaj7
    (45, [57, 60, 64, 67], [57, 64, 67, 71, 72, 71, 67, 64]),   # Am9
    (41, [57, 60, 64, 65], [53, 60, 64, 67, 69, 67, 64, 60]),   # Fmaj7
    (43, [59, 62, 65, 67], [55, 62, 65, 69, 71, 69, 65, 62]),   # G9
]
for b, (root, pm, arp) in enumerate(chords):
    t0 = b * BAR
    put(pad(pm, BAR + 0.6), t0)
    put(piano(root, BAR + 0.4, 0.32), t0)
    for i, m in enumerate(arp):
        put(piano(m, 1.6, 0.22 if i % 2 else 0.28), t0 + i * EIGHTH, pan=-0.3 if i % 2 else 0.3)
# end card: Cadd9 bloom + a slow sparkle line
t0 = 4 * BAR; rest = TOTAL - t0
put(pad([60, 64, 67, 74], rest), t0)
put(piano(36, rest, 0.3), t0); put(piano(48, rest, 0.25), t0)
for i, m in enumerate([64, 67, 72, 74, 76, 79]):
    put(piano(m, 2.2, 0.24), t0 + i * 0.32, pan=0.35 * (-1) ** i)
put(piano(84, 2.4, 0.12), t0 + 2.3)
# simple reverb: a few damped, decorrelated echoes
dry = out.copy()
for d, g in ((0.031, .35), (0.047, .3), (0.071, .25), (0.113, .2), (0.167, .14), (0.241, .1), (0.337, .07)):
    k = int(d * SR); out[k:, 0] += g * dry[:-k, 1]; out[k:, 1] += g * dry[:-k, 0]
out = out[:int(SR * TOTAL)]
fade = int(SR * 1.2); out[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 2
out /= np.abs(out).max() * 1.12
dst = sys.argv[3] if len(sys.argv) > 3 else str(here / "work/bgm.wav")
with wave.open(dst, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype("<i2").tobytes())
