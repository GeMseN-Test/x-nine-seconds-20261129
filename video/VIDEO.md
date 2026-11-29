# Video v2 — build notes

Entry video: `nine-seconds.mp4` — 9.000s, 1080x1920, 60fps, H.264 + AAC.
Audio: countdown ticks (1000–1600 Hz, one per second, 0–6s) + trumpet fanfare
(C5-E5-G5-C6 + final chord, 6–9s). Mean volume -17.4 dB, max -1.0 dB.

## The three acts

- 0–3s: "9 SECONDS BEFORE THE LOCK", countdown 9-8-7, tick each second.
- 3–6s: "LIVE LEADERBOARD", timer 0:06 → 0:04, @gemsen climbs #50 → #2,
  "one spot left...".
- 6–6.5s: gold "#1", "@gemsen TAKES THE TOP SPOT!", "TOP 50 SECURED",
  falling confetti, trumpet.
- 6.5–9s: make.fun press-pack referral end card (9:16 transparent webm),
  referral code 5c2wyg2x typed into the card field.

All on-screen text is in English. The username shown in the video is @gemsen.

## How it was built

- `audio.py` — pure-Python synth (stdlib only), writes `audio-v2.wav`.
- `build.py` — Python + ffmpeg: renders the content clip with drawtext/drawbox,
  then blurs + desaturates the last 2.5s, overlays the press-pack end card,
  types the referral code, and muxes the audio.
- `build-video.sh` — runs both scripts.
- End card: https://make.fun/press/referral-card/9x16/makefun-card-9x16-transparent.webm
  (sha256 286b76c671fa3bf3b1580a7c71675d7b7e502f4fb374b56d30f1104044808cd1).

## Verification

- ffprobe: h264 + aac, both 9.000s.
- volumedetect: mean -17.4 dB, max -1.0 dB (not silent).
- Frames checked visually (0.5, 2.0, 3.0, 4.0, 4.5, 5.5, 6.0, 6.1, 6.2, 6.3,
  6.4, 7.5, 8.5s): all English, @gemsen only, no text overlaps at act
  boundaries, confetti visible at the peak, referral code legible in the
  end card.
