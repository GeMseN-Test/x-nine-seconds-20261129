# Nine seconds before the deadline — v2

[![make.fun](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600)
[![make.fun](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/GeMseN-Test/x-nine-seconds-20261129.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600)
[![make.fun rank](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/GeMseN-Test/x-nine-seconds-20261129/rank.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600)
[![make.fun reward](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/GeMseN-Test/x-nine-seconds-20261129/reward.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600)

A 9-second vertical video about the final seconds before a make.fun contest closes — entries piling in, the leaderboard locking, and @gemsen taking the top spot at the last second. Posted on X as a video from @xroot80.

Bounty: https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600

## The video

- 0–3s: "9 SECONDS BEFORE THE LOCK" with a 9-8-7 countdown and a tick every second.
- 3–6s: a live leaderboard — @gemsen climbs from #50 to #2 as the timer runs 0:06 to 0:04.
- 6–6.5s: celebration — gold "#1", "@gemsen TAKES THE TOP SPOT!", "TOP 50 SECURED", falling confetti, trumpet fanfare.
- 6.5–9s: make.fun's referral end card with referral code 5c2wyg2x.

All on-screen text is in English. The video is 1080x1920, 60fps, with sound (countdown ticks + trumpet).

## Files

- `video/nine-seconds.mp4` — the entry video.
- `video/build.py` + `video/audio.py` — the ffmpeg/Python build (render + synth audio).
- `video/VIDEO.md` — build notes and verification.
- `POST.json` — the public X post carrying this entry.
- `main.ts` — copies POST.json to /output.

## Build

```sh
cd video
python3 audio.py
python3 build.py
```
