/* Verificador del arbitro. H (complemento de G) en n=2r+3 vertices es valido
   sii no existen A,B disjuntos de tamano r sin aristas A-B en H, sii para todo
   r-conjunto A: |N_H[A]| >= n-r+1 = r+4.  DFS sobre A con poda por |N[A]|>n-r.
   Uso: arb_check r [print] < grafos.g6   (n del g6 debe ser 2r+3)
   Modo brute (argv[2]=="brute"): sin poda, para contrastar. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int n, r, brute;
static u64 cn[64];
static int dfs(int start, int depth, u64 U){
  if(!brute && __builtin_popcountll(U) > n-r) return 0;
  if(depth==r) return __builtin_popcountll(U) <= n-r; /* encontrado A malo */
  for(int v=start; v<=n-(r-depth); v++)
    if(dfs(v+1, depth+1, U|cn[v])) return 1;
  return 0;
}
int main(int argc,char**argv){
  r=atoi(argv[1]); int pr = argc>2 && !strcmp(argv[2],"print"); brute = argc>2 && !strcmp(argv[2],"brute");
  char line[4096]; long tot=0, val=0; long hist[200]={0};
  while(fgets(line,sizeof line,stdin)){
    char*p=line; if(*p=='>'||*p=='\n') continue;
    n=*p++-63; if(n!=2*r+3){fprintf(stderr,"n=%d != 2r+3\n",n); return 1;}
    for(int i=0;i<n;i++) cn[i]=1ULL<<i;
    int k=0, bits=0, x=0, ne=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      if(bits==0){x=*p++-63; bits=6;}
      bits--; if((x>>bits)&1){cn[i]|=1ULL<<j; cn[j]|=1ULL<<i; ne++;}
      k++; }
    tot++;
    if(!dfs(0,0,0)){ val++; hist[ne]++; if(pr) fputs(line,stdout);} 
  }
  fprintf(stderr,"r=%d n=%d total=%ld validos=%ld\n",r,2*r+3,tot,val);
  for(int e=0;e<200;e++) if(hist[e]) fprintf(stderr,"  e=%d validos=%ld\n",e,hist[e]);
  return 0;
}
