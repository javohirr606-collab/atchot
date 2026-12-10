#!/usr/bin/env bash
# Contact sheet of stills: tools/sheet.sh OUT.jpg t1 t2 …
set -euo pipefail
cd "$(dirname "$0")/.."
out=$1; shift
rm -rf build/shots && node tools/shoot.mjs build/shots "$@"
cd build/shots; n=$(ls f*.jpg | wc -l)
ffmpeg -hide_banner -loglevel error -y $(for f in f*.jpg; do echo -i $f; done) -filter_complex "$(for ((i=0;i<n;i++)); do printf '[%d]scale=270:480,drawtext=text=%s:x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6[v%d];' $i "$(ls f*.jpg | sed -n $((i+1))p | sed 's/f0*//;s/.jpg//')" $i; done; for ((i=0;i<n;i++)); do printf '[v%d]' $i; done; echo "xstack=inputs=$n:layout=$(python3 -c "
n=$n;c=8;print('|'.join(f'{(i%c)*270}_{(i//c)*480}' for i in range(n)))"):fill=black")" "$out"
