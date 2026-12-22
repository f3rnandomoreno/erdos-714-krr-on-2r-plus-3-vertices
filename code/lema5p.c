/* Test of Conjecture 12 of the paper (robust components under 3-deletions).
   For each connected graph F (graph6 on stdin): mu = e - f + 1 and
   ell(F) = f - 3 - min_{|D|=3} (largest component of F - D).
   Records, for every (mu, ell), the largest f seen and one witness, and compares it with the
   conjectured bound  f <= max(2*ell+4, (mu-1)*(ell+1)).  Usage: lema5p < connected.g6 */
#include <stdio.h>
#include <string.h>
static unsigned A[32]; static int f;
static int maxcomp(unsigned rem) {
  unsigned rest = ((1u << f) - 1) & ~rem; int best = 0;
  while (rest) {
    unsigned comp = rest & -rest, fr = comp;
    while (fr) { unsigned nb = 0; for (unsigned x = fr; x; x &= x - 1) nb |= A[__builtin_ctz(x)]; nb &= rest & ~comp; comp |= nb; fr = nb; }
    rest &= ~comp; int c = __builtin_popcount(comp); if (c > best) best = c;
  }
  return best;
}
static int bestf[40][40]; static char wit[40][40][64];
int main(void) {
  char line[256]; long tot = 0;
  while (fgets(line, sizeof line, stdin)) {
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    f = line[0] - 63; memset(A, 0, sizeof A); int k = 0, e = 0;
    for (int j = 1; j < f; j++) for (int i = 0; i < j; i++, k++)
      if (((line[1 + k / 6] - 63) >> (5 - k % 6)) & 1) { A[i] |= 1u << j; A[j] |= 1u << i; e++; }
    if (f < 4) continue; tot++;
    int mn = f;
    for (int x = 0; x < f && mn > 0; x++) for (int y = x + 1; y < f; y++) for (int z = y + 1; z < f; z++) {
      int c = maxcomp((1u << x) | (1u << y) | (1u << z)); if (c < mn) mn = c;
    }
    int mu = e - f + 1, ell = f - 3 - mn;
    if (mu < 40 && ell < 40 && f > bestf[mu][ell]) { bestf[mu][ell] = f; strncpy(wit[mu][ell], line, 63); }
  }
  printf("graphs=%ld\n", tot); int viol = 0;
  for (int mu = 0; mu < 40; mu++) for (int ell = 0; ell < 40; ell++) if (bestf[mu][ell]) {
    int b1 = 2 * ell + 4, b2 = (mu - 1) * (ell + 1), bound = b1 > b2 ? b1 : b2;
    if (bestf[mu][ell] > bound) viol++;
    printf("mu=%d ell=%d maxf=%d bound=max(%d,%d)=%d %s %s\n", mu, ell, bestf[mu][ell], b1, b2, bound,
           bestf[mu][ell] > bound ? "VIOLATION" : (bestf[mu][ell] == bound ? "tight" : "ok"), wit[mu][ell]);
  }
  printf("violations=%d\n", viol);
  return 0;
}
