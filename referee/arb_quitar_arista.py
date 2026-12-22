"""Sensibilidad: quitar cada arista de la construccion y comprobar que deja de ser valida."""
import random, arb_constr as C
for r in range(3, 26):
    adj, m, s, x, y, ms = C.build(r, 'rr', random.Random(0))
    E = [(u,v) for u in range(len(adj)) for v in adj[u] if u < v]
    still = 0
    for (u,v) in E:
        adj[u].discard(v); adj[v].discard(u)
        ok, _ = C.valid(adj, r)
        still += ok
        adj[u].add(v); adj[v].add(u)
    print(f"r={r} e={m} aristas cuya eliminacion conserva validez: {still}", flush=True)
