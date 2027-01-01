/* C-reducibility check, written directly from the planned definition:
   P (set of proper ring colourings) is Kempe closed iff for every f in P and every pairing theta of the colours there is a
   noncrossing, type respecting partition of the ring positions such that all swaps on unions of blocks stay in P.
   Largest Kempe closed set disjoint from the extendable colourings; reducible iff it contains no contract colouring. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
#define MAXV 40
static int n,m,nx; static int adj[MAXV][MAXV]; static int xe[8][2];
static u64 *S; /* bitset over 4^n */
static inline int get(u64*b,uint32_t i){return (b[i>>6]>>(i&63))&1;}
static inline void clr(u64*b,uint32_t i){b[i>>6]&=~(1ULL<<(i&63));}
static inline void set(u64*b,uint32_t i){b[i>>6]|=(1ULL<<(i&63));}
static int ordv[MAXV],nv; static int col[MAXV]; static u64 cnt; static int cls[MAXV]; static u64*target; static int mode;
static void mark(void){ uint32_t c=0; for(int i=0;i<n;i++) c|=(uint32_t)col[i]<<(2*i); if(mode==0) clr(target,c); else set(target,c); cnt++; }
static void rec(int k,int maxc){ if(k==nv){mark();return;} int v=ordv[k]; int lim=maxc+1>3?3:maxc+1;
  for(int c=0;c<=3;c++){ int ok=1; for(int j=0;j<k&&ok;j++){int w=ordv[j]; int same=(cls[w]==cls[v]); if(same){ if(col[w]!=c) ok=0;} else if(adj[v][w]&&col[w]==c) ok=0; } if(ok){col[v]=c; rec(k+1,maxc);} } (void)lim; }
/* noncrossing structures: for 2m blocks (alternating types) all noncrossing perfect matchings of the 2m change points -> m+1 components */
static int comp_n[8]; static uint32_t (*comps[8])[9]; 
static int mt[16]; 
static void genmatch(int mm,int pos,int*stack,int sp){ int L=2*mm; if(pos==L){ if(sp) return; int k=comp_n[mm]++; 
    /* change point i lies between block i-1 and block i ; blocks 0..L-1. regions: union-find over blocks */
    int p[16]; for(int i=0;i<L;i++)p[i]=i; 
    /* chord (i,j), i<j: blocks just inside i.e. block i and block j-1 touch the same region; blocks i-1 and j touch the outer one */
    #define F(a) ({int _a=(a);while(p[_a]!=_a)_a=p[_a];_a;})
    for(int i=0;i<L;i++) if(mt[i]>i){int j=mt[i]; int a=F(i),b=F(j-1); if(a!=b)p[a]=b; a=F((i+L-1)%L); b=F(j%L); if(a!=b)p[a]=b;}
    int c=0; uint32_t w[9]; memset(w,0,sizeof w); int id[16]; for(int i=0;i<L;i++) id[i]=-1; for(int i=0;i<L;i++){int r=F(i); if(id[r]<0) id[r]=c++; w[id[r]]|=1u<<i;}
    if(c!=mm+1){fprintf(stderr,"component count %d for m=%d\n",c,mm);exit(1);} memcpy(comps[mm][k],w,sizeof w); return; }
  stack[sp]=pos; genmatch(mm,pos+1,stack,sp+1); if(sp){int i=stack[sp-1]; int si=mt[i],sj=mt[pos]; mt[i]=pos; mt[pos]=i; int save=stack[sp-1]; genmatch(mm,pos+1,stack,sp-1); stack[sp-1]=save; mt[i]=si; mt[pos]=sj;} }
static const uint64_t low[6]={0x5555555555555555ULL,0x3333333333333333ULL,0x0F0F0F0F0F0F0F0FULL,0x00FF00FF00FF00FFULL,0x0000FFFF0000FFFFULL,0x00000000FFFFFFFFULL};
static inline u64 xorlow(u64 w,int g){ for(int b=0;b<6;b++) if(g>>b&1){int s=1<<b; w=((w>>s)&low[b])|((w&low[b])<<s);} return w; }
static int perm[3][4]={{0,1,2,3},{0,2,1,3},{0,2,3,1}}; /* colour -> (type<<1|bit) code for the pairings 01|23, 02|13, 03|12 */
static u64 pass(int th){ /* one sweep for pairing th; returns number removed */
  int inv[4]; for(int c=0;c<4;c++) inv[perm[th][c]]=c; u64 removed=0; static u64 bs[256],acc[256],t1[256]; static uint32_t code[1<<14];
  for(uint32_t t=0;t<(1u<<n);t++){ /* type sequence */
    int ch[16],L=0; for(int i=0;i<n;i++) if(((t>>i)&1)!=((t>>((i+n-1)%n))&1)) ch[L++]=i; 
    int mm=L/2; if(L==0){ if(n&1) continue; } int nb=L?L:1; uint32_t base=0,flip[16]; 
    for(int j=0;j<nb;j++){ int st=L?ch[j]:0,en=L?ch[(j+1)%L]:0; int len=L?((en-st+n)%n):n; if(L==0)len=n; uint32_t fl=0; for(int q=0;q<len;q++){int i=(st+q)%n; int ty=(t>>i)&1; int c0=inv[ty<<1|(q&1)],c1=inv[ty<<1|((q&1)^1)]; base|=(uint32_t)c0<<(2*i); fl|=(uint32_t)(c0^c1)<<(2*i);} flip[j]=fl; }
    uint32_t N=1u<<nb; int W=(N+63)/64; memset(bs,0,8*W); u64 any=0;
    code[0]=base; for(uint32_t s=1;s<N;s++){ int j=__builtin_ctz(s); code[s]=code[s&(s-1)]^flip[j]; }
    for(uint32_t s=0;s<N;s++) if(get(S,code[s])) {bs[s>>6]|=1ULL<<(s&63);any=1;}
    if(!any) continue; memset(acc,0,8*W);
    if(L==0){ /* one component: swap of everything */ u64 w=bs[0]; acc[0]=w&(((w&1)<<1)|((w>>1)&1)); }
    else for(int k=0;k<comp_n[mm];k++){ memcpy(t1,bs,8*W); u64 nz=1; for(int g=0;g<=mm&&nz;g++){ uint32_t gm=comps[mm][k][g]; int hi=gm>>6,lo=gm&63; nz=0; if(hi==0){ for(int i=0;i<W;i++){t1[i]&=xorlow(t1[i],lo); nz|=t1[i];} } else for(int i=0;i<W;i++){int j=i^hi; if(j<i)continue; u64 a=t1[i],b=t1[j]; u64 r=a&xorlow(b,lo); t1[i]=r; t1[j]=xorlow(r,lo); nz|=r;} } if(nz) for(int i=0;i<W;i++) acc[i]|=t1[i]; }
    for(int i=0;i<W;i++){ u64 d=bs[i]&~acc[i]; while(d){int b=__builtin_ctzll(d); d&=d-1; clr(S,code[i*64+b]); removed++;} }
  } return removed; }
int main(void){ int id; for(int mm=1;mm<=7;mm++){ comps[mm]=malloc(sizeof(uint32_t)*9*430); comp_n[mm]=0; int st[16]; genmatch(mm,0,st,0);} 
  fprintf(stderr,"matchings"); for(int mm=1;mm<=7;mm++) fprintf(stderr," %d",comp_n[mm]); fprintf(stderr,"\n");
  u64 totcol=0; int nred=0,nD=0,nbad=0;
  while(scanf("%d %d %d %d",&id,&n,&m,&nx)==4){ int V=n+m,E; memset(adj,0,sizeof adj); scanf("%d",&E); for(int i=0;i<E;i++){int a,b;scanf("%d %d",&a,&b);adj[a][b]=adj[b][a]=1;} for(int i=0;i<nx;i++)scanf("%d %d",&xe[i][0],&xe[i][1]);
    nv=V; for(int i=0;i<V;i++)scanf("%d",&ordv[i]);
    uint32_t tot=1u<<(2*n-6); if(2*n<6)tot=1; S=calloc(tot,8); u64*Psi=calloc(tot,8);
    /* all proper ring colourings */ u64 all=0; for(uint32_t c=0;c<(1u<<(2*n-1))*2u||c==0;c++){ uint32_t r=(c>>2)|((c&3)<<(2*n-2)); uint32_t x=c^r; x=(x|(x>>1)); uint32_t mask=(2*n==32)?0x55555555:(0x55555555u&((1u<<(2*n))-1)); if((x&mask)==mask){set(S,c);all++;} if(c==((1u<<(2*n-1))-1)*2u+1u) break; }
    totcol+=all; for(int i=0;i<V;i++)cls[i]=i; target=S; mode=0; cnt=0; rec(0,-1); u64 ext=cnt; 
    for(int i=0;i<nx;i++){int a=cls[xe[i][0]],b=cls[xe[i][1]]; for(int v=0;v<V;v++) if(cls[v]==a) cls[v]=b;} target=Psi; mode=1; cnt=0; rec(0,-1); u64 con=cnt;
    int it=0; u64 rem; do{rem=0; for(int th=0;th<3;th++) rem+=pass(th); it++;}while(rem); u64 left=0,hit=0; for(uint32_t i=0;i<tot;i++){left+=__builtin_popcountll(S[i]); hit+=__builtin_popcountll(S[i]&Psi[i]);}
    int red=(con>0&&hit==0); nred+=red; nD+=(left==0); nbad+=!red; printf("%d ring %d kernel %d colourings %llu ext %llu contract %llu iterations %d left %llu %s\n",id,n,m,(unsigned long long)all,(unsigned long long)ext,(unsigned long long)con,it,(unsigned long long)left,red?(left?"C-reducible":"D-reducible"):"NOT REDUCIBLE"); fflush(stdout); free(S);free(Psi); }
  fprintf(stderr,"reducible %d of which D %d, bad %d, ring colourings %llu\n",nred,nD,nbad,(unsigned long long)totcol); return 0; }
