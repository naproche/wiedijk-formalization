#define main main_unav
#include "unav.cpp"
#undef main
// (i): hub = source of the flow, degree 5..8; count the rules that send a unit over the spoke 0; more than 5 => a configuration occurs
u64 n2=0,f2=0,cf2=0,mx=0;
static void dfs2(){ n2++; int sure=0,open=0; const CL*o=0; for(auto&c:outR[0]){int s=st(c); if(s==2)sure++; else if(s==1){open++; if(!o)o=&c;}} if(sure+open<=5) return; for(auto&c:K) if(st(c)==2){cf2++;return;}
  if(!o){ // more than five certainly: split on kernels
    int b=-1,m=0,bn=99; for(auto&c:K) if(st(c)==1){int n=0,v=-1,mm=0; for(auto&x:c) if((dom[x.v]&x.m)!=dom[x.v]){n++;v=x.v;mm=x.m;} if(n<bn){bn=n;b=v;m=mm;}} if(b<0){f2++; show(); return;} u8 sv=dom[b]; dom[b]=sv&m; dfs2(); dom[b]=sv&~m; dfs2(); dom[b]=sv; return; }
  for(auto&x:*o){int q=dom[x.v]&x.m; if(q!=dom[x.v]){u8 sv=dom[x.v]; dom[x.v]=q; dfs2(); dom[x.v]=sv&~q; dfs2(); dom[x.v]=sv; return;}} }
static void srec(int k){ if(k==d){ build(); memset(dom,31,sizeof dom); if(outR[0].size()>5){seqs++; if(outR[0].size()>mx)mx=outR[0].size(); dfs2();} return; } for(int v=5;v<=9;v++){a[k]=v; srec(k+1);} }
int main(int ac,char**av){ FILE*f=fopen("unav.txt","r"); int n; if(fscanf(f,"%d",&n)!=1)return 1; for(int i=0;i<n;i++){Conf c; if(fscanf(f,"%d %d %d",&c.id,&c.nd,&c.nk)!=3)return 1; auto rd=[&](vector<int>&v,int k){v.resize(k);for(auto&x:v)if(fscanf(f,"%d",&x)!=1)exit(1);}; rd(c.s,c.nd);rd(c.a,c.nd);rd(c.v,c.nd);rd(c.g,c.nk); c.sp.resize(c.nd); for(int y=0;y<c.nd;y++)c.sp[c.s[y]]=y; C.push_back(c);} if(fscanf(f,"%d",&n)!=1)return 1; for(int i=0;i<n;i++){Rule r; char b[64]; if(fscanf(f,"%63s %d",b,&r.sz)!=2)return 1; r.n=b; for(int k=0;k<r.sz;k++){array<int,4>q; int nf; if(fscanf(f,"%d %d %d %d %d",&q[0],&q[1],&q[2],&q[3],&nf)!=5)return 1; r.r.push_back(q); vector<pair<int,int>> fs; for(int t=0;t<nf;t++){int x,y; if(fscanf(f,"%d %d",&x,&y)!=2)return 1; fs.push_back({x,y});} r.f.push_back(fs);} R.push_back(r);} 
 d=atoi(av[1]);
 // cheap prefilter: number of rules compatible with the spokes alone
 int tot=1; for(int i=0;i<d;i++)tot*=5; u64 cand=0; for(int c=0;c<tot;c++){int x=c; for(int i=0;i<d;i++){a[i]=5+x%5;x/=5;} int cnt=0; for(auto&r:R) if(r.sz==d){bool ok=true; for(int k=0;k<d&&ok;k++){int q=md(-2+k); if(!(a[q]>=r.r[k][0]&&a[q]<=r.r[k][1]))ok=false;} cnt+=ok;} if(cnt>5){cand++; build(); memset(dom,31,sizeof dom); seqs++; if(outR[0].size()>mx)mx=outR[0].size(); dfs2();}}
 printf("source degree %d: candidate spoke sequences %llu, most compatible rules %llu, nodes %llu, leaves with a configuration %llu, FAILURES %llu\n",d,cand,mx,n2,cf2,f2); }
