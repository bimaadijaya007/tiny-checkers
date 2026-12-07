import json,os,urllib.request as R
A=int('01'*8,16)
H=A<<7
M=10000
U=M-128
W=-M+128
K=(1<<84)-1
C=1<<90
V=(100,155,-100,-155)
D=((7,~A),(9,~H),(-7,~H),(-9,~A))
T=[[100+2*(i>>3)+8*(i<8)for i in range(64)],[155]*64,[-114+2*(i>>3)-8*(i>=56)for i in range(64)],[-155]*64]
J=[[]for _ in range(64)]
for q in range(64):
 r,f=q>>3,q&7
 for d in(7,9,-7,-9):
  l=q+2*d
  if 0<=l<64 and abs((l&7)-f)==2:J[q].append((q+d,l))
def jm(o,k,e,f,z,q,g,p,n,t):
 y=e|f
 v=o|k|y
 w=0
 for m,l in J[q]:
  if not g and(l>q)^(1-z):continue
  if(y>>m)&1 and not(v>>l)&1:
   w=1
   b=1<<m
   e2,f2=(e^b,f)if e&b else(e,f^b)
   d2=(1<<q)^(1<<l)
   o2,k2=(o,k^d2)if g else(o^d2,k)
   p2=p|(l<<(6*n))
   if not g and(l>=56 if z==0 else l<8):t.append(p2|((n+1)<<84)|C)
   else:jm(o2,k2,e2,f2,z,l,g,p2,n+1,t)
 if not w and n>1:t.append(p|(n<<84)|C)
def gm(B,z,y=0):
 u,v,w,x=B[:4]
 o,k,e,f=B[2*z],B[2*z+1],B[2-2*z],B[3-2*z]
 g=D[2*z:2*z+2]
 e2=e|f
 r=~(u|v|w|x)&(1<<64)-1
 c=0
 h=[]
 d=0
 for P,ds in((o,g),(k,D)):
  if not P:continue
  for s,m in ds:
   t=(P&m)<<s if s>0 else(P&m)>>-s
   a=t&e2
   if a:
    l=((a&m)<<s if s>0 else(a&m)>>-s)&r
    if l:
     if y:return 1
     c|=(l>>(2*s)if s>0 else l<<(-2*s))&P
   if y:
    if t&r:d=1
   else:h.append((t&r,s))
 if y:return 2 if d else 0
 if c:
  p=[]
  a=c
  while a:
   b=a&-a
   q=b.bit_length()-1
   a^=b
   jm(o,k,e,f,z,q,(k>>q)&1,q,1,p)
  p.sort(reverse=True)
  return p
 p=[]
 for t,s in h:
  m=t>>s if s>0 else t<<-s
  while m:
   b=m&-m
   q=b.bit_length()-1
   m^=b
   a=q+s
   p.append(q|(a<<6)|(2<<84))
 return p
class P:
 def __init__(s,b):s.b=b;s.board=b;s.side=b[4]
def pp(t):
 a=t.split()
 b=[0,0,0,0];c=d=e=0
 for s,h in enumerate(a[0]):
  if h=='.':continue
  i="bBwW".index(h);q=s*2+((s>>2)&1);b[i]|=1<<q;c+=T[i][q];d+=V[i];e+=1
 z=a[1]=="w"
 return P(b+[z,int(a[2]),c,d,e])
def mt(m):
 n=(m>>84)&63
 p=m&K
 return"".join("abcdefgh"[q&7]+str((q>>3)+1)for q in[(p>>(6*i))&63 for i in range(n)])
def ap(B,m):
 u,v,w,x,z,q,s,d,e=B
 W=[u,v,w,x]
 n=(m>>84)&63
 p=m&K
 a=p&63
 f=2-2*z;g=3-2*z;c=2*z+((v if z==0 else x)>>a&1)
 t=m&C
 o=a
 for i in range(1,n):
  b=(p>>(6*i))&63
  if t:
   h=(b+o)>>1
   j=f+((W[g]>>h)&1)
   W[j]^=1<<h
   s-=T[j][h]
   d-=V[j]
   e-=1
  o=b
 l=c%2==0 and(o>=56 if z==0 else o<8)
 k=c+1 if l else c
 W[c]^=1<<a
 W[k]^=1<<o
 s+=T[k][o]-T[c][a]
 d+=V[k]-V[c]
 return W+[1-z,0 if t else q+1,s,d,e]
def ev(B):
 return(B[6]+B[7]*(24-B[8])//96)*(1-2*B[4])
class S:
 def __init__(s):s.tt={};s.n=0;s.bd=0;s.ab=0
 def ng(s,B,d,a,b,p):
  s.n+=1
  if s.n>s.bd:s.ab=1;return 0
  if B[5]>=40:return 0
  t=s.tt
  k=tuple(B)
  e=t.get(k)
  m=e[3] if e else None
  if e and e[0]>=d:
   v=e[1]
   w=v-p if v>U else v+p if v<W else v
   if e[2]==0 or e[2]==1 and w>=b or e[2]==2 and w<=a:return w
  if d<=0:
   y=gm(B,B[4],1)
   if y==0:return-M+p
   if y==2:return ev(B)
  mv=gm(B,B[4])
  if not mv:return-M+p
  if p>99:return ev(B)
  if m and m in mv:mv.remove(m);mv.insert(0,m)
  a0=a;bs=-M-1;bm=mv[0]
  for x in mv:
   v=-s.ng(ap(B,x),d-1,-b,-a,p+1)
   if s.ab:return 0
   if v>bs:
    bs=v;bm=x
    if v>a:
     a=v
     if a>=b:break
  f=2 if bs<=a0 else 1 if bs>=b else 0
  u=bs+p if bs>U else bs-p if bs<W else bs
  t[k]=(d,u,f,bm)
  return bs
 def choose(s,po):
  B=po.b
  mv=gm(B,B[4])
  if not mv:raise ValueError
  if len(mv)==1:return mv[0]
  n=B[8]
  s.bd=9000 if n<=10 else 6000
  s.n=0;bs=mv[0]
  for d in range(64):
   s.ab=0;sc=[];a=-M-1
   for x in mv:
    v=-s.ng(ap(B,x),d,-M-1,-a,1)
    if s.ab:break
    sc.append((v,x))
    if v>a:a=v
   if s.ab or not sc:break
   sc.sort(reverse=True)
   bs=sc[0][1]
   mv=[x for _,x in sc]
   if sc[0][0]>U:break
  return bs
def ps(u,a,b):
 return json.load(R.urlopen(R.Request(u+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
def main():
 u=os.environ["MAKEFUN_ENV_URL"]
 s=S()
 while True:
  g=ps(u,"/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   m=mt(s.choose(pp(g["position"])))
   g=ps(u,"/move",{"game":g["game"],"move":m})
if __name__=="__main__":main()
Searcher=S;parse_position=pp;move_text=mt;gen_moves=gm
