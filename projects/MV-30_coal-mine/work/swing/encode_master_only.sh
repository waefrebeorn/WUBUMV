#!/bin/bash
# MV-30 master encode ONLY (joined.mp4 already built + verified:
# 4676 frames, 194.833 s, 1280x720). The first encode attempt was killed
# by a runtime service restart before the moov was written; this rerun
# does NOT touch joined.mp4 (one assembly pass owns it).
set -e
cd /home/hatch/workspace/wubutv-network/musicvideo/MV-30_coal-mine
rm -f masters/mv30_coal-mine-songs_16x9.mp4 work/swing/master_crf23.mp4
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
echo ENCODE_ONLY_DONE
