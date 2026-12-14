// Independent brute force: for n<=N, 4<=j<=n/2, is gcd(C(n,3),C(n,j)) free of primes >=3?
// p | C(n,j) iff adding j and n-j in base p has a carry (Kummer).
#include <stdio.h>
#include <stdlib.h>
static int vp(long x,long p){int e=0;while(x%p==0){x/=p;e++;}return e;}
static int carry(long j,long k,long p){int c=0;while(j||k){long s=j%p+k%p+c; c=s>=p; if(c)return 1; j/=p;k/=p;}return 0;}
int main(int argc,char**argv){long N=atol(argv[1]); long cnt=0;
 for(long n=8;n<=N;n++){ long S[64];int ns=0; long xs[3]={n,n-1,n-2};
  for(int r=0;r<3;r++){ long x=xs[r]; while(x%2==0) x/=2; if(PMIN==5) while(x%3==0) x/=3; for(long p=PMIN;p*p<=x;p+=2){ if(x%p==0){ int e=0; while(x%p==0){x/=p;e++;} 
        int tot=vp(n,p)+vp(n-1,p)+vp(n-2,p)-(p==3?1:0); if(tot>0){int dup=0;for(int t=0;t<ns;t++)if(S[t]==p)dup=1; if(!dup)S[ns++]=p;} } }
     if(x>=PMIN){ long p=x; int tot=vp(n,p)+vp(n-1,p)+vp(n-2,p)-(p==3?1:0); if(tot>0){int dup=0;for(int t=0;t<ns;t++)if(S[t]==p)dup=1; if(!dup)S[ns++]=p;} } }
  // sort S descending (large primes kill fast)
  for(int a=0;a<ns;a++)for(int b=a+1;b<ns;b++)if(S[b]>S[a]){long t=S[a];S[a]=S[b];S[b]=t;}
  for(long j=4;j<=n/2;j++){ int shared=0; for(int t=0;t<ns;t++) if(carry(j,n-j,S[t])){shared=1;break;}
    if(!shared){cnt++; printf("COUNTEREXAMPLE n=%ld j=%ld\n",n,j);} }
 }
 printf("N=%ld counterexamples=%ld\n",N,cnt);}
