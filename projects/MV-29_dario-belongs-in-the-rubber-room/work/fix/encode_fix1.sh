#!/bin/bash
# MV-29 FIX1 master encode — mirrors work/swing/encode_master.sh
# exactly (same VF chain, same bug drawtext, same rates), pointed at
# the fix1 joined file and fix1 output names. The shipped master is
# never touched. Run from the project root.
set -euo pipefail
P=/home/hatch/workspace/wubutv-network/musicvideo/MV-29_dario-belongs-in-the-rubber-room
FIX=$P/work/fix
cd "$FIX"

# regenerate karaoke ASS + mov_text SRT from the plan/lyrics, as shipped
python3 build_captions_fix1.py

BUG="drawtext=text='\~ WuBu \~':fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:fontsize=28:fontcolor=0xFFD700:borderw=2:bordercolor=black:x=w-tw-18:y=h-th-14"
VF="ass=captions_karaoke.ass,$BUG"

# house master: CRF 18 + AAC 192k 48k + mov_text + burned karaoke + bug
ffmpeg -y -v error -i joined_fix1.mp4 -i "$P/track.mp3" -i lyrics.srt \
  -map 0:v:0 -map 1:a:0 -map 2:s:0 \
  -vf "$VF" \
  -c:v libx264 -preset medium -crf 18 -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -c:s mov_text -metadata:s:s:0 language=eng \
  -movflags +faststart \
  "$P/masters/mv29_dario-belongs-in-the-rubber-room_16x9_fix1.mp4"

# CRF-23 twin of the SAME joined file (size-differential CRF proof)
ffmpeg -y -v error -i joined_fix1.mp4 -i "$P/track.mp3" \
  -map 0:v:0 -map 1:a:0 \
  -vf "$VF" \
  -c:v libx264 -preset medium -crf 23 -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -movflags +faststart \
  master_crf23_fix1.mp4

# chat copy <=50MB (bitrate-capped, audio copied) — shipped params
ffmpeg -y -v error -i "$P/masters/mv29_dario-belongs-in-the-rubber-room_16x9_fix1.mp4" \
  -c:v libx264 -preset medium -b:v 1350k -maxrate 1500k -bufsize 3000k \
  -c:a copy -c:s copy -movflags +faststart \
  "$P/masters/mv29_dario-belongs-in-the-rubber-room_16x9_fix1_50mb.mp4"

echo ENCODE_FIX1_DONE
