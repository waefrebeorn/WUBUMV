#!/bin/bash
# MV-30 master encode v3 — v2's S17 caption band at black@0.92 still
# leaked ~8% of the burned caption (faint ghost "B"/"f." at the band
# edges on the QC still). v3 makes the band fully opaque (black@1.0);
# geometry unchanged (x390 y612 w500 h100, window 111.3-114.5), since
# v2's QC confirmed the burned text sits fully inside the band.
# joined.mp4 is NOT touched (verified good: 4676 f, 194.833 s).
set -e
cd /home/hatch/workspace/wubutv-network/musicvideo/MV-30_coal-mine
rm -f masters/mv30_coal-mine-songs_16x9.mp4 work/swing/master_crf23.mp4
VF="drawbox=x=390:y=612:w=500:h=100:color=black@1.0:t=fill:enable='between(t,111.3,114.5)',ass=work/swing/captions_karaoke.ass,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='~ WuBu ~':fontcolor=gold:fontsize=28:borderw=2:bordercolor=black@0.6:x=w-tw-18:y=h-th-14"
ffmpeg -y -nostdin -loglevel error -i work/swing/joined.mp4 -i track.mp3 -i work/swing/lyrics.srt \
  -map 0:v:0 -map 1:a:0 -map 2:0 -vf "$VF" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -c:s mov_text -metadata:s:s:0 language=eng \
  -movflags +faststart masters/mv30_coal-mine-songs_16x9.mp4
echo "MASTER_V3_RC=$?"
ffmpeg -y -nostdin -loglevel error -i work/swing/joined.mp4 -vf "$VF" -an \
  -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -r 24 work/swing/master_crf23.mp4
echo "CRF23_V3_RC=$?"
ls -l masters/mv30_coal-mine-songs_16x9.mp4 work/swing/master_crf23.mp4
echo ENCODE_V3_DONE
