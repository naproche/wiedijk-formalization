#!/bin/sh
# usage: FOURCOLOR=/path/to/fourcolor sh run.sh      (roughly 75 minutes on one core; the programs only read the clone)
set -e
python3 -I conditions.py
python3 -I export_reduce.py > all.txt; python3 -I export_unav.py
gcc -O2 -march=native -o reduce reduce.c; g++ -O2 -march=native -std=c++17 -o unav unav.cpp; g++ -O2 -march=native -std=c++17 -o flow flow.cpp
./reduce < all.txt > reduce.out                       # last line on stderr: number of reducible configurations
for d in 5 6 7 8; do ./flow $d; done | tee unav.out                  # more than 5 units over an edge => a configuration
for d in 5 6 7 8 9 10 11; do ./unav $d; done | tee -a unav.out          # positive charge at a vertex of degree d => a configuration
