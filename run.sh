#!/bin/sh
set -e
cd "$(dirname "$0")"
gcc -O2 -o census census.c
nice -n 10 ./census 9 > census_run.log
diff census.log census_run.log
nice -n 10 python3 canonical.py > canonical_run.log
diff canonical.log canonical_run.log
gcc -O2 -o census_alt census_alt.c
nice -n 10 ./census_alt 9 > census_alt_run.log
diff census.log census_alt_run.log
nice -n 10 python3 verify.py
nice -n 10 python3 alt_verify.py
echo "run.sh PASS"
