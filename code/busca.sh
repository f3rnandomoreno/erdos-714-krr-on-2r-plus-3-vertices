#!/bin/bash
# Exhaustive search for n = 2r+3.  For each e = emin..emax it generates, with nauty's geng, all graphs F
# with minimum degree >= 1, exactly e edges and r+4 <= f <= min(2r+3, 2e) vertices
# (t = 2r+3-f <= r-1, since r isolated vertices together with any r other vertices give A and B),
# and passes every graph through both checkers, build/m2r3 (component criterion) and build/directo
# (direct test over r-sets).  It prints MISMATCH if their counts differ for some (e, f), and stops
# at the first e with a valid graph.  Valid graphs F go to OUTDIR/valid_r{r}_e{e}.g6.
# By monotonicity, "valid=0" at e means that no valid graph has e or fewer edges.
# Usage: GENG=/path/to/geng code/busca.sh r emin emax [OUTDIR]     (run from the package root)
set -u
cd "$(dirname "$0")/.."
G=${GENG:-geng}; r=$1; n=$((2*r+3)); out=${4:-out}; mkdir -p "$out"
tmp=$(mktemp "$out/graphs.XXXXXX"); trap 'rm -f "$tmp"' EXIT
for ((e=$2; e<=$3; e++)); do
  file="$out/valid_r${r}_e${e}.g6"; : > "$file"; tot=0
  for ((f=r+4; f<=n && f<=2*e; f++)); do
    "$G" -q -d1 $f $e:$e > "$tmp"
    c1=$(build/m2r3 $r < "$tmp" 2>/dev/null | tee -a "$file" | wc -l)
    c2=$(build/directo $r < "$tmp" 2>/dev/null | wc -l)
    [ $c1 -ne $c2 ] && echo "MISMATCH r=$r e=$e f=$f $c1 $c2"
    tot=$((tot+$(wc -l < "$tmp")))
  done
  v=$(wc -l < "$file" | tr -d ' ')
  echo "r=$r n=$n e=$e graphs=$tot valid=$v"
  [ $v -gt 0 ] && break
done
