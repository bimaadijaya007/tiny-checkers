import json,os,sys
import urllib.request as R
D={1:(0,1),5:(2,3),2:(0,1,2,3),6:(0,1,2,3)}
DD=((1,-1),(1,1),(-1,-1),(-1,1))
def tg(q,d,k):
 r,f=q>>2,((q&3)<<1)|((q>>2)&1);dr,df=DD[d];r+=dr*k;f+=df*k
 return r*4+(f>>1)if 0<=r<8 and 0<=f<8 else -1
st=[[tg(q,d,1)for d in range(4)]for q in range(32)]
jp=[[tg(q,d,2)for d in range(4)]for q in range(32)]
def cr(c,q):return q>=28 if c==0 else q<4
def jm(b,q,p,pa,ca,o):
 c=p>>2;z=0
 for d in D[p]:
  l=jp[q][d]
  if l<0 or b[l]:continue
  m=st[q][d];v=b[m]
  if not v or v>>2==c:continue
  z=1;b[m]=0;pa.append(l);ca.append(m)
  if p in(1,5) and cr(c,l):o.append((tuple(pa),tuple(ca),1))
  else:jm(b,l,p,pa,ca,o)
  ca.pop();pa.pop();b[m]=v
 if not z and ca:o.append((tuple(pa),tuple(ca),0))
def gm(b,s):
 o=[]
 for q in range(32):
  p=b[q]
  if p and p>>2==s:b[q]=0;jm(b,q,p,[q],[],o);b[q]=p
 if o:return o
 for q in range(32):
  p=b[q]
  if p and p>>2==s:
   for d in D[p]:
    t=st[q][d]
    if t>=0 and not b[t]:o.append(((q,t),(),1 if p in(1,5) and cr(s,t) else 0))
 return o
class P:
 def __init__(s,b,d,q=0):s.b=list(b);s.s=d;s.q=q;s.u=[]
 def mk(s,m):
  pa,ca,cw=m;b=s.b;t=[b[x] for x in ca];s.u.append((m,t,s.q))
  for x in ca:b[x]=0
  p=b[pa[0]];b[pa[0]]=0
  if cw:p=2 if s.s==0 else 6
  b[pa[-1]]=p;s.q=0 if ca else s.q+1;s.s^=1
 def un(s):
  m,t,q=s.u.pop();pa,ca,cw=m;b=s.b;s.s^=1;p=b[pa[-1]]
  if cw:p=1 if s.s==0 else 5
  b[pa[-1]]=0;b[pa[0]]=p
  for x,v in zip(ca,t):b[x]=v
  s.q=q
av=(0,0,3,5,8,12,18,0);mp=[0]*32;kp=[0]*32
for q in range(32):
 r,f=q>>2,((q&3)<<1)|((q>>2)&1);v=av[r]
 if 2<=r<=5 and 2<=f<=5:v+=4
 if f in(0,7):v-=2
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 mp[q]=v;kp[q]=4*(min(f,7-f)+min(r,7-r))-10
PT=[0,mp,kp,0,0,[-mp[31-i] for i in range(32)],[-kp[31-i] for i in range(32)]]
VL=[0,100,155,0,0,-100,-155]
def ev(b):
 s=0;m=0;n=0
 for q,p in enumerate(b):
  if p:n+=1;m+=VL[p];s+=VL[p]+PT[p][q]
 return s+m*(24-n)//96
M=100000
class Q:
 def __init__(s):s.tt={};s.n=0;s.bd=0;s.ab=0
 def ng(s,p,dp,a,be,pl):
  s.n+=1
  if s.n>s.bd:s.ab=1;return 0
  if p.q>=40:return 0
  mv=gm(p.b,p.s)
  if not mv:return -M+pl
  if(dp<=0 and not mv[0][1])or pl>=128:return ev(p.b)*(1 if p.s==0 else -1)
  k=(bytes(p.b),p.s,p.q);e=s.tt.get(k);tm=None
  if e:
   tm=e[3]
   if e[0]>=dp:
    v=e[1]-pl if e[1]>M-128 else e[1]+pl if e[1]<-M+128 else e[1]
    if e[2]==0 or e[2]==1 and v>=be or e[2]==2 and v<=a:return v
  def ky(m):
   if tm is not None and m[0]==tm:return(4,0)
   if m[1]:return(3,sum(3 if p.b[x] in(2,6) else 1 for x in m[1]))
   if m[2]:return(2,0)
   return(0,0)
  mv.sort(key=ky,reverse=True)
  a0=a;bs=-M-1;bm=mv[0]
  for m in mv:
   p.mk(m);v=-s.ng(p,dp-1,-be,-a,pl+1);p.un()
   if s.ab:return 0
   if v>bs:
    bs=v;bm=m
    if v>a:
     a=v
     if a>=be:break
  s.tt[k]=(dp,bs+pl if bs>M-128 else bs-pl if bs<-M+128 else bs,2 if bs<=a0 else 1 if bs>=be else 0,bm[0])
  return bs
 def ch(s,p):
  mv=gm(p.b,p.s)
  if not mv:raise ValueError
  if len(mv)==1:return mv[0]
  n=sum(1 for x in p.b if x)
  s.bd=60000 if n<=10 else 25000 if n<=16 else 15000;s.n=0;s.ab=0;bs=mv[0]
  for dp in range(1,65):
   s.ab=0;sc=[];a=-M-1
   for m in mv:
    p.mk(m);v=-s.ng(p,dp-1,-M-1,-a,1);p.un()
    if s.ab:break
    sc.append((v,m));a=max(a,v)
   if s.ab or not sc:break
   sc.sort(key=lambda z:-z[0]);bs=sc[0][1];mv=[m for _,m in sc]
   if sc[0][0]>M-128:break
  return bs
def pp(t):
 a=t.split()
 return P([".bB..wW".index(c)for c in a[0]],1 if a[1]=="w" else 0,int(a[2]))
def mt(m):return "".join("abcdefgh"[((q&3)<<1)|((q>>2)&1)]+str((q>>2)+1)for q in m[0])
def post(u,a,b):
 r=R.Request(u+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with R.urlopen(r)as x:return json.load(x)
def main():
 u=os.environ.get("MAKEFUN_ENV_URL")
 if not u:sys.exit("MAKEFUN_ENV_URL is not set")
 s=Q()
 while True:
  g=post(u,"/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   m=mt(s.ch(pp(g["position"])))
   if m not in g["legal_moves"]:m=g["legal_moves"][0]
   g=post(u,"/move",{"game":g["game"],"move":m})
if __name__=="__main__":main()
