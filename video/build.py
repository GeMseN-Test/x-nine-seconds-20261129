#!/usr/bin/env python3
"""Render nine-seconds v2: 9s 1080x1920 60fps video + mux with press-pack
end card (last 2.5s) + synthesised audio. Calls ffmpeg via subprocess."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(os.path.dirname(HERE))  # -v3 work-dir root
ENDCARD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(WORK, "endcard-9x16.webm")
AUDIO = os.path.join(HERE, "audio-v2.wav")
CONTENT = os.path.join(HERE, "content-v2.mp4")
FINAL = os.path.join(HERE, "nine-seconds.mp4")


def pick_font():
    try:
        out = subprocess.run(
            ["fc-list", ":", "family"], capture_output=True, text=True, timeout=20
        ).stdout.lower()
    except Exception:
        return None
    for name in ("jetbrains mono", "dejavu sans mono", "dejavu sans", "liberation sans"):
        if name in out:
            return name
    return None


FONT = pick_font()
print("font:", FONT)


def dt(text, fontsize, color, x, y, t0, t1):
    f = f":font='{FONT}'" if FONT else ""
    safe = text.replace("'", "\\'").replace(":", "\\:")
    return (
        f"drawtext=text='{safe}':fontsize={fontsize}:fontcolor={color}:"
        f"x={x}:y={y}:enable='gte(t,{t0})*lt(t,{t1})'{f}"
    )


def box(x, y, w, h, color, t0, t1, yexpr=None):
    yy = yexpr if yexpr else str(y)
    return (
        f"drawbox=x={x}:y={yy}:w={w}:h={h}:color={color}:t=fill:"
        f"enable='gte(t,{t0})*lt(t,{t1})'"
    )


filters = []
# Act 1 (0-3s): hook + countdown 9-8-7
filters.append(dt("9 SECONDS", 120, "#ff3b30", "(w-text_w)/2", 560, 0, 3))
filters.append(dt("BEFORE THE LOCK", 64, "white", "(w-text_w)/2", 720, 0, 3))
filters.append(dt("entries piling in. Top 50 seats on fire.", 36, "#cccccc", "(w-text_w)/2", 860, 0, 3))
for num, t0, t1 in (("9", 0, 1), ("8", 1, 2), ("7", 2, 3)):
    filters.append(dt(num, 400, "#ff3b30", "(w-text_w)/2", 950, t0, t1))
# Act 2 (3-6s): live leaderboard, @gemsen climbs #50 -> #2
filters.append(dt("LIVE LEADERBOARD", 56, "white", "(w-text_w)/2", 280, 3, 6))
for label, t0, t1 in (("0:06", 3, 4), ("0:05", 4, 5), ("0:04", 5, 6)):
    filters.append(dt(label, 44, "#ffd700", 880, 180, t0, t1))
filters.append(box(60, 705, 960, 90, "0xffd700@0.22", 3, 4.5))
filters.append(dt("#48  @speedy_fox    982", 44, "white", 90, 480, 3, 4.5))
filters.append(dt("#49  @night_owl     979", 44, "white", 90, 600, 3, 4.5))
filters.append(dt("#50  @gemsen        975", 44, "#ffd700", 90, 720, 3, 4.5))
filters.append(dt("#51  @copy_paste_bro 970", 44, "#888888", 90, 840, 3, 4.5))
filters.append(box(60, 465, 960, 90, "0xffd700@0.22", 4.5, 6))
filters.append(dt("#2   @gemsen        991", 44, "#ffd700", 90, 480, 4.5, 6))
filters.append(dt("#3   @speedy_fox    982", 44, "white", 90, 600, 4.5, 6))
filters.append(dt("#4   @night_owl     979", 44, "white", 90, 720, 4.5, 6))
filters.append(dt("#5   @copy_paste_bro 970", 44, "#888888", 90, 840, 4.5, 6))
filters.append(dt("one spot left...", 40, "#ff9f0a", "(w-text_w)/2", 1500, 4.5, 6))
# Act 3 (6-6.5s): celebration peak
filters.append(dt("#1", 420, "#ffd700", "(w-text_w)/2", 480, 6, 6.5))
filters.append(dt("@gemsen", 96, "white", "(w-text_w)/2", 1000, 6, 6.5))
filters.append(dt("TAKES THE TOP SPOT!", 54, "white", "(w-text_w)/2", 1160, 6, 6.5))
filters.append(dt("TOP 50 SECURED", 48, "#ffd700", "(w-text_w)/2", 1300, 6, 6.5))
# Confetti (6-6.5s): falling squares. drawbox y-expressions do not render in
# this ffmpeg build, so each piece is 5 fixed-y boxes, one per 0.1s slice.
confetti_colors = ["#c41c83", "#ffd700", "#00c8ff", "#ffffff", "#ff5c39"]
for i in range(16):
    x = 40 + (i * 61) % 980
    speed = 600 + (i % 5) * 150
    size = 22 + (i % 3) * 6
    start = (i * 113) % 1200
    step = int(speed * 0.1)
    for k in range(5):
        t0 = round(6.0 + k * 0.1, 2)
        t1 = round(6.0 + (k + 1) * 0.1, 2)
        filters.append(
            box(x, start + k * step, size, size, confetti_colors[i % len(confetti_colors)], t0, t1)
        )

vf = ",".join(filters)
cmd1 = [
    "ffmpeg", "-y", "-v", "error",
    "-f", "lavfi", "-i", "color=c=0x0d0d12:s=1080x1920:r=60:d=9",
    "-vf", vf + ",format=yuv420p",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "60", "-t", "9", CONTENT,
]
print("step 1: render content clip")
subprocess.run(cmd1, check=True)

font_arg = f":font='{FONT}'" if FONT else ""
fc = (
    "[0:v]split[a][b];"
    "[a]trim=0:6.5,setpts=PTS-STARTPTS[v0];"
    "[b]trim=6.5:9,boxblur=28:2,hue=s=0.2,setpts=PTS-STARTPTS[v1];"
    "[v0][v1]concat=n=2:v=1:a=0[base];"
    "[1:v]setpts=PTS+6.5/TB[card];"
    "[base][card]overlay=0:0:eof_action=pass[ov];"
    f"[ov]drawtext=text='5c2wyg2x':fontsize=62:fontcolor=#191419:x=210:y=1232"
    f":enable='gte(t,6.5)*lt(t,9)'{font_arg}[vout]"
)
cmd2 = [
    "ffmpeg", "-y", "-v", "error",
    "-i", CONTENT, "-i", ENDCARD, "-i", AUDIO,
    "-filter_complex", fc,
    "-map", "[vout]", "-map", "2:a",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "60",
    "-c:a", "aac", "-b:a", "128k", "-t", "9",
    "-movflags", "+faststart", FINAL,
]
print("step 2: end card + audio mux")
subprocess.run(cmd2, check=True)
print("wrote", FINAL)
