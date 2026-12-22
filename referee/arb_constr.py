"""Construccion del arbitro (independiente de construccion.py).
H = prisma C_k x K2 (k=x+1) subdividido, con estrella <= y-2 en cada vertice,
mas r-y aislados, en n=2r+3 vertices.  Validez por el criterio exacto:
para todo 3-conjunto D, r no es suma de ordenes de componentes de H-D.
Uso: python3 arb_constr.py rmin rmax [modo]  modo: 'rr' (round-robin) o 'rand' (reparto aleatorio admisible)"""
import sys, math, random, itertools

def psi(r):
    s = 1
    while (s*s)//4 < r+3: s += 1
    return s

def params(r):
    s = psi(r); x, y = s//2, (s+1)//2
    if r == 3: x, y = 3, 2
    return s, x, y

def build(r, mode, rng):
    s, x, y = params(r)
    k = x+1
    assert x >= 3 and 2 <= y <= r and x*y >= r+3
    I = r+1+y-2*x; assert I >= 0
    # prisma: a_i = i, b_i = k+i
    edges = [(i,(i+1)%k) for i in range(k)] + [(k+i,k+(i+1)%k) for i in range(k)] + [(i,k+i) for i in range(k)]
    cap = y-2
    sub = [0]*len(edges); star = [0]*(2*k)
    if mode == 'rr':
        # emparejamientos perfectos: travesanos; y (k par) dos emparejamientos de ciclos,
        # o (k impar) se usa un orden de aristas cualquiera con comprobacion de capacidad
        order = list(range(len(edges)))
        left = I
        while left > 0:
            progress = False
            for j in order:
                u,v = edges[j]
                if left > 0 and star[u] < cap and star[v] < cap:
                    sub[j]+=1; star[u]+=1; star[v]+=1; left-=1; progress=True
            if not progress: return None
    else:
        left = I; tries = 0
        while left > 0:
            j = rng.randrange(len(edges)); u,v = edges[j]; tries += 1
            if star[u] < cap and star[v] < cap:
                sub[j]+=1; star[u]+=1; star[v]+=1; left-=1
            if tries > 10**6: return None
    n = 2*r+3
    adj = [set() for _ in range(n)]
    nxt = 2*k
    for j,(u,v) in enumerate(edges):
        prev = u
        for _ in range(sub[j]):
            w = nxt; nxt += 1
            adj[prev].add(w); adj[w].add(prev); prev = w
        adj[prev].add(v); adj[v].add(prev)
    f = nxt
    assert f == r+3+y, (f, r, y)
    assert n - f == r - y
    m = sum(len(a) for a in adj)//2
    return adj, m, s, x, y, max(star)

def valid(adj, r):
    n = len(adj); nb = [sum(1<<w for w in a) for a in adj]
    full = (1<<n)-1
    biggest_min = n
    for D in itertools.combinations(range(n), 3):
        rem = full & ~((1<<D[0])|(1<<D[1])|(1<<D[2]))
        sums = 1; big = 0
        while rem:
            low = rem & -rem; comp = low; frontier = low
            while frontier:
                new = 0
                t = frontier
                while t:
                    b = t & -t; new |= nb[b.bit_length()-1]; t ^= b
                new &= rem & ~comp
                comp |= new; frontier = new
            rem &= ~comp
            c = bin(comp).count('1'); big = max(big, c)
            sums |= sums << c
        if (sums >> r) & 1: return False, D
        biggest_min = min(biggest_min, big)
    return True, biggest_min

if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv)>3 else 'rr'
    rng = random.Random(12345)
    for r in range(a, b+1):
        out = build(r, mode, rng)
        if out is None: print(r, 'NO SE PUDO REPARTIR'); continue
        adj, m, s, x, y, ms = out
        ok, info = valid(adj, r)
        print(f"r={r} psi={s} x={x} y={y} e={m} formula={r+4+s} maxestrella={ms} valido={ok} {'min gigante='+str(info)+' (>= r+1='+str(r+1)+')' if ok else 'D='+str(info)}", flush=True)
