#!/bin/bash
# MV-31 FIX2 master encode: house master (CRF 18, burned-in karaoke
# subs, ~ WuBu ~ corner bug, mov_text track, track.mp4 sole audio)
# + CRF-23 size-differential proof twin + _50mb sibling (chat copy).
# Outputs use the FRESH fix2 names — the delivered master
# masters/mv31_gta6-happened_16x9.mp4 is NEVER overwritten.
# CRF-18 proof is the SIZE DIFFERENTIAL vs the CRF-23 twin (this
# VM's ffmpeg writes crf=23.0 into the x264 SEI regardless).
# Run in a single uninterrupted pass, AFTER build_master_mv31.py
# has asserted joined.mp4 = 4579 frames AND duration.
set -e
cd ~/workspace/wubutv-network/musicvideo/MV-31_gta6-happened
mkdir -p masters
VF="ass=work/swing/captions_karaoke.ass,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='~ WuBu ~':fontcolor=gold:fontsize=28:borderw=2:bordercolor=black@0.6:x=w-tw-18:y=h-th-14"
MASTER=masters/mv31_gta6-happened_16x9_fix2.mp4
ffmpeg -nostdin -v error -y -i work/swing/joined.mp4 -i track.mp4 -i work/swing/lyrics.srt \
  -filter_complex "[0:v]${VF}[v]" -map "[v]" -map 1:a -map 2:s \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -c:s mov_text -metadata:s:s:0 language=eng \
  -movflags +faststart "$MASTER"
echo "MASTER DONE: $MASTER"
ffmpeg -nostdin -v error -y -i work/swing/joined.mp4 \
  -vf "$VF" -an -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -r 24 \
  work/swing/master_crf23_fix2.mp4
echo "CRF23 TWIN DONE"
SIBLING=masters/mv31_gta6-happened_16x9_fix2_50mb.mp4
ffmpeg -nostdin -v error -y -i "$MASTER" \
  -c:v libx264 -preset medium -b:v 1350k -maxrate 1500k -bufsize 3000k \
  -pix_fmt yuv420p -r 24 -c:a copy -c:s copy -movflags +faststart "$SIBLING"
echo "50MB SIBLING DONE: $SIBLING"
ls -la masters/ work/swing/master_crf23_fix2.mp4
for f in "$MASTER" work/swing/master_crf23_fix2.mp4 "$SIBLING"; do
  echo "--- $f"
  ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames -of default=nw=1 "$f"
  ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$f"
  md5sum "$f"
done
