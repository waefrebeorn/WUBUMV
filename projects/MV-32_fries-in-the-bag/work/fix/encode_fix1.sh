#!/bin/bash
# MV-32 FIX1 master encode: house master (CRF 18, burned-in karaoke
# subs, ~ WuBu ~ corner bug, mov_text track, track.mp4 sole audio)
# + CRF-23 size-differential proof twin + _50mb sibling (chat copy).
# Adapted from work/swing/encode_master_mv32.sh; input is the
# verified work/fix/joined_fix1.mp4 (4138 frames, JOINED ASSERT
# PASS). CRF-18 proof is the SIZE DIFFERENTIAL vs the CRF-23 twin
# (this VM's ffmpeg writes crf=23.0 into the x264 SEI regardless —
# the SEI string is NOT proof). Single uninterrupted pass.
set -e
cd ~/workspace/wubutv-network/musicvideo/MV-32_fries-in-the-bag
mkdir -p masters
VF="ass=work/swing/captions_karaoke.ass,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='~ WuBu ~':fontcolor=gold:fontsize=28:borderw=2:bordercolor=black@0.6:x=w-tw-18:y=h-th-14"
MASTER=masters/mv32_fries-in-the-bag_16x9_fix1.mp4
ffmpeg -nostdin -v error -y -i work/fix/joined_fix1.mp4 -i track.mp4 -i work/swing/lyrics.srt \
  -filter_complex "[0:v]${VF}[v]" -map "[v]" -map 1:a -map 2:s \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -c:s mov_text -metadata:s:s:0 language=eng \
  -movflags +faststart "$MASTER"
echo "MASTER DONE: $MASTER"
ffmpeg -nostdin -v error -y -i work/fix/joined_fix1.mp4 \
  -vf "$VF" -an -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -r 24 \
  work/fix/master_crf23_fix1.mp4
echo "CRF23 TWIN DONE"
SIBLING=masters/mv32_fries-in-the-bag_16x9_fix1_50mb.mp4
ffmpeg -nostdin -v error -y -i "$MASTER" \
  -c:v libx264 -preset medium -b:v 1350k -maxrate 1500k -bufsize 3000k \
  -pix_fmt yuv420p -r 24 -c:a copy -c:s copy -movflags +faststart "$SIBLING"
echo "50MB SIBLING DONE: $SIBLING"
ls -la "$MASTER" work/fix/master_crf23_fix1.mp4 "$SIBLING"
for f in "$MASTER" work/fix/master_crf23_fix1.mp4 "$SIBLING"; do
  echo "--- $f"
  ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames -of default=nw=1 "$f"
  ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$f"
  md5sum "$f"
done
