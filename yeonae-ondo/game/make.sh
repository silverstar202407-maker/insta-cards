#!/bin/bash
# bash make.sh <이름> test            → build/<이름>_check.jpg (시작·접근·직전·성공·표지 5칸)
# 빛 효과: 기본값은 fx.json. 한 번만 바꿔 그리려면 앞에 FX=none | FX=all | FX=-godrays,-fog (끄기) | FX=bloom,rim (이것만 켜기)
# bash make.sh <이름> all <출력폴더> <B|C> <seed> "<코드 진행>"  → reel.mp4, scenes/*.jpg, check.jpg
set -e; cd "$(dirname "$0")"; X=$1; mkdir -p build; [ -d node_modules ] || npm i --no-audit --no-fund >/dev/null 2>&1
cat common.js fx.js scenes/$X.js > build/$X.src.js
npx esbuild build/$X.src.js --bundle --format=iife --minify --log-level=error --outfile=build/$X.bundle.js
if [ "$2" = test ]; then node render.js $X test 0,8,12,13
 ffmpeg -v error -y -i build/${X}_0.jpg -i build/${X}_8.jpg -i build/${X}_12.jpg -i build/${X}_13.jpg -i build/${X}_cover.jpg -filter_complex "hstack=5,scale=2300:-2" build/${X}_check.jpg; exit; fi
W=$3; mkdir -p "$W/scenes"; python3 audio.py build/$X.wav $4 $5 "$6"; node render.js $X all
ffmpeg -v error -y -framerate 30 -i build/fr_$X/%03d.jpg -i build/$X.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart "$W/reel.mp4"
cp build/fr_$X/000.jpg "$W/scenes/00_start.jpg"; cp build/fr_$X/011.jpg "$W/scenes/01_near.jpg"
for i in 0 1 2 3 4 5 6 7; do cp build/fr_$X/$(printf %03d $((13+26*i))).jpg "$W/scenes/win_$((i+1)).jpg"; done
ffmpeg -v error -y -i "$W/reel.mp4" -vf "select='eq(mod(n-13,26),0)+eq(n,12)+eq(n,14)',scale=400:-2,tile=5x2" -fps_mode vfr -frames:v 1 "$W/check.jpg"
ffprobe -v error -count_frames -select_streams v -show_entries stream=width,height,nb_read_frames,duration -of csv=p=0 "$W/reel.mp4"
