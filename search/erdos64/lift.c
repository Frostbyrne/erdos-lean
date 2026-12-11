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
// read graphs: "V" then V lines of 3 neighbours; print a line for each graph with no 2^m cycle
int main(int argc,char**argv){ long long B=atoll(argv[1]); char tag[256]; long long g=0, cand=0;
  while(scanf("%255s %d",tag,&V)==2){ for(int i=0;i<V;i++) scanf("%d %d %d",&adj[i][0],&adj[i][1],&adj[i][2]);
    g++; int ok=1,unk=0;
    for(int L=4;L<=V&&ok;L*=2){int r=has_cycle(L,B); if(r==1) ok=0; else if(r<0) unk=1;}
    if(ok){ cand++; printf("%s %s V=%d\n",unk?"UNK":"CAND",tag,V); fflush(stdout);} }
  fprintf(stderr,"graphs=%lld cand=%lld\n",g,cand); return 0; }
