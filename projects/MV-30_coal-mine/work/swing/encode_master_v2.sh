#!/bin/bash
# MV-30 master encode v2 — same as encode_master_only.sh plus the S17
# caption cover: QC of v1 showed the S17 take's burned-in caption
# (song 111.5-114.5, line 1 only) is WIDER than the house karaoke bar,
# ghost letters peeking on both sides. Assembly call per the brief
# (karaoke-bar cover vs span cover): add an opaque backing band under
# the ASS render for exactly that window. Band geometry from the QC
# grabs: burned text spans ~x435-850, y640-690 in the 1280x720 frame;
# band x390 y612 w500 h100 covers it with margin and stays clear of
# the corner bug (x>=1105). joined.mp4 is NOT touched (verified good).
set -e
cd /home/hatch/workspace/wubutv-network/musicvideo/MV-30_coal-mine
rm -f masters/mv30_coal-mine-songs_16x9.mp4 work/swing/master_crf23.mp4
VF="drawbox=x=390:y=612:w=500:h=100:color=black@0.92:t=fill:enable='between(t,111.3,114.5)',ass=work/swing/captions_karaoke.ass,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='~ WuBu ~':fontcolor=gold:fontsize=28:borderw=2:bordercolor=black@0.6:x=w-tw-18:y=h-th-14"
ffmpeg -y -nostdin -loglevel error -i work/swing/joined.mp4 -i track.mp3 -i work/swing/lyrics.srt \
  -map 0:v:0 -map 1:a:0 -map 2:0 -vf "$VF" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -c:s mov_text -metadata:s:s:0 language=eng \
  -movflags +faststart masters/mv30_coal-mine-songs_16x9.mp4
echo "MASTER_V2_RC=$?"
ffmpeg -y -nostdin -loglevel error -i work/swing/joined.mp4 -vf "$VF" -an \
  -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -r 24 work/swing/master_crf23.mp4
echo "CRF23_V2_RC=$?"
ls -l masters/mv30_coal-mine-songs_16x9.mp4 work/swing/master_crf23.mp4
echo ENCODE_V2_DONE
