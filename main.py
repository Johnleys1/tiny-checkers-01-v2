import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("x")
def P(p,b):
 q=R.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})
 return json.load(R.urlopen(q))
a=0xfefefefefefefefe
h=0x7f7f7f7f7f7f7f7f
b=0xfcfcfcfcfcfcfcfc
g=0x3f3f3f3f3f3f3f3f
D=((9,h),(7,a),(-7,h),(-9,a))
J=((9,g),(7,b),(-7,g),(-9,b))
F=0xff<<56
G=0xff
N=0
B=10000
T={}
H={}
KL=[[0,0] for _ in range(64)]
class X(Exception):pass
def sh(x,s):return (x<<s if s>0 else x>>-s)&0xffffffffffffffff
def ms(m):return "".join(chr(97+i%8)+str(i//8+1) for i in m[4])
def ps(s):
 p=s.split();t=p[0];z=[0,0,0,0]
 for i,c in enumerate(t):
  r=i//4;f=(i%4)*2+r%2
  if c!=".":z["bBwW".index(c)]|=1<<(r*8+f)
 return z[0],z[1],z[2],z[3],p[1]=="w",int(p[2])
def AP(Bd,w,f,t,c):
 bm,bk,wm,wk=Bd
 if w:bm,bk,wm,wk=wm,wk,bm,bk
 wm&=~c;wk&=~c
 if f&bk:bk=bk&~f|t
 elif t&(F if w==0 else G):bm&=~f;bk|=t
 else:bm=bm&~f|t
 return (wm,wk,bm,bk) if w else (bm,bk,wm,wk)
def GN(Bd,w,co=0):
 bm,bk,wm,wk=Bd
 om,ok=(bm,bk) if w==0 else (wm,wk)
 FR=F if w==0 else G
 C=[]
 def cp(B2,bb,pa,tk,o):
  bm,bk,wm,wk=B2
  em,ek=(wm,wk) if w==0 else (bm,bk)
  oc=bm|bk|wm|wk
  kg=bb&(bk if w==0 else wk)
  ds=J if kg else (J[:2] if w==0 else J[2:])
  f=0
  for s,mk in ds:
   if not bb&mk:continue
   mi=sh(bb,s)
   if not mi&(em|ek):continue
   ln=sh(mi,s)
   if not ln or ln&oc:continue
   cr=(not kg) and ln&FR
   nb=AP(B2,w,bb,ln,mi)
   if cr:C.append((o,ln,tk|mi,1,pa+(ln.bit_length()-1,)));f=1
   elif cp(nb,ln,pa+(ln.bit_length()-1,),tk|mi,o):f=1
  if not f and tk:C.append((o,bb,tk,0,pa));f=1
  return f
 p=om|ok
 while p:
  bb=p&-p;p^=bb
  cp(Bd,bb,(bb.bit_length()-1,),0,bb)
 if C or co:return C,[]
 Q=[]
 oc=bm|bk|wm|wk
 p=om|ok
 while p:
  bb=p&-p;p^=bb
  kg=bb&ok
  ds=D if kg else (D[:2] if w==0 else D[2:])
  for s,mk in ds:
   if not bb&mk:continue
   ln=sh(bb,s)
   if not ln or ln&oc:continue
   cr=(not kg) and ln&FR
   Q.append((bb,ln,0,cr,(bb.bit_length()-1,ln.bit_length()-1)))
 return C,Q
def EV(Bd,w):
 bm,bk,wm,wk=Bd
 s=100*(bm.bit_count()-wm.bit_count())+200*(bk.bit_count()-wk.bit_count())
 s+=3*((bm&0x3c3c3c3c3c3c3c3c).bit_count()-(wm&0x3c3c3c3c3c3c3c3c).bit_count())
 s+=6*((bk&0x3c3c3c3c0000).bit_count()-(wk&0x3c3c3c3c0000).bit_count())
 for r in range(8):s+=r*(bm>>r*8&255).bit_count()-(7-r)*(wm>>r*8&255).bit_count()
 return s if w==0 else -s
def QS(Bd,w,a,be,pl,nc):
 global N
 N+=1
 if N>B:raise X
 if nc>=40:return 0
 st=EV(Bd,w)
 if st>=be:return be
 if st>a:a=st
 C,_=GN(Bd,w,1)
 for m in C:
  nb=AP(Bd,w,m[0],m[1],m[2])
  s=-QS(nb,1-w,-be,-a,pl+1,0)
  if s>a:a=s
  if a>=be:return be
 return a
def SR(Bd,w,d,a,be,pl,nc):
 global N
 N+=1
 if N>B:raise X
 if nc>=40:return 0
 k=Bd+(w,)
 e=T.get(k);tm=e[3] if e else None
 if e and e[0]>=d and (e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=a):return e[1]
 C,Q=GN(Bd,w)
 mv=C+Q
 if not mv:return -9999+pl
 if d<=0:return QS(Bd,w,a,be,pl,nc)
 def ok(m):
  k=(m[0],m[1])
  if m==tm:return 99999
  if m[2]:return 10000+100*m[2].bit_count()+(500 if m[3] else 0)
  return 5000 if k in KL[pl] else H.get(k,0)
 mv.sort(key=ok,reverse=True)
 a0=a;bst=-10**9;bmv=None
 for i,m in enumerate(mv):
  nb=AP(Bd,w,m[0],m[1],m[2]);nn=0 if m[2] else nc+1
  if i==0:s=-SR(nb,1-w,d-1,-be,-a,pl+1,nn)
  else:
   r=d-1-(1 if i>2 and d>2 and not m[2] else 0)
   s=-SR(nb,1-w,r,-a-1,-a,pl+1,nn)
   if a<s<be:s=-SR(nb,1-w,d-1,-be,-a,pl+1,nn)
  if s>bst:bst=s;bmv=m
  if s>a:a=s
  if a>=be:
   if not m[2]:
    KL[pl][1]=KL[pl][0];KL[pl][0]=(m[0],m[1])
    H[(m[0],m[1])]=H.get((m[0],m[1]),0)+d*d
   break
 T[k]=(d,bst,2 if bst<=a0 else 1 if bst>=be else 0,bmv)
 return bst
def RT(Bd,w,nc):
 global N
 C,Q=GN(Bd,w);mv=C+Q
 if len(mv)==1:return mv[0]
 bst=mv[0]
 for d in range(2,13):
  N=0
  try:SR(Bd,w,d,-10**9,10**9,0,nc)
  except X:break
  e=T.get(Bd+(w,))
  if e and e[3]:bst=e[3]
 return bst
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  Bd=ps(g["position"])
  m=RT(Bd[:4],Bd[4],Bd[5])
  s=ms(m)
  if s not in g["legal_moves"]:s=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":s})
