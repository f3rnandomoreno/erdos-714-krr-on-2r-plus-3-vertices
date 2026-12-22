"""(1) Lema P por fuerza bruta en el prisma C_k x K2.
   (2) Perdidas: para TODO reparto de subdivisiones con estrella<=c (exhaustivo),
       F-D conserva una componente de orden >= f-3-(c+1) para todo 3-conjunto D."""
import itertools, sys
def prism(k):
    E = [(i,(i+1)%k) for i in range(k)] + [(k+i,k+(i+1)%k) for i in range(k)] + [(i,k+i) for i in range(k)]
    return 2*k, E
def comps(nv, alive, E):
    par = {v:v for v in alive}
    def fd(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for u,v in E:
        if u in par and v in par: par[fd(u)] = fd(v)
    cnt = {}
    for v in alive: cnt[fd(v)] = cnt.get(fd(v),0)+1
    return sorted(cnt.values(), reverse=True)
def lemaP(k):
    nv, E = prism(k); bad = 0
    for a in range(4):
        for X in itertools.combinations(range(nv), a):
            alive = [v for v in range(nv) if v not in X]
            Eal = [e for e in E if e[0] not in X and e[1] not in X]
            for Y in itertools.combinations(range(len(Eal)), 3-a):
                E2 = [e for j,e in enumerate(Eal) if j not in Y]
                c = comps(nv, alive, E2)
                if c[0] < len(alive)-1: bad += 1; print('LemaP falla', k, X, Y, c)
    return bad
def perdidas(k, c):
    nv, E = prism(k); m = len(E); worst = -1; cnt = 0
    def rec(j, sub, star):
        nonlocal worst, cnt
        if j == m:
            cnt += 1
            # construir F
            adj = []; nxt = nv; FE = []
            for jj,(u,v) in enumerate(E):
                prev = u
                for _ in range(sub[jj]): FE.append((prev,nxt)); prev = nxt; nxt += 1
                FE.append((prev,v))
            f = nxt
            for D in itertools.combinations(range(f), 3):
                alive = [v for v in range(f) if v not in D]
                big = comps(f, alive, FE)[0]
                loss = f-3-big
                if loss > worst: worst = loss
                if loss > c+1: print('PERDIDA', k, c, sub, D, loss); return
            return
        u,v = E[j]
        for t in range(0, c+1):
            if star[u]+t <= c and star[v]+t <= c:
                star[u]+=t; star[v]+=t; sub.append(t)
                rec(j+1, sub, star)
                sub.pop(); star[u]-=t; star[v]-=t
    rec(0, [], [0]*nv)
    return worst, cnt
if __name__ == '__main__':
    for k in range(3, 13):
        print('Lema P k=%d: fallos=%d' % (k, lemaP(k)), flush=True)
    for k, c in [(4,0),(4,1),(4,2),(4,3),(5,1),(5,2),(6,1),(6,2),(7,1)]:
        w, cnt = perdidas(k, c)
        print('perdidas k=%d c=%d: repartos=%d perdida max=%d (cota c+1=%d)' % (k, c, cnt, w, c+1), flush=True)
