import sys
def dec(s):
    n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+= [(v>>(5-i))&1 for i in range(6)]
    E=[]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: E.append((i,j))
            k+=1
    return n,E
def enc(n,E):
    S=set(E); bits=[]
    for j in range(1,n):
        for i in range(j): bits.append(1 if (i,j) in S else 0)
    while len(bits)%6: bits.append(0)
    return chr(n+63)+''.join(chr(63+int(''.join(map(str,bits[i:i+6])),2)) for i in range(0,len(bits),6))
N=int(sys.argv[1])
for line in sys.stdin:
    line=line.strip()
    if not line: continue
    n,E=dec(line); print(enc(N,E))
