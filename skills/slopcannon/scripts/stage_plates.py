#!/usr/bin/env python3
"""Stage still plates into face-safe 16:9 shots at three lens sizes.

Why: crop-to-fill a portrait plate into 16:9 and you slice the top of the head and the chin. That is
what reads to the user as "the character reference alignment is cropped wrong". This finds the face
with YuNet, cuts a 16:9 window from the ORIGINAL that keeps the whole head with headroom, and repeats
the pass at three face-size fractions so one plate yields tight / medium / wide — the cheapest genuine
variety available when new generation is rate-limited.

Needs: opencv-python (>=5 has FaceDetectorYN, NO CascadeClassifier), numpy, ffmpeg.
YuNet weights (228 KB):
  https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx

usage:
  python stage_plates.py --src-dir plates/ --out-dir takes/ --yunet models/face_detection_yunet_2023mar.onnx
                         [--ffmpeg ffmpeg] [--seconds 5] [--prefix stage_]
Writes <out-dir>/<prefix><plate>_tight.mp4 etc. (static, 1280x720, 24 fps, silent).
"""
import argparse
import pathlib
import subprocess

import cv2
import numpy as np

W, H = 1280, 720
FRAMINGS = {"tight": 0.40, "medium": 0.24, "wide": 0.13}   # face height as a fraction of frame height


def face_box(det, im):
    h, w = im.shape[:2]
    det.setInputSize((w, h))
    _, faces = det.detect(im)
    if faces is None or not len(faces):
        return None
    return max(faces, key=lambda f: f[2] * f[3])


def stage(im, det, frac):
    """16:9 window that keeps the whole head, face centred slightly above middle."""
    h, w = im.shape[:2]
    fb = face_box(det, im)
    if fb is None:
        cx, cy, fh = w / 2, h * 0.35, h * 0.25
    else:
        fx, fy, fw, fh = fb[:4]
        cx, cy = fx + fw / 2, fy + fh / 2
    crop_h = fh / frac
    crop_w = crop_h * 16 / 9
    if crop_w > w:                      # plate too narrow: fit the width instead of inventing pixels
        crop_w = w
        crop_h = crop_w * 9 / 16
    x0 = max(0, min(cx - crop_w / 2, w - crop_w))
    y0 = max(0, min(cy - crop_h * 0.46, h - crop_h))   # 0.46 keeps headroom above the face centre
    crop = im[int(y0):int(y0 + crop_h), int(x0):int(x0 + crop_w)]
    if crop.size == 0:
        crop = im
    return cv2.resize(crop, (W, H), interpolation=cv2.INTER_LANCZOS4)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--yunet", required=True, help="path to face_detection_yunet_2023mar.onnx")
    ap.add_argument("--ffmpeg", default="ffmpeg")
    ap.add_argument("--seconds", type=float, default=5.0)
    ap.add_argument("--prefix", default="stage_")
    a = ap.parse_args()

    src, out = pathlib.Path(a.src_dir), pathlib.Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "_stage_tmp"
    tmp.mkdir(exist_ok=True)
    det = cv2.FaceDetectorYN.create(a.yunet, "", (640, 640), 0.5, 0.3, 5000)

    made = 0
    for p in sorted(src.glob("*.jpg")) + sorted(src.glob("*.png")):
        im = cv2.imread(str(p))
        if im is None:
            print("skip (unreadable)", p.name)
            continue
        for framing, frac in FRAMINGS.items():
            name = f"{a.prefix}{p.stem}_{framing}"
            dst = out / f"{name}.mp4"
            if dst.exists() and dst.stat().st_size > 50_000:
                continue
            frame = stage(im, det, frac)
            png = tmp / f"{name}.png"
            cv2.imwrite(str(png), frame)
            r = subprocess.run([a.ffmpeg, "-v", "error", "-y", "-loop", "1", "-i", str(png),
                                "-t", str(a.seconds), "-vf", "fps=24,format=yuv420p",
                                "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-an", str(dst)],
                               capture_output=True)
            if r.returncode == 0:
                made += 1
            else:
                print("ffmpeg failed", name, r.stderr.decode(errors="ignore")[-200:])
    print(f"staged {made} takes into {out}")


if __name__ == "__main__":
    main()
