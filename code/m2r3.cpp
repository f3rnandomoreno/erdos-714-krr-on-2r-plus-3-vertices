// n = 2r+3 (Lemma 5 of the paper).  H valid (complement has no K_{r,r}) <=> for every 3-set D, no union of components
// of H-D has exactly r vertices.  Input: graph6 graphs F (no isolated vertices); H = F + t K1,
// t = 2r+3-f.  Prints valid F.  Usage: m2r3 r
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <string>
// F must have at most 31 vertices (so r <= 14).
typedef unsigned long long ull; typedef unsigned u;
static int f, n, r, t; static u a[32];
static bool hits_r(u removed, int tt) {
  u rest = ((1u << f) - 1) & ~removed; ull S = 1;
  while (rest) {
    u comp = rest & -rest, fr = comp;
    while (fr) { u nb = 0; for (u x = fr; x; x &= x - 1) nb |= a[__builtin_ctz(x)]; nb &= rest & ~comp; comp |= nb; fr = nb; }
    rest &= ~comp; S |= S << __builtin_popcount(comp);
  }
  ull T = S; for (int j = 0; j < tt; j++) T |= T << 1;
  return (T >> r) & 1;
}
static bool valid() {
  for (int x = 0; x < f; x++) for (int y = x + 1; y < f; y++) for (int z = y + 1; z < f; z++)
    if (hits_r((1u << x) | (1u << y) | (1u << z), t)) return false;
  if (t >= 1) for (int x = 0; x < f; x++) for (int y = x + 1; y < f; y++) if (hits_r((1u << x) | (1u << y), t - 1)) return false;
  if (t >= 2) for (int x = 0; x < f; x++) if (hits_r(1u << x, t - 2)) return false;
  if (t >= 3 && hits_r(0, t - 3)) return false;
  return true;
}
int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "usage: m2r3 r < graphs.g6\n"); return 1; }
  r = atoi(argv[1]); n = 2 * r + 3; std::string s; long tot = 0, ok = 0;
  while (std::getline(std::cin, s)) {
    if (s.empty()) continue;
    f = s[0] - 63; if (f > 31) { fprintf(stderr, "m2r3: f > 31 not supported\n"); return 1; }
    memset(a, 0, sizeof a); int k = 0;
    for (int j = 1; j < f; j++) for (int i = 0; i < j; i++, k++) if (((s[1 + k / 6] - 63) >> (5 - k % 6)) & 1) a[i] |= 1u << j, a[j] |= 1u << i;
    t = n - f; tot++; if (t < 0) continue;
    if (valid()) { ok++; printf("%s\n", s.c_str()); }
  }
  fprintf(stderr, "r=%d read=%ld valid=%ld\n", r, tot, ok);
}
