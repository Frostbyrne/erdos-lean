// Exhaustive check of the i=3 low-digit (Lucas lowest-block) system for candidate n:
// n = 2^a*m (a>=2, m odd), A^3 <= 2.4 n, n <= N.  Prints any j with 4<=j<=n/2 satisfying
// j==0 mod A, j in{0,1} mod each q||B, j in {0,1,2} mod each q||C   (S-prime powers).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int NO3=0,NOFILT=0;
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 mulmod(u64 a,u64 b,u64 m){return (u128)a*b%m;}
static u64 powmod(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
static int isprime(u64 n){ if(n<2)return 0; static const u64 sp[]={2,3,5,7,11,13,17,19,23,29,31,37};
 for(int i=0;i<12;i++){if(n%sp[i]==0)return n==sp[i];}
 u64 d=n-1;int s=0;while(!(d&1)){d>>=1;s++;}
 for(int i=0;i<12;i++){u64 x=powmod(sp[i],d,n); if(x==1||x==n-1)continue; int ok=0;
  for(int r=1;r<s;r++){x=mulmod(x,x,n); if(x==n-1){ok=1;break;}} if(!ok)return 0;}
 return 1;}
static u64 gcdu(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
static u64 rho(u64 n){ if(n%2==0)return 2; for(u64 c=1;;c++){ u64 x=2,y=2,d=1,q=1,ys=2; u64 m=128,r=1;
  do{ x=y; for(u64 i=0;i<r;i++) y=(mulmod(y,y,n)+c)%n; u64 k=0;
      do{ ys=y; for(u64 i=0;i<m && i<r-k;i++){ y=(mulmod(y,y,n)+c)%n; q=mulmod(q,x>y?x-y:y-x,n);} d=gcdu(q,n); k+=m;}while(k<r&&d==1);
      r<<=1;}while(d==1);
  if(d==n){ do{ ys=(mulmod(ys,ys,n)+c)%n; d=gcdu(x>ys?x-ys:ys-x,n);}while(d==1);}
  if(d!=n) return d; } }
static u64 P[128]; static int np;
static void factor(u64 n){ if(n==1)return; if(isprime(n)){P[np++]=n;return;}
 for(u64 p=2;p<1000;p++){ if(n%p==0){ while(n%p==0){P[np++]=p;n/=p;} factor(n); return;} }
 u64 d=rho(n); factor(d); factor(n/d);}
// collect prime powers
typedef struct{u64 q;int r;} comp;
static int getcomps(u64 x,int r,comp*out,int*cnt){ np=0; factor(x); // sort-free grouping
 for(int i=0;i<np;i++){ if(P[i]==0)continue; u64 p=P[i],q=p; int e=1; for(int k=i+1;k<np;k++) if(P[k]==p){q*=p;e++;P[k]=0;}
   if(p>=5 || (!NO3 && p==3 && e>=2)){ out[*cnt].q=q; out[*cnt].r=r; (*cnt)++; } }
 return 0;}
static u64 inv(u64 a,u64 m){ // a^{-1} mod m, gcd=1
 __int128 t=0,nt=1,r=m,nr=a%m; while(nr){__int128 qq=r/nr,tmp=t-qq*nt;t=nt;nt=tmp;tmp=r-qq*nr;r=nr;nr=tmp;} if(t<0)t+=m; return (u64)t;}
long long nsol=0, ncand=0;
static void check(u64 n){
 comp cs[64]; int nc=0;
 getcomps(n-1,1,cs,&nc); int nb=nc; getcomps(n-2,2,cs,&nc);
 // A
 u64 m=n; while(!(m&1)) m>>=1; u64 A=m; if(m%3==0 && ((m/3)%3!=0 || NO3)) { A=m; while(A%3==0) A/=3; }
 // enumerate subsets of B comps
 for(long s=0;s<(1L<<nb);s++){
   u128 r=0,M=A; // j==0 mod A
   for(int t=0;t<nb;t++){ u64 q=cs[t].q; u64 want=(s>>t)&1; // x = r + M*y == want mod q
     u64 Mq=(u64)(M%q), rq=(u64)(r%q); u64 y=mulmod((want+q-rq)%q, inv(Mq,q), q); r=r+M*(u128)y; M*=q; }
   for(u128 j=r; j<=n/2; j+=M){ if(j<4) continue;
     int ok=1; for(int t=nb;t<nc;t++){ u64 jm=(u64)(j%cs[t].q); if(jm>2){ok=0;break;} }
     if(ok){ nsol++; printf("LOWDIGIT SOLUTION n=%llu j=%llu\n",(u64)n,(u64)j); fflush(stdout);} }
 }
}
int main(int argc,char**argv){ u64 N=strtoull(argv[1],0,10); u64 nmin=argc>2?strtoull(argv[2],0,10):8; if(argc>3){NO3=1;NOFILT=1;}
 for(int a=2;a<63;a++){ u64 pa=1ULL<<a; if(pa>N)break;
   for(u64 m=1; m<=N/pa; m+=2){ u64 n=pa*m; u64 A=m; if(m%3==0&&(m/3)%3!=0)A=m/3;
     long double A3=(long double)A*A*A; if(!NOFILT && A3>2.4L*(long double)n){ if((long double)m> 20.0L*sqrtl((long double)pa)*3) break; else continue;}
     if(n<nmin) continue; ncand++; check(n);} }
 printf("N=%llu candidates=%lld lowdigit_solutions=%lld\n",N,ncand,nsol); return 0;}
