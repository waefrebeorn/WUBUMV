#!/bin/bash
# MV-30 FIX2 master encode — identical finishing chain to fix1
# (S17 caption band black@1.0, karaoke ASS, ~ WuBu ~ bug), input is
# the capped-map joined file. joined_fix2.mp4 must be verified
# first (4676 f, 194.833 s). Fresh output filenames; fix1 untouched.
set -e
cd /home/hatch/workspace/wubutv-network/musicvideo/MV-30_coal-mine
VF="drawbox=x=390:y=612:w=500:h=100:color=black@1.0:t=fill:enable='between(t,111.3,114.5)',ass=work/swing/captions_karaoke.ass,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='~ WuBu ~':fontcolor=gold:fontsize=28:borderw=2:bordercolor=black@0.6:x=w-tw-18:y=h-th-14"
ffmpeg -y -nostdin -loglevel error -i work/swing/joined_fix2.mp4 -i track.mp3 -i work/swing/lyrics.srt \
  -map 0:v:0 -map 1:a:0 -map 2:0 -vf "$VF" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -c:s mov_text -metadata:s:s:0 language=eng \
  -movflags +faststart masters/mv30_coal-mine-songs_16x9_fix2.mp4
echo "MASTER_FIX2_RC=$?"
ffmpeg -y -nostdin -loglevel error -i work/swing/joined_fix2.mp4 -vf "$VF" -an \
  -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -r 24 work/swing/master_crf23_fix2.mp4
echo "CRF23_FIX2_RC=$?"
ffmpeg -y -nostdin -loglevel error -i masters/mv30_coal-mine-songs_16x9_fix2.mp4 \
  -map 0:v:0 -map 0:a:0 -map 0:s:0 \
  -c:v libx264 -preset medium -b:v 1550k -maxrate 1700k -bufsize 3400k -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 128k -ar 48000 -ac 2 -c:s mov_text \
  -movflags +faststart masters/mv30_coal-mine-songs_16x9_fix2_50mb.mp4
echo "CHAT_FIX2_RC=$?"
ls -l masters/mv30_coal-mine-songs_16x9_fix2.mp4 work/swing/master_crf23_fix2.mp4 masters/mv30_coal-mine-songs_16x9_fix2_50mb.mp4
echo ENCODE_FIX2_DONE
