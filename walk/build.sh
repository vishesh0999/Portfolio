#!/bin/sh
# usage: ./build.sh <case-study folder> <output folder> [site address]
set -e; cd "$(dirname "$0")"; mkdir -p "$2/assets"
python3 gen/tools_data.py "$1"
npx esbuild src/main.js --bundle --splitting --format=esm --minify --target=es2021 --outdir="$2/assets" --log-level=warning
npx esbuild src/app.css --bundle --minify "--external:*.woff2" --outfile="$2/assets/app.css" --log-level=warning
cp static/* "$2/assets/"; python3 gen/build.py "$1" "$2" $3
