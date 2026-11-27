#!/bin/sh
# Rebuild certificates with the float solver (numpy needed). Run from the repo root:
#   sh build/regenerate.sh [OUTDIR] [small|all]
#   small (default, ~1 min): the T=250 and T=1000 certificates and the T<=250 controls
#   all   (several minutes; under 300 MB RAM per build): also the T=2000 headline and the T=1500 lower certificate
# gzip bytes contain a time stamp, so compare DECOMPRESSED hashes:  zcat FILE | sha256sum
# (expected values in build/DECOMPRESSED_SHA256). Then check the rebuilt files with verify/check_cert.py.
set -e
O=${1:-regen}; WHAT=${2:-small}; mkdir -p "$O"
D=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
M="nice python3 $D/mkcert.py"
$M 9/20 250  67078/100000 max "$O/upper_a45_T250_rho67078.txt.gz" 0.98
$M 9/20 1000 67006/100000 max "$O/upper_a45_T1000_rho67006.txt.gz" 0.98
$M 9/20 95   33/50        max "$O/NEG_dual_a45_T95_rho66.txt.gz" 1.02
$M 9/20 250  13409/20000  corrected "$O/NEG_pol_a45_T250_rho67045.txt.gz" 0.98 "$O/NEG_pol_a45_T250_rho67045.pol.gz"
if [ "$WHAT" = all ]; then
  $M 9/20 2000 67005787/100000000 max   "$O/upper_a45_T2000_rho67005787.txt.gz" 0.98
  $M 9/20 1500 67005786/100000000 under "$O/lower_a45_T1500_rho67005786.txt.gz" 0.98 "$O/lower_a45_T1500_rho67005786.pol.gz"
  # optional extra negative controls at rho = 0.67005785 (just below the T=2000 root): must FAIL / give positive gain
  $M 9/20 2000 67005785/100000000 max       "$O/NEG_dual_a45_T2000_rho67005785.txt.gz" 1.02
  $M 9/20 2000 67005785/100000000 corrected "$O/NEG_pol_a45_T2000_rho67005785.txt.gz" 0.98 "$O/NEG_pol_a45_T2000_rho67005785.pol.gz"
fi
echo ALL_BUILT
