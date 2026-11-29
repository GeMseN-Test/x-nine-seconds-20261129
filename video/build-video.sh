#!/bin/sh
# Render the v2 video (audio synth + ffmpeg build).
set -e
cd "$(dirname "$0")"
python3 audio.py
python3 build.py
echo done
