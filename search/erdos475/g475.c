// Erdos 475 / Graham's rearrangement conjecture, exhaustive check for a prime p:
// every A subset of F_p^* with tmin<=|A|<=tmax has an ordering with pairwise distinct partial sums.
// Scaling by units preserves validity; with a generator g, A <-> bitmask over discrete logs and scaling = rotation,
// so it suffices to check one representative per binary necklace of length n=p-1 (FKM generation).
// Usage: g475 p tmin tmax depth shard nshards
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#ifndef QUIET
#define QUIET 0
#endif
#ifndef SEEN0
#define SEEN0 0ULL
#endif
static int P,n,tmin,tmax,D,SH,NS; static int a[128]; static int gpow[128];
static uint64_t nnecks=0, ndfs=0, fails=0, shardctr=0; static uint64_t rng=88172645463325252ULL;
static inline uint64_t xr(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static int el[64], T;
static int dfs(int k, uint64_t seen, int s, uint64_t used, long *budget){
  if(k==T) return 1; if(--*budget<0) return -1;
  for(int i=0;i<T;i++) if(!(used>>i&1)){ int ns=s+el[i]; if(ns>=P) ns-=P;
      if(!(seen>>ns&1)){ int r=dfs(k+1,seen|1ULL<<ns,ns,used|1ULL<<i,budget); if(r) return r; } }
  return 0; }
static int rdfs(int k, uint64_t seen, int s, uint64_t used, long *budget){
  if(k==T) return 1; if(--*budget<0) return -1;
  int c[64],m=0;
  for(int i=0;i<T;i++) if(!(used>>i&1)){ int ns=s+el[i]; if(ns>=P) ns-=P; if(!(seen>>ns&1)) c[m++]=i; }
  for(int i=m-1;i>0;i--){ int j=xr()%(i+1); int t=c[i]; c[i]=c[j]; c[j]=t; }
  for(int q=0;q<m;q++){ int i=c[q]; int ns=s+el[i]; if(ns>=P) ns-=P;
    int r=rdfs(k+1,seen|1ULL<<ns,ns,used|1ULL<<i,budget); if(r) return r; }
  return 0; }
static uint64_t nrest=0;
static int greedy(void){ // randomized greedy, returns 1 on success
  uint64_t used=0, seen=SEEN0; int s=0;
  for(int k=0;k<T;k++){ int c[64],m=0;
    for(int i=0;i<T;i++) if(!(used>>i&1)){int ns=s+el[i]; if(ns>=P) ns-=P; if(!(seen>>ns&1)) c[m++]=i;}
    if(!m) return 0; int i=c[xr()%m]; s+=el[i]; if(s>=P) s-=P; seen|=1ULL<<s; used|=1ULL<<i; }
  return 1; }
static void check(void){
  T=0; for(int i=1;i<=n;i++) if(a[i]) el[T++]=gpow[i-1];
  if(T<tmin||T>tmax) return; nnecks++;
  for(int r=0;r<64;r++) if(greedy()) return;
  for(int r=0;r<20000;r++){ long b=2000; int o=rdfs(0,SEEN0,0,0,&b); nrest++; if(o==1) return; if(o==0) break; }
  ndfs++; long budget=4000000000L; int ok=dfs(0,SEEN0,0,0,&budget);
  if(ok!=1){ fails++; if(!QUIET){printf("%s p=%d A={",ok==0?"COUNTEREXAMPLE":"UNDECIDED",P); for(int i=0;i<T;i++) printf("%d%s",el[i],i+1<T?",":""); printf("}\n"); fflush(stdout);}} }
static void gen(int t,int p,int ones){
  if(ones>tmax || ones+(n-t+1)<tmin) return;
  if(t==D+1){ if((shardctr++)%NS!=(uint64_t)SH) return; }
  if(t>n){ if(n%p==0) check(); return; }
  a[t]=a[t-p]; gen(t+1,p,ones+a[t]);
  if(a[t-p]==0){ a[t]=1; gen(t+1,t,ones+1); } }
int main(int c,char**v){
  P=atoi(v[1]); tmin=atoi(v[2]); tmax=atoi(v[3]); D=atoi(v[4]); SH=atoi(v[5]); NS=atoi(v[6]); n=P-1;
  int g; for(g=2;;g++){ int x=1,ord=0; do{x=x*g%P;ord++;}while(x!=1); if(ord==n) break; }
  int x=1; for(int i=0;i<n;i++){gpow[i]=x; x=x*g%P;}
  a[0]=0; gen(1,1,0);
  printf("p=%d g=%d t=[%d,%d] shard %d/%d restarts=%llu necklaces=%llu dfs_needed=%llu failures=%llu\n",P,g,tmin,tmax,SH,NS,(unsigned long long)nrest,
    (unsigned long long)nnecks,(unsigned long long)ndfs,(unsigned long long)fails); }
