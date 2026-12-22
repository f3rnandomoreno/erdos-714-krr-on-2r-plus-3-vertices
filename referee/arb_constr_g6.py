import sys, random, arb_constr as C
r=int(sys.argv[1]); adj,m,s,x,y,ms=C.build(r,'rr',random.Random(0)); n=len(adj)
bits=[1 if i in adj[j] else 0 for j in range(1,n) for i in range(j)]; bits+=[0]*(-len(bits)%6)
print(chr(n+63)+''.join(chr(63+int(''.join(map(str,bits[i:i+6])),2)) for i in range(0,len(bits),6)))
