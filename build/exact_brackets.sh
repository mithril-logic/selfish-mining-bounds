#!/bin/sh
# Exact sign tests that bracket the root rho*(T) of the optimal gain of the CORRECTED over-paying MDP N'^T (alpha = 9/20).
# usage: sh build/exact_brackets.sh T LO HI   (LO, HI decimal strings, e.g. 0.6700579225 0.6700579229)
# upper certificate at HI (gain < 0 in N', exact)  => rho*(T) < HI;   exact positive-gain policy at LO => rho*(T) > LO.
set -e
T=$1; LO=$2; HI=$3; D=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd); W=${W:-/tmp/br}; mkdir -p "$W"
frac() { python3 -c "from fractions import Fraction as F; import sys; f=F(sys.argv[1]); print('%d/%d'%(f.numerator,f.denominator))" "$1"; }
python3 $D/build/mkcert.py 9/20 $T $(frac $HI) corrected $W/up_$T.txt.gz 0.9 > /dev/null
python3 $D/verify/check_cert.py $W/up_$T.txt.gz corrected | tail -2
python3 $D/build/mkcert.py 9/20 $T $(frac $LO) corrected $W/lo_$T.txt.gz 0.9 $W/lo_$T.pol.gz > /dev/null
python3 $D/verify/check_policy.py $W/lo_$T.txt.gz $W/lo_$T.pol.gz corrected | tail -2
