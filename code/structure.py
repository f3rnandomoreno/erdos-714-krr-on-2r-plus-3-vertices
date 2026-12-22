"""Structure of the valid graphs F found at e = m'(r) (Section 5 of the paper).
For each F (graph6, no isolated vertices) on n = 2r+3 vertices it records: f, t = n-f, the orders of the
components of F, the cyclomatic number mu = e-f+c, whether the giant property holds (every 3-set D of
V(F) leaves a component of order >= r+1), the number of leaves, and the degrees (>= 3) of the branch
vertices of the 2-core.  Prints one line per class with its count and one example.
Usage: python3 structure.py r file.g6"""
import sys, itertools, collections

def decode(line):
    n = ord(line[0]) - 63; bits = []
    for ch in line[1:]:
        bits += [((ord(ch) - 63) >> (5 - i)) & 1 for i in range(6)]
    adj = [set() for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                adj[i].add(j); adj[j].add(i)
            k += 1
    return n, adj

def components(n, adj, removed=()):
    seen = set(removed); out = []
    for v in range(n):
        if v in seen:
            continue
        stack = [v]; seen.add(v); comp = [v]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if w not in seen:
                    seen.add(w); stack.append(w); comp.append(w)
        out.append(comp)
    return out

def two_core(n, adj):
    alive = set(range(n)); changed = True
    while changed:
        changed = False
        for v in list(alive):
            if len(adj[v] & alive) <= 1:
                alive.discard(v); changed = True
    return alive

if __name__ == '__main__':
    r = int(sys.argv[1]); n = 2 * r + 3; count = collections.Counter(); example = {}
    for line in open(sys.argv[2]):
        line = line.strip()
        if not line:
            continue
        f, adj = decode(line); e = sum(map(len, adj)) // 2
        comps = sorted((len(c) for c in components(f, adj)), reverse=True)
        giant = all(max(map(len, components(f, adj, D))) >= r + 1 for D in itertools.combinations(range(f), 3))
        core = two_core(f, adj)
        branch = sorted((len(adj[v] & core) for v in core if len(adj[v] & core) >= 3), reverse=True)
        leaves = sum(1 for a in adj if len(a) == 1)
        key = (f, n - f, tuple(comps), e - f + len(comps), 'giant' if giant else 'no-giant', leaves,
               ''.join(map(str, branch)))
        count[key] += 1; example.setdefault(key, line)
    print(f"r={r} n={n} graphs={sum(count.values())}")
    for k, c in sorted(count.items()):
        print(f"  f={k[0]} t={k[1]} components={list(k[2])} mu={k[3]} {k[4]} leaves={k[5]} "
              f"branch_degrees={k[6]} : {c}   e.g. {example[k]}")
