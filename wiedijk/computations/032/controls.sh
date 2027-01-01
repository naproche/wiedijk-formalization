#!/bin/sh
# controls that must fail (after run.sh): patches that are not reducible, and lists of configurations or rules that are not sufficient
set -e
./reduce < controls-reduce.txt                        # 9001 (a vertex with 4 darts) is reducible, 9002-9004 (5 and 6 darts) are not
for k in 1 2; do mkdir -p control$k; python3 -I controls.py $k > control$k/unav.txt; ( cd control$k; echo "control $k"; ../unav 5 | tail -1 ); done
