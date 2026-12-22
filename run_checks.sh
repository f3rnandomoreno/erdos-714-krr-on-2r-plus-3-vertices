#!/bin/bash
# Reproduces the essential computations of the paper in about a minute and compares them with logs/.
# Requirements: a C and a C++ compiler (cc, c++), python3 (>= 3.8, standard library only), and nauty's
# geng (set GENG=/path/to/geng if it is not on PATH).  Output goes to out/.
# Optional: FULL=1 also runs the exhaustive search for r = 6 (about 30 s) and r = 7 (about 15 min).
set -u
cd "$(dirname "$0")"
GENG=${GENG:-geng}; export GENG
NICE="nice -n 15"
mkdir -p build out
c++ -O2 -o build/m2r3 code/m2r3.cpp && cc -O2 -o build/directo code/directo.c && cc -O2 -o build/lema5p code/lema5p.c \
  || { echo "compilation failed"; exit 1; }

step() { local name=$1; shift; local t0=$SECONDS; echo "== $name"; "$@" > "out/$name.log" 2>&1; cat "out/$name.log"; echo "   ($((SECONDS-t0)) s)"; }

# m'(r) for r = 2..7 (Theorem 1)
MVAL=(0 0 12 12 14 15 16 18)
mval() { echo ${MVAL[$1]}; }
exhaustive() { for r in "$@"; do m=$(mval $r); $NICE code/busca.sh $r $((m-1)) $m out; done; }
lemma5() { ( for f in 4 5 6 7 8 9; do "$GENG" -cq $f; done; "$GENG" -cq 10 9:16; "$GENG" -cq 11 10:15 ) | $NICE build/lema5p; }
structure() { for r in 2 3 4 5 6 7; do $NICE python3 code/structure.py $r witnesses/valid_r${r}_e$(mval $r).g6; done; }

cross() {   # the construction graphs for r = 3..14 through the two C checkers (directo only for r <= 10)
  local r=3
  while read -r g; do
    [ $r -gt 14 ] && break
    a=$(echo "$g" | build/m2r3 $r 2>/dev/null | wc -l | tr -d ' ')
    if [ $r -le 10 ]; then b=$(echo "$g" | build/directo $r 2>/dev/null | wc -l | tr -d ' '); else b=-; fi
    echo "r=$r m2r3_valid=$a directo_valid=$b"; r=$((r+1))
  done < out/construction_r3-60.g6
}

step construction_r3-60  $NICE python3 code/construccion.py 3 60 --g6 out/construction_r3-60.g6
step construction_cross  cross
if command -v "$GENG" >/dev/null 2>&1; then
  step lemma5          lemma5
  step exhaustive_r2-5 exhaustive 2 3 4 5
  rs="2 3 4 5"
  if [ "${FULL:-0}" = 1 ]; then
    step exhaustive_r6 exhaustive 6
    step exhaustive_r7 exhaustive 7
    rs="2 3 4 5 6 7"
  fi
  for r in $rs; do
    m=$(mval $r)
    sort "out/valid_r${r}_e${m}.g6" > out/_a.txt; sort "witnesses/valid_r${r}_e${m}.g6" > out/_b.txt
    if cmp -s out/_a.txt out/_b.txt; then
      echo "   r=$r: valid graphs at e=$m identical to witnesses/"; else echo "   r=$r: DIFFERENT from witnesses/"; fi
  done
else
  echo "geng not found (set GENG=/path/to/geng): skipping lemma5 and the exhaustive search"
fi
step structure structure
echo "== comparison with the expected logs in logs/"
for f in out/*.log; do b=$(basename "$f"); if [ -f "logs/$b" ]; then
  if diff -q "$f" "logs/$b" >/dev/null; then echo "   $b: identical"; else echo "   $b: DIFFERS"; fi; fi; done
