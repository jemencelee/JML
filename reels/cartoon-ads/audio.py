"""每支片：逐句 TTS → 接起来（句间 0.28 s）→ voice.wav + timing.json + 每帧嘴型 envelope。"""
import json, subprocess, sys, pathlib, numpy as np, wave
from scripts import VIDEOS, VOICE, RATE
HERE = pathlib.Path(__file__).parent
FPS, SR, GAP, LEAD = 30, 24000, 0.28, 0.35
for name, lines in VIDEOS.items():
    d = HERE / "build" / name; d.mkdir(parents=True, exist_ok=True)
    pcs, timing, t = [], [], LEAD
    pcs.append(np.zeros(int(LEAD * SR), np.int16))
    for i, ln in enumerate(lines):
        mp3 = d / f"s{i}.mp3"
        if not mp3.exists():
            subprocess.run([sys.executable, str(HERE / "tts.py"), ln["text"], VOICE, str(mp3), RATE], check=True)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        a = np.frombuffer(raw, np.int16)
        # trim edge silence
        nz = np.nonzero(np.abs(a) > 300)[0]; a = a[max(nz[0] - 600, 0):nz[-1] + 1200]
        dur = len(a) / SR
        timing.append(dict(start=round(t, 3), end=round(t + dur, 3)))
        pcs.append(a); pcs.append(np.zeros(int(GAP * SR), np.int16)); t += dur + GAP
    pcs.append(np.zeros(int(0.2 * SR), np.int16))
    voice = np.concatenate(pcs)
    with wave.open(str(d / "voice.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(voice.tobytes())
    hop = SR // FPS; f = voice.astype(float) / 32768
    env = [float(np.sqrt((f[i * hop:(i + 1) * hop] ** 2).mean())) for i in range(len(f) // hop)]
    m = np.percentile([e for e in env if e > 0.005] or [0.1], 90)
    env = [round(min(1, e / m), 3) for e in env]
    json.dump(dict(timing=timing, env=env, voice_end=round(len(voice) / SR, 3)), open(d / "timing.json", "w"))
    print(name, round(len(voice) / SR, 2), "s")
