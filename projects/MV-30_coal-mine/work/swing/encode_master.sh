#!/bin/bash
# MV-30 master encode: ONE writer. joined.mp4 + burned karaoke ASS +
# "~ WuBu ~" gold corner bug + track.mp3 as AAC LC 48kHz + mov_text.
# CRF23 twin = size-differential proof only (this VM's SEI always
# reads crf=23.0 regardless of rate control).
set -e
cd /home/hatch/workspace/wubutv-network/musicvideo/MV-30_coal-mine
mkdir -p masters

# ---- concat segments into joined.mp4 (exactly ONE assembly pass owns it) ----
python3 - <<'EOF'
import json, os
plan = json.load(open("work/swing/plan.json"))["plan"]
with open("work/swing/concat_list.txt", "w") as f:
    for i in range(len(plan)):
        f.write(f"file '{os.path.abspath(f'work/segments/seg_{i:03d}.mp4')}'\n")
print(f"concat list: {len(plan)} segments")
EOF
ffmpeg -y -nostdin -loglevel error -f concat -safe 0 -i work/swing/concat_list.txt \
  -c copy work/swing/joined.mp4
echo "JOINED_RC=$?"
ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=nb_read_frames,width,height,r_frame_rate \
  -show_entries format=duration \
  -of default=noprint_wrappers=1 work/swing/joined.mp4

VF="ass=work/swing/captions_karaoke.ass,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='~ WuBu ~':fontcolor=gold:fontsize=28:borderw=2:bordercolor=black@0.6:x=w-tw-18:y=h-th-14"
ffmpeg -y -nostdin -loglevel error -i work/swing/joined.mp4 -i track.mp3 -i work/swing/lyrics.srt \
  -map 0:v:0 -map 1:a:0 -map 2:0 -vf "$VF" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -c:s mov_text -metadata:s:s:0 language=eng \
  -movflags +faststart masters/mv30_coal-mine-songs_16x9.mp4
echo "MASTER_ENCODE_RC=$?"
ffmpeg -y -nostdin -loglevel error -i work/swing/joined.mp4 -vf "$VF" -an \
  -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -r 24 work/swing/master_crf23.mp4
echo "CRF23_RC=$?"
ls -l masters/mv30_coal-mine-songs_16x9.mp4 work/swing/master_crf23.mp4
echo ENCODE_ALL_DONE
