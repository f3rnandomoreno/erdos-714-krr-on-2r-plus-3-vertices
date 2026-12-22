/* Independent check (no components): H = F + t K1 on n = 2r+3 vertices is valid iff for every
   r-set A, the set of vertices outside A with no H-neighbour in A has fewer than r elements.
   Reads graph6 F, prints valid ones.  Usage: directo r */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, r, f; static unsigned A[32];
static int ok_graph(void) {
  /* enumerate r-subsets of n vertices by Gosper's hack */
  unsigned all = (n == 32) ? ~0u : ((1u << n) - 1);
  for (unsigned s = (1u << r) - 1; s <= all && s; ) {
    unsigned nb = 0; for (unsigned x = s; x; x &= x - 1) nb |= A[__builtin_ctz(x)];
    unsigned free_ = all & ~s & ~nb;
    if (__builtin_popcount(free_) >= r) return 0;
    unsigned c = s & -s, rr = s + c; s = (((rr ^ s) >> 2) / c) | rr;
    if (s > all) break;
  }
  return 1;
}
int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "usage: directo r < graphs.g6\n"); return 1; }
  r = atoi(argv[1]); n = 2 * r + 3; char line[512]; long tot = 0, ok = 0;
  if (n > 31) { fprintf(stderr, "directo: needs 2r+3 <= 31\n"); return 1; }
  while (fgets(line, sizeof line, stdin)) {
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    f = line[0] - 63; memset(A, 0, sizeof A); int k = 0;
    for (int j = 1; j < f; j++) for (int i = 0; i < j; i++, k++)
      if (((line[1 + k / 6] - 63) >> (5 - k % 6)) & 1) { A[i] |= 1u << j; A[j] |= 1u << i; }
    tot++; if (f > n) continue;          /* vertices f..n-1 of H are isolated */
    if (ok_graph()) { ok++; puts(line); }
  }
  fprintf(stderr, "r=%d read=%ld valid=%ld\n", r, tot, ok);
  return 0;
}
