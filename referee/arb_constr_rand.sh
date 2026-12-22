#!/bin/sh
# Repartos aleatorios admisibles (estrella <= y-2), 5 semillas, r=3..30
cd "$(dirname "$0")"
for seed in 1 2 3 4 5; do
  python3 -c "
import random, arb_constr as C
rng=random.Random($seed)
for r in range(3,31):
    out=C.build(r,'rand',rng)
    if out is None: print('seed',$seed,'r',r,'NO'); continue
    adj,m,s,x,y,ms=out; ok,info=C.valid(adj,r)
    print('seed',$seed,'r',r,'e',m,'formula',r+4+s,'valido',ok,'mingig',info)
"
done
