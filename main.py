import os,json,http.client as H
R=range
C=(0,0,3,6,6,3,0,0)
N=[[-1]*32 for _ in R(4)]
for s in R(32):
 r,f=s>>2,((s&3)<<1)|(s>>2&1);e=f%2
 if r<7:
  if f:N[0][s]=s+3+e
  if f<7:N[1][s]=s+4+e
 if r:
  if f:N[2][s]=s-5+e
  if f<7:N[3][s]=s-4+e
V=[int(f'{i:08b}'[::-1],2) for i in R(256)]
def T(x):return V[x&255]<<24|V[x>>8&255]<<16|V[x>>16&255]<<8|V[x>>24]
TT={}
ND=0
BU=8000
A=Exception
def ev(m,k,o,p):
 v=4
 for x,g,w in((m,1,0),(k,1,1),(o,-1,0),(p,-1,1)):
  while x:
   y=x&-x;s=y.bit_length()-1;x^=y
   r=s>>2;f=((s&3)<<1)|(r&1)
   v+=g*(100+5*r+r*r//2+8*(r<1)+C[f]if w==0 else 175+C[f])
 n=(m|k|o|p).bit_count()
 return v+v*(24-n)//64
def cj(m,k,o,p,s,g,pa,ca,ac):
 f=0
 for d in R(4)if g else R(2):
  q=N[d][s]
  if q>=0 and(o|p)>>q&1:
   t=N[d][q]
   if t>=0 and not(m|k|o|p)>>t&1:
    f=1
    o2,p2=o&~(1<<q),p&~(1<<q)
    if not g and t>=28:ac.append((pa+(t,),ca+(q,),1))
    else:cj(m,k,o2,p2,t,g,pa+(t,),ca+(q,),ac)
 if not f and ca:ac.append((pa,ca,0))
def gn(m,k,o,p):
 oc=m|k|o|p
 ac=[]
 for x,g in((m,0),(k,1)):
  y=x
  while y:
   b=y&-y;s=b.bit_length()-1;y^=b
   cj(m,k,o,p,s,g,(s,),(),ac)
 if ac:return ac,ac
 mv=[]
 for x,g in((m,0),(k,1)):
  y=x
  while y:
   b=y&-y;s=b.bit_length()-1;y^=b
   for d in R(4)if g else R(2):
    t=N[d][s]
    if t>=0 and not oc>>t&1:mv.append(((s,t),(),1 if not g and t>=28 else 0))
 return[],mv
def ap(m,k,o,p,v):
 pa,ca,cr=v;s=pa[0];e=pa[-1];g=k>>s&1
 if g:k&=~(1<<s)
 else:m&=~(1<<s)
 for c in ca:o&=~(1<<c);p&=~(1<<c)
 if g or cr:k|=1<<e
 else:m|=1<<e
 return T(o),T(p),T(m),T(k)
def Q(m,k,o,p,a,b,q,pl,n):
 global ND
 ND+=1
 if ND>BU:raise A
 if q>=40:return 0
 cp,mv=gn(m,k,o,p)
 if not mv:return -9999+pl
 st=ev(m,k,o,p)
 if st>=b:return b
 if st>a:a=st
 if n<=0 or not cp:return a
 cp.sort(key=lambda v:(-len(v[1]),v[2]))
 for v in cp:
  w=-Q(*ap(m,k,o,p,v),-b,-a,0,pl+1,n-1)
  if w>a:a=w
  if a>=b:break
 return a
def S(m,k,o,p,d,a,b,q,pl):
 global ND
 ND+=1
 if ND>BU:raise A
 if q>=40:return 0
 y=(m,k,o,p,q)
 e=TT.get(y)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  elif e[1]==2:b=min(b,e[2])
  if a>=b:return e[2]
 cp,mv=gn(m,k,o,p)
 if not mv:return -9999+pl
 if d<=0:
  if not cp:return ev(m,k,o,p)
  return Q(m,k,o,p,a,b,q,pl,14)
 a0=a;bs=-10**9;bv=None
 mv.sort(key=lambda v:(e and v==e[3],len(v[1]),v[2]),reverse=True)
 for v in mv:
  w=-S(*ap(m,k,o,p,v),d-1,-b,-a,0 if len(v[1])else q+1,pl+1)
  if w>bs:bs=w;bv=v
  if bs>a:a=bs
  if a>=b:break
 if abs(bs)<9000:
  if len(TT)>250000:TT.clear()
  TT[y]=(d,0 if a0<bs<b else 1 if bs>=b else 2,bs,bv)
 return bs
def rt(m,k,o,p,q):
 cp,mv=gn(m,k,o,p)
 if not mv:return[]
 if len(mv)==1:return mv
 global ND
 ND=0
 od=mv
 for d in R(1,13):
  try:
   sc=[]
   for v in od:
    w=-S(*ap(m,k,o,p,v),d-1,-10**9,10**9,0 if len(v[1])else q+1,1)
    sc.append((w,v))
   sc.sort(key=lambda t:-t[0])
   od=[v for _,v in sc]
  except A:
   break
 return od
def nm(s):return chr(97+(((s&3)<<1)|(s>>2&1)))+str(s//4+1)
def main():
 w=os.environ['MAKEFUN_ENV_URL'][7:].split(':')
 h=H.HTTPConnection(w[0],int(w[1]),timeout=60)
 def ps(p,o):
  h.request('POST',p,json.dumps(o),{'Content-Type':'application/json'})
  r=h.getresponse();b=r.read()
  if r.status>=400:raise ValueError(b)
  return json.loads(b)
 while 1:
  g=ps('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   bd,sd,q=g['position'].split();q=int(q)
   L=[0,0,0,0]
   for i,ch in enumerate(bd):
    if ch!='.':L['bBwW'.index(ch)]|=1<<i
   bm,bk,wm,wk=L
   if sd=='b':m,k,o,pp,cl=bm,bk,wm,wk,0
   else:m,k,o,pp,cl=T(wm),T(wk),T(bm),T(bk),1
   ok=0;rs=0
   for v in rt(m,k,o,pp,q):
    s=''.join(nm(31-x if cl else x)for x in v[0])
    try:g=ps('/move',{'game':g['game'],'move':s});ok=1;break
    except ValueError:pass
    except Exception:
     rs+=1
     if rs>2:break
     try:g=ps('/game',{})
     except Exception:pass
     break
   if not ok:
    for s in g.get('legal_moves')or[]:
     try:g=ps('/move',{'game':g['game'],'move':s});ok=1;break
     except Exception:pass
   if not ok:g=ps('/resign',{'game':g['game']})
if __name__=='__main__':main()
