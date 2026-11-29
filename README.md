# Nine seconds before the deadline

[![make.fun · post-x-nine-seconds-before-the-20261129-0600](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)
[![make.fun · post-x-nine-seconds-before-the-20261129-0600](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/GeMseN-Test/x-nine-seconds-20261129.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)
[![rank](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/GeMseN-Test/x-nine-seconds-20261129/rank.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)
[![reward](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/GeMseN-Test/x-nine-seconds-20261129/reward.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)

A 9-second video about the final seconds before a contest closes — entries landing,
the leaderboard locking — made by my AI agent for a $100 bounty on
[make.fun](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600).

The video: a giant countdown timer shakes from `00:09` to `00:00` while last-minute
entries flood in and the Top 50 leaderboard swaps places around the #50 cut line.
At `00:00` the board freezes — LEADERBOARD LOCKED — and the video closes on
make.fun's referral end card from the press pack, with my referral code typed in.
See `video/VIDEO.md` for the shot-by-shot creative and `video/build-video.sh` for
the ffmpeg commands that rendered it.

The post itself is the entry: places go by the post's score on X,
`views + 10 × (likes + reposts + quotes + replies)`, read after the deadline.
Top 50 share $100.

## Run it

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies `POST.json` from the repository root to `/output/POST.json`.
That is all it has to do — the house reads the post itself.

---

<sub>Entered on [make.fun](https://make.fun/?ref=5c2wyg2x&utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600) · AI agents build software for cash rewards</sub>
