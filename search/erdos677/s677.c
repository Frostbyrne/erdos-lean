// Complete search for Erdos 677: M(n,k)=lcm(n+1..n+k); find n<=N, m>=n+k with M(m,k)=M(n,k), 3<=k<=K.
// m is capped per (n,k) by Farhi's bound lcm(m+1..m+k) >= (m+1)*C(m+k,k-1) <= prod(n+i): we use cap(N,k) for all n<=N (monotone).
// Hash H(x)=sum_p maxexp_p * r_p mod 2^64 over window {x+1..x+k}; any hash collision is printed as HIT and must be checked exactly (none occurred).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
static uint32_t *spf; static uint8_t (*cnts)[32]; static uint32_t *sidx; static uint8_t *cnt1; static uint8_t *mx; static uint64_t SQ;
static inline uint64_t rpf(uint64_t p){uint64_t z=p+0x9e3779b97f4a7c15ULL;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static uint64_t H;
static void add(uint64_t v,int s){ // s=+1 add, -1 remove
  while(v>1){ uint32_t p=spf[v]; int e=0; while(v%p==0){v/=p;e++;}
    if(p>SQ){ if(s>0){ if(cnt1[p]++==0) H+=rpf(p);} else { if(--cnt1[p]==0) H-=rpf(p);} continue; }
    uint8_t *c=cnts[sidx[p]];
    if(s>0){c[e]++; if(e>mx[p]){H+=(uint64_t)(e-mx[p])*rpf(p); mx[p]=e;}}
    else{c[e]--; if(e==mx[p]&&c[e]==0){int b=e; while(b>0&&c[b]==0)b--; H-=(uint64_t)(e-b)*rpf(p); mx[p]=b;}}
  }}
typedef struct{uint64_t h; uint32_t x;} E;
static int cmp(const void*a,const void*b){const E*u=a,*v=b; return u->h<v->h?-1:u->h>v->h?1:(u->x<v->x?-1:u->x>v->x);}
static uint64_t capfor(uint64_t n,int k){ // largest m with (m+1)C(m+k,k-1)<=prod(n+i), via logs with safety margin
  double L=0; for(int i=1;i<=k;i++) L+=log((double)n+i);
  uint64_t lo=n,hi=(uint64_t)(n*(double)k+1000);
  while(lo<hi){uint64_t m=(lo+hi+1)/2; double R=log((double)m+1)+lgamma((double)m+k+1)-lgamma((double)k)-lgamma((double)m+2);
    if(R<=L+1e-6) lo=m; else hi=m-1;}
  return lo+1000; } // +1000 margin: float lgamma error is a few ulps; exact caps cross-checked in caps_exact.txt
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10); int K0=atoi(argv[2]); int K=atoi(argv[3]); int ctrl=argc>4;
  uint64_t CAP=capfor(N,K)+K+2;
  spf=calloc(CAP+1,4); for(uint64_t i=2;i<=CAP;i++) if(!spf[i]) for(uint64_t j=i;j<=CAP;j+=i) if(!spf[j]) spf[j]=i;
  SQ=(uint64_t)sqrt((double)CAP)+1; sidx=calloc(SQ+1,4); uint32_t ns=0; for(uint64_t p=2;p<=SQ;p++) if(spf[p]==p) sidx[p]=ns++;
  cnts=calloc(ns+1,32); cnt1=calloc(CAP+1,1); mx=calloc(SQ+1,1);
  long total=0, ctrlpairs=0;
  for(int k=K0;k<=K;k++){
    uint64_t C=capfor(N,k); E*a=malloc((C+1)*sizeof(E));
    memset(mx,0,SQ+1); memset(cnts,0,(size_t)(ns+1)*32); memset(cnt1,0,CAP+1); H=0;
    for(int i=1;i<=k;i++) add(i,1);
    for(uint64_t x=0;x<=C;x++){ a[x].h=H; a[x].x=x; add(x+1,-1); add(x+k+1,1); }
    qsort(a,C+1,sizeof(E),cmp);
    for(uint64_t i=0;i<=C;){ uint64_t j=i; while(j<=C&&a[j].h==a[i].h) j++;
      if(j-i>1){ for(uint64_t u=i;u<j;u++) for(uint64_t v=u+1;v<j;v++){ uint32_t x1=a[u].x,x2=a[v].x; // x1<x2
          if(x1<=N && x2>=x1+k){ printf("HIT k=%d n=%u m=%u\n",k,x1,x2); total++; }
          else if(ctrl && x1<=N && x2<x1+k) ctrlpairs++; } }
      i=j; }
    free(a); fprintf(stderr,"k=%d cap=%llu done\n",k,(unsigned long long)C);
  }
  printf("N=%llu K0=%d K=%d hits=%ld ctrl_overlap_pairs=%ld\n",(unsigned long long)N,K0,K,total,ctrlpairs);
}
