#!/usr/bin/env bash
# Render video/nine-seconds.mp4 (9 detik, 1080x1920) untuk bounty make.fun
# "Nine seconds before the deadline".
#
# Langkah 1: render klip konten 9 detik dari filter prosedural
# (video/filter-content.txt) + audio detak, jadi clip.mp4.
# Langkah 2: timpa end card referral press pack (transparan, file apa adanya)
# di 2,5 detik terakhir + ketik kode referral, sesuai panduan press pack
# https://make.fun/press/llms.txt (blur sigma 28, saturasi 0.35, fade 0,8 dtk,
# kode setelah card istirahat 1,433 dtk).
set -euo pipefail
cd "$(dirname "$0")"

WORKDIR="$HOME/workspace/makefun-x-nine-seconds-20261129"
CLIP=clip.mp4
CARD="$WORKDIR/endcard-9x16.webm"          # press pack 9:16, sha256 sudah cocok dgn manifest
FONT="$WORKDIR/JetBrainsMono-Bold.ttf"     # font kartu sesuai panduan press pack
CODE=5c2wyg2x

# --- langkah 1: klip konten + audio detak -------------------------------
ffmpeg -y -v error \
  -f lavfi -i "aevalsrc='0.3*sin(2*PI*1500*t)*lt(mod(t,0.7222),0.05)+0.5*sin(2*PI*70*t)*exp(-4*(t-6.5))*gte(t,6.5)':s=44100:d=9" \
  -filter_complex_script filter-content.txt \
  -map '[vout]' -map 0:a \
  -c:v libx264 -pix_fmt yuv420p -r 30 -crf 20 \
  -c:a aac -b:a 96k -shortest "$CLIP"

# --- langkah 2: end card press pack di 2,5 detik terakhir ---------------
W=1080 H=1920 LEN=2.5 REST=1.433 CX=210 CY=1232 CW=5 CH=78 MID=1271 SIZE=62 HOLD=0
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$CLIP")
T=$(awk "BEGIN{print $D+$HOLD-$LEN}")
ffmpeg -y -v error -i "$CLIP" -c:v libvpx-vp9 -i "$CARD" -filter_complex "
[0:v]scale=$W:$H:force_original_aspect_ratio=increase,crop=$W:$H,setsar=1,fps=60,tpad=stop_mode=clone:stop_duration=$HOLD,format=yuva420p,split[clip][soft];
[soft]gblur=sigma=28,eq=saturation=0.35,fade=t=in:st=$T:d=0.8:alpha=1[soft];
[clip][soft]overlay[bg];
[1:v]format=yuva420p,setpts=PTS-STARTPTS+$T/TB[card];
[bg][card]overlay=eof_action=pass,
drawbox=x=$CX-2:y=$CY-2:w=$CW+4:h=$CH+4:color=white:t=fill:enable='gte(t,$T+$REST)',
drawtext=fontfile=$FONT:text=$CODE:fontsize=$SIZE:fontcolor=0x191419:x=$CX:y=$MID-(ascent-descent)/2:enable='gte(t,$T+$REST)'[v]" \
  -map '[v]' -map '0:a?' -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -movflags +faststart nine-seconds.mp4

ffprobe -v error -show_entries format=duration,size -show_entries stream=width,height,r_frame_rate,codec_name -of default=nw=1 nine-seconds.mp4
