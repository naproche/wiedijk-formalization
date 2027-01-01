// Unavoidability: every cartwheel (hub degree d, spokes, hats, fans; 9 means >= 9) with positive final charge contains one of the 633 kernels
// (or a mirror image). Also: the flow over one dart exceeds 5 only if a kernel occurs.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <string>
#include <set>
using namespace std; typedef unsigned char u8; typedef unsigned long long u64;
struct Conf{int id,nd,nk; vector<int> s,sp,a,v,g;}; struct Rule{string n; int sz; vector<array<int,4>> r; vector<vector<pair<int,int>>> f;};
vector<Conf> C; vector<Rule> R; int d; int a[12];
static int M(int lo,int hi){int m=0; for(int k=lo;k<=hi;k++)m|=1<<(k-5); return m;} static int bit(int g){return 1<<((g>9?9:g)-5);}
struct Cd{int v,m;}; typedef vector<Cd> CL;
// locations: 0 hub, 1..d spokes, 100+i hats, 200+10*i+t fans
static int md(int i){return ((i%d)+d)%d;}
static int N(int i,int j){ // j-th neighbour of spoke i, -1 if not in the cartwheel
  i=md(i); int A=a[i]; if(A<=8){ j=((j%A)+A)%A; if(j==0)return 0; if(j==1)return 1+md(i-1); if(j==A-1)return 1+md(i+1); if(j==2)return 100+i; if(j==A-2)return 100+md(i+1); return 200+10*i+(j-2);} 
  if(j==0)return 0; if(j==1)return 1+md(i-1); if(j==2)return 100+i; if(j==-1)return 1+md(i+1); if(j==-2)return 100+md(i+1); return -1; }
static int posn(int i,int q){ // position of neighbour q at spoke i
  if(q==0)return 0; int A=a[i]; if(q==1+md(i-1))return 1; if(q==1+md(i+1))return A<=8?A-1:-1; if(q==100+i)return 2; if(q==100+md(i+1))return A<=8?A-2:-2; if(q>=200&&(q-200)/10==i)return 2+(q-200)%10; return -99; }
static int nxt(int p,int q,int dir){ // rotation at p: neighbour after q (dir=+1) or before q
  if(p==0) return 1+md(q-1+dir);
  if(p<=d){int i=p-1,j=posn(i,q); if(j==-99)return -1; if(a[i]>8&&(j+dir>2||j+dir<-2))return -1; return N(i,j+dir);} 
  int ch[4],n=0; if(p<200){int i=p-100; ch[0]=N(i,3);ch[1]=1+i;ch[2]=1+md(i-1);ch[3]=N(i-1,a[md(i-1)]<=8?a[md(i-1)]-3:-3);n=4;} else {int i=(p-200)/10,t=(p-200)%10; ch[0]=N(i,3+t);ch[1]=1+i;ch[2]=N(i,1+t);n=3;}
  for(int k=0;k<n;k++) if(ch[k]==q){int r=k+dir; if(r<0||r>=n)return -1; return ch[r];} return -1; }
static int degmask(int p){ if(p==0) return bit(d); if(p<=d) return bit(a[p-1]); return 31; }
map<int,int> vid; vector<int> vloc; static int var(int loc){auto it=vid.find(loc); if(it!=vid.end())return it->second; int k=vloc.size(); vid[loc]=k; vloc.push_back(loc); return k;}
// add condition loc in mask; returns false if impossible
static bool addc(CL&c,int loc,int m){ if(loc<0) return true; if(loc<=d){return (degmask(loc)&m)!=0;} if((m&31)==31) return true; int v=var(loc); for(auto&x:c) if(x.v==v){x.m&=m; return x.m!=0;} c.push_back({v,m}); return true; }
static bool inrule(const Rule&r,int i,CL&c){ int s=r.sz; if(a[i]!=s) return false; for(int k=0;k<s;k++){ int lo=r.r[k][0],hi=r.r[k][1],hl=r.r[k][2],hh=r.r[k][3]; if(!addc(c,N(i,k-2),M(lo,hi)))return false; if(!(hl==5&&hh==9)){int loc; if(k==1)loc=N(i+1,3);else if(k==2)loc=1+md(i+2);else if(k==3)loc=1+md(i-2);else if(k==4)loc=N(i-1,a[md(i-1)]<=8?a[md(i-1)]-3:-3);else {fprintf(stderr,"hat %d\n",k);exit(1);} if(!addc(c,loc,M(hl,hh)))return false;}
    for(size_t t=0;t<r.f[k].size();t++){ int jp=3+t,loc; if(k==3)loc=N(i-1,-1+jp);else if(k==1)loc=N(i+1,1+jp);else if(k==2)loc=1+md(i+jp);else{fprintf(stderr,"fan %d\n",k);exit(1);} if(!addc(c,loc,M(r.f[k][t].first,r.f[k][t].second)))return false; } } return true; }
static bool outrule(const Rule&r,int i,CL&c){ if(r.sz!=d) return false; for(int k=0;k<d;k++){int q=md(i-2+k); if(!addc(c,1+q,M(r.r[k][0],r.r[k][1])))return false; if(!addc(c,100+q,M(r.r[k][2],r.r[k][3])))return false; for(size_t t=0;t<r.f[k].size();t++){ if(!addc(c,N(q,3+t),M(r.f[k][t].first,r.f[k][t].second)))return false; } } return true; }
vector<CL> inR[12],outR[12],K; int nv;
static bool place(const Conf&c,int z0,int p0,int q0,int mir,CL&out){ static int tail[400],head[400]; static int stk[64]; static bool seen[40]; for(int i=0;i<c.nk;i++)seen[i]=false; memset(tail,-1,sizeof(int)*c.nd); out.clear(); int sp=0; 
  auto put=[&](int z,int p,int q)->bool{ // map all darts of the kernel vertex of z, dart z -> (p,q)
    int u=c.v[z],g=c.g[u]; if(p<=d){ if(p==0? g!=d : (a[p-1]!=g||g>8)) return false; } else { if(g>8) return false; if(!addc(out,p,bit(g))) return false; }
    seen[u]=true; int y=z,w=q; tail[z]=p;head[z]=q; for(int k=1;k<g;k++){ y=mir?c.sp[y]:c.s[y]; if(w>=0)w=nxt(p,w,1); if(tail[y]>=0) break; tail[y]=p; head[y]=w; } // forward
    y=z;w=q; for(int k=1;k<g;k++){ y=mir?c.s[y]:c.sp[y]; if(w>=0)w=nxt(p,w,-1); if(y==z)break; if(head[y]<0) head[y]=w; else if(w>=0&&head[y]!=w) return false; tail[y]=p; }
    stk[sp++]=z; return true; };
  if(!put(z0,p0,q0)) return false; while(sp){ int z=stk[--sp]; int y=z; int g=c.g[c.v[z]]; for(int k=0;k<g;k++,y=c.s[y]) if(c.a[y]>=0){ int o=c.a[y]; if(head[y]<0){ if(!seen[c.v[o]]) { /* maybe reachable otherwise */ } continue; } if(!seen[c.v[o]]){ if(!put(o,head[y],tail[y])) return false; } else if(tail[o]!=head[y]||head[o]!=tail[y]) { if(head[o]>=0||tail[o]!=head[y]) return false; } } }
  for(int i=0;i<c.nk;i++) if(!seen[i]) return false; for(int y=0;y<c.nd;y++) if(c.a[y]>=0&&(head[y]<0||tail[c.a[y]]!=head[y])) return false; return true; }
static void build(){ vid.clear(); vloc.clear(); K.clear(); for(int i=0;i<d;i++){inR[i].clear();outR[i].clear(); for(auto&r:R){CL c; if(inrule(r,i,c))inR[i].push_back(c); c.clear(); if(outrule(r,i,c))outR[i].push_back(c);} }
  set<vector<pair<int,int>>> S; for(auto&c:C) for(int mir=0;mir<2;mir++) for(int u=0;u<c.nk;u++){ int z0=-1; for(int y=0;y<c.nd;y++) if(c.v[y]==u){z0=y;break;} int g=c.g[u]; for(int p=0;p<=d;p++){ int dg=p==0?d:a[p-1]; if(dg!=g||(p>0&&g>8)) continue; for(int j=0;j<g;j++){ int q=p==0?1+j:N(p-1,j); CL o; if(place(c,z0,p,q,mir,o)){ vector<pair<int,int>> k; for(auto&x:o)k.push_back({x.v,x.m}); sort(k.begin(),k.end()); S.insert(k);} } } }
  vector<vector<pair<int,int>>> V(S.begin(),S.end()); sort(V.begin(),V.end(),[](const vector<pair<int,int>>&x,const vector<pair<int,int>>&y){return x.size()<y.size();}); 
  for(auto&k:V){ bool dom=false; for(auto&q:K){ bool sub=true; for(auto&x:q){ bool f=false; for(auto&y:k) if(y.first==x.v&&(y.second&~x.m)==0){f=true;break;} if(!f){sub=false;break;} } if(sub){dom=true;break;} } if(!dom){CL c; for(auto&x:k)c.push_back({x.first,x.second}); K.push_back(c);} } nv=vloc.size(); }
static u8 dom[80]; u64 nodes=0,leavesC=0,leavesN=0,seqs=0,fails=0; 
static inline int st(const CL&c){ int u=0; for(auto&x:c){int q=dom[x.v]&x.m; if(!q)return 0; if(q!=dom[x.v])u=1;} return u?1:2; } // 0 impossible 1 open 2 sure
static int lmax(int i){ const CL*o=0; int b=0; for(auto&c:inR[i]){int s=st(c); if(s==2)b++; else if(s==1&&!o)o=&c;} for(auto&c:outR[i]){int s=st(c); if(s==2)b--; else if(s==1&&!o)o=&c;} if(!o)return b; for(auto&x:*o){int q=dom[x.v]&x.m; if(q!=dom[x.v]){u8 sv=dom[x.v]; dom[x.v]=q; int r1=lmax(i); dom[x.v]=sv&~q; int r2=lmax(i); dom[x.v]=sv; return max(r1,r2);} } return b; }
static void show(){ printf("FAIL d=%d spokes",d); for(int i=0;i<d;i++)printf(" %d",a[i]); for(int v=0;v<nv;v++)printf(" [%d:%d]",vloc[v],dom[v]); printf("\n"); }
static void dfs(int base){ nodes++; for(auto&c:K) if(st(c)==2){leavesC++;return;} int tot=base,lm[12]; for(int i=0;i<d;i++){lm[i]=lmax(i);tot+=lm[i];} if(tot<=0){leavesN++;return;}
  static double sc[80][5]; double w[80]; memset(w,0,sizeof w); int bm[80]; double bw[80]; memset(bw,0,sizeof bw); memset(bm,0,sizeof bm);
  for(int i=0;i<d;i++){ for(int t=0;t<2;t++) for(auto&c:(t?outR[i]:inR[i])) if(st(c)==1){int n=0; for(auto&x:c) if((dom[x.v]&x.m)!=dom[x.v])n++; for(auto&x:c) if((dom[x.v]&x.m)!=dom[x.v]){double g=1.0/n; w[x.v]+=g; if(g>bw[x.v]){bw[x.v]=g;bm[x.v]=x.m;}}} }
  for(auto&c:K) if(st(c)==1){int n=0; for(auto&x:c) if((dom[x.v]&x.m)!=dom[x.v])n++; double g=n==1?3:n==2?0.5:n==3?0.05:0.002; for(auto&x:c) if((dom[x.v]&x.m)!=dom[x.v]){w[x.v]+=g; if(g>bw[x.v]){bw[x.v]=g;bm[x.v]=x.m;}} } (void)sc;
  int b=-1; for(int v=0;v<nv;v++) if(w[v]>0&&(b<0||w[v]>w[b]))b=v; if(b<0){fails++; if(fails<20)show(); return;} u8 sv=dom[b]; dom[b]=sv&bm[b]; dfs(base); dom[b]=sv&~bm[b]; dfs(base); dom[b]=sv; }
static bool canon(){ for(int r=0;r<d;r++) for(int m=0;m<2;m++){ for(int i=0;i<d;i++){int v=m?a[md(r-i)]:a[md(r+i)]; if(v<a[i])return false; if(v>a[i])break;} } return true; }
static int gtab[6][6][6][6][6]; 
static int bound5(int i){ // upper bound for the inflow through spoke i from the five spokes around it
  CL c; int n=0; for(auto&r:R){c.clear(); if(inrule(r,i,c))n++;} return n; }
static map<long,int> memo;
static int winbound(int i){ long key=0; for(int k=-2;k<=2;k++) key=key*10+a[md(i+k)]; for(int k=3;k<=4;k++) key=key*10+a[md(i+k)]; auto it=memo.find(key); if(it!=memo.end())return it->second; vid.clear();vloc.clear(); int b=bound5(i); memo[key]=b; return b; }
u64 big=0; 
static void sprec(int k,int part,int parts){ if(k==d){ if(!canon())return; int tot=60-10*d; for(int i=0;i<d;i++)tot+=winbound(i); if(tot<=0)return; static u64 ct=0; if((int)(ct++%parts)!=part)return; seqs++; build(); memset(dom,31,sizeof dom); u64 n0=nodes; dfs(60-10*d); if(nodes-n0>big)big=nodes-n0; return; }
  for(int v=5;v<=9;v++){ a[k]=v; if(v<a[0])continue; if(k>=6){ int tot=60-10*d; for(int i=2;i<=k-4;i++)tot+=winbound(i); tot+=5*(d-(k-5)); if(tot<=0)continue; } sprec(k+1,part,parts);} }
int main(int ac,char**av){ FILE*f=fopen("unav.txt","r"); int n; if(fscanf(f,"%d",&n)!=1)return 1; for(int i=0;i<n;i++){Conf c; if(fscanf(f,"%d %d %d",&c.id,&c.nd,&c.nk)!=3)return 1; auto rd=[&](vector<int>&v,int k){v.resize(k);for(auto&x:v)if(fscanf(f,"%d",&x)!=1)exit(1);}; rd(c.s,c.nd);rd(c.a,c.nd);rd(c.v,c.nd);rd(c.g,c.nk); c.sp.resize(c.nd); for(int y=0;y<c.nd;y++)c.sp[c.s[y]]=y; C.push_back(c);} if(fscanf(f,"%d",&n)!=1)return 1; for(int i=0;i<n;i++){Rule r; char b[64]; if(fscanf(f,"%63s %d",b,&r.sz)!=2)return 1; r.n=b; for(int k=0;k<r.sz;k++){array<int,4>q; int nf; if(fscanf(f,"%d %d %d %d %d",&q[0],&q[1],&q[2],&q[3],&nf)!=5)return 1; r.r.push_back(q); vector<pair<int,int>> fs; for(int t=0;t<nf;t++){int x,y; if(fscanf(f,"%d %d",&x,&y)!=2)return 1; fs.push_back({x,y});} r.f.push_back(fs);} R.push_back(r);} 
  d=atoi(av[1]); int part=ac>2?atoi(av[2]):0,parts=ac>3?atoi(av[3]):1; sprec(0,part,parts); printf("hub %d part %d/%d: spoke sequences %llu nodes %llu (largest %llu) leaves with a configuration %llu, leaves with charge <= 0: %llu, FAILURES %llu\n",d,part,parts,seqs,nodes,big,leavesC,leavesN,fails); return 0; }
