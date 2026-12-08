#!/bin/bash
# uso: fin.sh entrada_pre.mp4 saida_final.mp4  (loudness -14 LUFS, pico -1.2 dBTP)
set -e
IN=$1; OUT=$2
lj(){ ffmpeg -hide_banner -nostats -i "$1" -vn -af loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p'; }
I0=$(lj "$IN" | python3 -c "import json,sys;print(json.load(sys.stdin)['input_i'])")
G=$(python3 -c "print(round(-13.0-($I0),2))")
ffmpeg -y -v error -i "$IN" -vn -af "aresample=192000,volume=${G}dB,alimiter=limit=0.79:attack=3:release=60:level=disabled,aresample=48000" -c:a pcm_s16le mix_lim.wav
set -- $(lj mix_lim.wav | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'],d['target_offset'])")
ffmpeg -y -v error -i mix_lim.wav -af "loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=$1:measured_TP=$2:measured_LRA=$3:measured_thresh=$4:offset=$5:linear=true,alimiter=limit=0.89:level=disabled" -ar 48000 -c:a pcm_s16le mix_final.wav
ffmpeg -y -v error -i "$IN" -i mix_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$OUT"
lj "$OUT" | grep -E '"input_i"|"input_tp"'
ffprobe -v error -show_entries format=duration,size -of compact "$OUT"
