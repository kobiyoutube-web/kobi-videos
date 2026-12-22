#!/bin/bash
# Prepares a fresh machine to make Kobi videos
set -e
V=/home/claude/voice; mkdir -p $V ~/.fonts; B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s $V/kokoro.onnx ] || curl -sSL -o $V/kokoro.onnx $B/kokoro-v1.0.int8.onnx
[ -s $V/voices.bin ] || curl -sSL -o $V/voices.bin $B/voices-v1.0.bin
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi scipy fonttools brotli
T=$(mktemp -d); cd $T; npm pack @fontsource/baloo-2 >/dev/null 2>&1; tar xzf fontsource-baloo-2-*.tgz
python3 -c "from fontTools.ttLib import TTFont;import os;t=TTFont('package/files/baloo-2-latin-800-normal.woff2');t.flavor=None;t.save(os.path.expanduser('~/.fonts/Baloo2-800.ttf'))"
fc-cache -f; fc-list | grep -q 'Baloo 2' && echo READY
