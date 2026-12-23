#!/usr/bin/env bash
# Pakai: ./buat25.sh narasi.mp3 hasil.mp4
set -euo pipefail
N=$(realpath "$1"); O=$(realpath -m "$2"); cd "$(dirname "$0")"
[ "$N" = "$PWD/voice.mp3" ] || cp "$N" voice.mp3
python3 audio.py
ffmpeg -y -v error -i mix_raw.wav -af loudnorm=I=-15:TP=-1.2:LRA=9 -ar 48000 mix.wav
F=$(python3 -c "import json;print(len(json.load(open('env.json'))))"); H=$((F/2))
rm -f h0.mp4 h1.mp4
python3 render25.py 0 0 $H & A=$!; python3 render25.py 1 $H $F & B=$!; wait $A; wait $B
printf "file h0.mp4\nfile h1.mp4\n" > l.txt
ffmpeg -y -v error -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$O"
rm -f h0.mp4 h1.mp4 mix.wav mix_raw.wav l.txt; echo "Selesai: $O"
