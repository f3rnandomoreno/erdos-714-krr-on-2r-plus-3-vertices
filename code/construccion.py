"""Upper-bound construction of Theorem 2 (n = 2r+3, r >= 3), exactly as in Section 3 of the paper.

  s = psi(r) = min{ s : floor(s^2/4) >= r+3 },  x = floor(s/2),  y = ceil(s/2)   ((x, y) = (3, 2) if r = 3).
  K = prism C_k x K_2 with k = x+1 >= 4, vertices a_i = i, b_i = k+i.
  Hamiltonian cycle a_0 a_1 ... a_{k-1} b_{k-1} ... b_0 a_0 (length 2k); its edges alternate between the
  perfect matchings M1 and M2; M3 = the remaining k edges (also a perfect matching).
  I = r+1+y-2x subdivision vertices: c(e) = number of occurrences of e among the first I entries of the
  list M1, M2, M3, M1, M2, M3, ...  (every star is then at most y-2).
  F = K with edge e replaced by a path with c(e) interior vertices; f = r+3+y; H = F + (r-y) K_1.

For each r the script checks the assertions of the paper and then, by brute force over all 3-sets D:
  * valid:     the exact criterion (Lemma 5): r is not a sum of orders of components of H - D;
  * min_giant: the minimum over 3-sets D of V(F) of the largest component of F - D (the proof gives >= r+1).
Usage:  python3 construccion.py rmin rmax [--g6 FILE]   (FILE receives F in graph6, one line per r)."""
import sys, itertools

def psi(r):
    s = 1
    while (s * s) // 4 < r + 3:
        s += 1
    return s

def params(r):
    s = psi(r)
    x, y = (3, 2) if r == 3 else (s // 2, (s + 1) // 2)
    return s, x, y

def build(r):
    s, x, y = params(r)
    k = x + 1; b = 2 * k
    I = r + 1 + y - 2 * x
    assert x >= 3 and 2 <= y <= r and x * y >= r + 3 and x + y == s and 0 <= I <= (x + 1) * (y - 2)
    ham = list(range(k)) + [k + i for i in range(k - 1, -1, -1)]
    hc = [tuple(sorted((ham[i], ham[(i + 1) % b]))) for i in range(b)]
    M1, M2 = hc[0::2], hc[1::2]
    prism = set(tuple(sorted(e)) for e in [(i, (i + 1) % k) for i in range(k)]
                + [(k + i, k + (i + 1) % k) for i in range(k)] + [(i, k + i) for i in range(k)])
    M3 = sorted(prism - set(hc))
    for M in (M1, M2, M3):                      # each is a perfect matching of K
        assert len(M) == k and len(set(v for e in M for v in e)) == b
    seq = (M1 + M2 + M3) * (I // (3 * k) + 1)
    c = {e: 0 for e in prism}
    for e in seq[:I]:
        c[e] += 1
    star = [sum(c[e] for e in prism if v in e) for v in range(b)]
    assert max(star) <= y - 2
    adj = [set() for _ in range(b)]
    for (u, v) in sorted(prism):
        path = [u] + list(range(len(adj), len(adj) + c[(u, v)])) + [v]
        adj.extend(set() for _ in range(c[(u, v)]))
        for p, q in zip(path, path[1:]):
            adj[p].add(q); adj[q].add(p)
    f = len(adj); e = sum(map(len, adj)) // 2
    assert f == r + 3 + y and e == r + 4 + s and 2 * r + 3 - f == r - y
    return dict(s=s, x=x, y=y, I=I, maxstar=max(star), adj=adj, f=f, e=e)

def components(adj, removed):
    seen = set(removed); out = []
    for v in range(len(adj)):
        if v in seen:
            continue
        stack = [v]; seen.add(v); size = 1
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w); stack.append(w); size += 1
        out.append(size)
    return out

def check(adj, r):
    """returns (valid, min_giant) for H = F + t K_1 on n = 2r+3 vertices"""
    f = len(adj); t = 2 * r + 3 - f; valid = True; min_giant = f
    for j in range(4):                          # j vertices of D in F, 3-j isolated vertices in D
        if 3 - j > t:
            continue
        for D in itertools.combinations(range(f), j):
            comp = components(adj, D)
            if j == 3:
                min_giant = min(min_giant, max(comp))
            S = 1
            for a in comp + [1] * (t - (3 - j)):
                S |= S << a
            if (S >> r) & 1:
                valid = False
    return valid, min_giant

def graph6(adj):
    n = len(adj)
    if n <= 62:
        head = chr(63 + n)
    else:                                       # 63 <= n <= 258047: '~' and 18 bits in three 6-bit groups
        head = '~' + ''.join(chr(63 + ((n >> sh) & 63)) for sh in (12, 6, 0))
    bits = [1 if i in adj[j] else 0 for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    return head + ''.join(chr(63 + int(''.join(map(str, bits[i:i + 6])), 2)) for i in range(0, len(bits), 6))

if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    out = open(sys.argv[sys.argv.index('--g6') + 1], 'w') if '--g6' in sys.argv else None
    for r in range(lo, hi + 1):
        B = build(r); ok, g = check(B['adj'], r)
        print(f"r={r} n={2*r+3} psi={B['s']} x={B['x']} y={B['y']} f={B['f']} t={2*r+3-B['f']} I={B['I']} "
              f"maxstar={B['maxstar']} e={B['e']} r+4+psi={r+4+B['s']} valid={ok} min_giant={g} "
              f"{'OK' if ok and g >= r + 1 and B['e'] == r + 4 + B['s'] else 'FAIL'}", flush=True)
        if out:
            out.write(graph6(B['adj']) + '\n')
