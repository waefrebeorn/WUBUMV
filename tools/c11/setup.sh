#!/bin/sh
# WuBu lipsync toolset setup: deps + link-depot models, local only.
set -e
cd "$(dirname "$0")/../.."
for c in cc python3 ffmpeg curl; do
  command -v $c >/dev/null || { echo "missing: $c"; exit 1; }
done
[ -d venv ] || python3 -m venv venv
venv/bin/pip install -q -r tools/c11/requirements.txt
mkdir -p ~/workspace/models/mms-fa/onnx \
         ~/workspace/tools/audio-separator-models
base=https://huggingface.co/onnx-community/mms-300m-1130-forced-aligner-ONNX/resolve/main
[ -f ~/workspace/models/mms-fa/onnx/model_int8.onnx ] || \
  curl -fsSL -o ~/workspace/models/mms-fa/onnx/model_int8.onnx \
    $base/onnx/model_int8.onnx
[ -f ~/workspace/models/mms-fa/vocab.json ] || \
  curl -fsSL -o ~/workspace/models/mms-fa/vocab.json $base/vocab.json
mdx=~/workspace/tools/audio-separator-models/UVR-MDX-NET-Voc_FT.onnx
[ -f "$mdx" ] || curl -fsSL -o "$mdx" \
  https://github.com/TRvlvr/model_repo/releases/download/all_public_uvr_models/UVR-MDX-NET-Voc_FT.onnx
make -C tools/c11 all
echo "setup OK. Run one project at a time:"
echo "python3 tools/c11/fix_whole_mv.py --project projects/MV-24_the-jelqer --work ~/whole-mv/MV-24 --out ~/MV-24_FULL.mp4 --coverage"
