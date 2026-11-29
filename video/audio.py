#!/usr/bin/env python3
"""Synthesise the 9-second audio for nine-seconds v2: countdown ticks (0-6s,
rising pitch) + trumpet fanfare (6-9s). Pure Python, stdlib only."""
import math
import struct
import sys
import wave

SR = 44100
DUR = 9.0
N = int(SR * DUR)
buf = [0.0] * N


def add_segment(t0, t1, fn):
    i0 = int(t0 * SR)
    i1 = min(int(t1 * SR), N)
    for i in range(i0, i1):
        buf[i] += fn(i / SR - t0)


# --- ticks: one per second at 0..5, pitch rising 1000 -> 1600 Hz ---
for k in range(6):
    f = 1000 + 120 * k
    t0 = float(k)

    def tick(t, f=f):
        if t > 0.14:
            return 0.0
        env = math.exp(-45 * t) * min(1.0, t / 0.005)
        return 0.7 * env * math.sin(2 * math.pi * f * t)

    add_segment(t0, t0 + 0.14, tick)


# --- trumpet fanfare: C5 E5 G5 C6, then final chord C6+E6+G6 ---
def brass(freq, t, dur, amp=0.5):
    vib = 1 + 0.006 * math.sin(2 * math.pi * 5.5 * t)
    s = 0.0
    for h, a in ((1, 1.0), (2, 0.55), (3, 0.3), (4, 0.15)):
        s += a * math.sin(2 * math.pi * freq * h * vib * t)
    env = min(1.0, t / 0.03) * (1.0 if t < dur - 0.15 else max(0.0, (dur - t) / 0.15))
    return amp * env * s / 2.0


NOTES = [(523.25, 6.0, 6.6), (659.25, 6.6, 7.2), (783.99, 7.2, 7.8), (1046.50, 7.8, 8.4)]
for freq, t0, t1 in NOTES:
    add_segment(t0, t1, lambda t, f=freq, d=t1 - t0: brass(f, t, d))
for freq in (1046.50, 1318.51, 1567.98):
    add_segment(8.4, 9.0, lambda t, f=freq: brass(f, t, 0.6, amp=0.35))

peak = max(abs(x) for x in buf) or 1.0
scale = 0.89 / peak
path = sys.argv[1] if len(sys.argv) > 1 else "audio-v2.wav"
out = wave.open(path, "wb")
out.setnchannels(1)
out.setsampwidth(2)
out.setframerate(SR)
frames = b"".join(
    struct.pack("<h", max(-32767, min(32767, int(x * scale * 32767)))) for x in buf
)
out.writeframes(frames)
out.close()
print(f"wrote {path}: {N / SR:.2f}s audio, peak before norm {peak:.3f}")
