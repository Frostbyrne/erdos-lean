// Erdős #64 probe: search I-graphs I(n,j,k) (GP(n,k)=I(n,1,k)) for a cubic graph with no cycle of length 2^m.
// For each candidate, test lengths 4,8,16,... <= V by DFS for a simple cycle of exact length L through a
// minimum vertex (canonical start), with a node budget; report "CAND" if every length is refuted exactly,
// "UNK" if some length ran out of budget without being found.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int V, adj[1024][3]; static char on[1024]; static long long budget;
static int dfs(int s,int v,int d,int L){ if(--budget<0) return -1;
  for(int i=0;i<3;i++){int w=adj[v][i];
    if(w==s && d+1==L) return 1;
    if(w<=s||on[w]||d+1>=L) continue;
    on[w]=1; int r=dfs(s,w,d+1,L); on[w]=0; if(r) return r; }
  return 0; }
// returns 1 found, 0 none, -1 unknown
static int has_cycle(int L,long long B){ int unk=0;
  for(int s=0;s<V;s++){ budget=B; memset(on,0,V); on[s]=1; int r=dfs(s,s,0,L); if(r==1) return 1; if(r<0) unk=1; }
  return unk?-1:0; }
int main(){ int n=5,j=1,k=2; V=10;
  for(int i=0;i<n;i++){ adj[i][0]=(i+j)%n; adj[i][1]=(i-j+n)%n; adj[i][2]=n+i;
    adj[n+i][0]=n+(i+k)%n; adj[n+i][1]=n+(i-k+n)%n; adj[n+i][2]=i; }
  for(int L=3;L<=10;L++) printf("L=%d:%d ",L,has_cycle(L,1000000)); printf("\n"); return 0; }
