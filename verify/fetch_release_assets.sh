#!/bin/sh
# Download the large certificates attached to GitHub release v1.0 into release-assets/ (curl needed).
set -eu
D=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
URL=https://github.com/mithril-logic/selfish-mining-bounds/releases/download/v1.0
FILES="upper_a45_T2000_rho67005787.txt.gz lower_a45_T1500_rho67005786.txt.gz"
mkdir -p "$D/release-assets"
for f in $FILES; do curl -fL --retry 3 -o "$D/release-assets/$f" "$URL/$f"; done
echo "downloaded; now run: sh verify/run_checks.sh"
