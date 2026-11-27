#!/bin/sh
# Run from anywhere: sh verify/run_checks.sh   (python3 standard library only)
set -u
D=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
exec python3 "$D/verify_all.py" "$@"
