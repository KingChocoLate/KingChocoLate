from geo import *
T=224
def norm(v):return v/np.linalg.norm(v)
def scene(t):
 g=Geo()
 V=lambda *k:np.array(k,dtype=float)
 def tube(p,q,r,c,N=10,r2=None):
  u=norm(q-p);v=norm(np.cross(u,V(0,1,0) if abs(u[1])<.95 else V(1,0,0)))
  w=np.cross(u,v);pos=[]
  for j in range(N):
   a=2*pi*j/N
   pos.append(cos(a)*v+sin(a)*w)
  R=r if r2 is None else r2
  for j in range(N):
   k=pos[j-1];l=pos[j]
   g.face((p+r*k,p+r*l,q+R*l,q+R*k),c,.69+.42*np.dot((k+l)/2,V(-.7,-.48,.78)))
   g.face((p,p+r*k,p+r*l,p),c,.85)
   g.face((q,q+R*k,q+R*l,q),c,1.02)
 def bar(p,q,b,d,c):
  v=norm(q-p);n=np.cross(v,V(0,1,0));f=V(0,b/2,0);h=n*d/2
  corners=[-f-h,f-h,f+h,-f+h]
  for j in range(4):
   a=corners[j-1];m=corners[j]
   g.face((p+a,p+m,q+m,q+a),c,.78+.35*np.dot(norm(a+m),V(-.74,-.58,.76)))
  g.face([p+i for i in corners],c);g.face([q+i for i in corners],c)
 a=ease((t-109)/40)*(1-ease((t-192)/31))
 light=1-ease((t-32)/12)*(1-ease((t-91)/11))
 orbit=ease((t-54)/21)*(1-ease((t-75)/22))
 yaw=-.23+.83*orbit
 pitch=.338+.19*orbit
 sc=1.025-.070*orbit
 base=V(72,0,0)
 gold='fc9145';red='dd5525';metal='94b5b6';blue='245468';dark='152639';ice='b4dbd1'
 for z,r,h,k in [(0,33,2,dark),(2,32,1.4,metal),(3.4,32,3,red),(6.4,31,1.7,gold),(8,16,2,blue),(10,10,6,metal)]:
  g.lathe(72,0,z,[(r,0),(r-.9,h)],k,32)
 for j in range(8):
  g.box(55+j*2.6,-18,8,1.2,3,.7,'affff2' if j<3 else '71302b')
 A=base+V(0,0,16)
 B=A+V(76*sin(.50-.58*a),0,76*cos(.50-.58*a))
 C=B+V(-102*cos(.495-.265*a),0,102*sin(.495-.265*a))
 for i,(p,q) in enumerate([(A,B),(B,C)]):
  D=norm(q-p);n=np.cross(D,V(0,1,0))
  for y in [-5,5]:
   r=V(0,y,0)
   for sign in [-1,1]:
    m=r+sign*n*4.1
    bar(p+m,q+m,3,3.8,gold if sign==1 else '6896a0')
    bar(p+m+V(0,-1.6,0),q+m+V(0,-1.6,0),.4,.7,ice if sign==-1 else 'ffcc79')
  for h in [7,12,np.linalg.norm(q-p)-9]:
   bar(p+D*h-n*5,p+D*h+n*5,11,2.2,blue)
  # Counterbalance spring on the back of the strut
  for j in range(13):
   r=p+(18+2*j)*D+V(0,-5,0)
   tube(r,r+1.1*D,2.65,metal,7)
  tube(p+10*D+V(0,-5,0),q-10*D+V(0,-5,0),1.3,dark)
  # Cable routed along the arm
  last=p
  for j in range(1,12):
   z=j/11;here=p+(q-p)*z+V(0,1,-11*sin(pi*z))
   tube(last,here,.98,'0e1b2d',6);last=here
 for p in [A,B,C]:
  for y,w,r,k in [(-8,16,8.1,dark),(-8.8,1,7.5,metal),(-9.5,1,6.3,red),(-10,1,4.4,'fdab52'),(-10.3,1,2.7,dark),(-10.6,1,1.3,ice)]:
   tube(p+V(0,y,0),p+V(0,y+w,0),r,k,18)
 # Long machined shade with bright diffuser and black slatted heat sink
 v=-.47*(1-a)-.14*a
 L=V(-cos(v),0,sin(v));down=V(-sin(v),0,-cos(v))
 origin=C+L*7
 def head(x,z):return origin+L*x+down*z
 bar(head(1,0),head(14,0),13,8,metal)
 bar(head(9,0),head(67,0),31,11,red)
 bar(head(11,-4),head(65,-4),30,5,gold)
 bar(head(9,5),head(67,5),33,3.5,dark)
 bar(head(8,6),head(68,6),34,1.5,'85abb0')
 bar(head(10,7.5),head(66,7.5),30,2,'ffefa2' if light>.2 else 'a4ccca')
 for k in range(8):
  bar(head(15+k*3,-7),head(16.4+k*3,-7),25,1.3,'653733')
 for k in [12,63]:
  tube(head(k,1)+V(0,-16,0),head(k,1)+V(0,-15,0),1.1,'ffcc8a',8)
 bar(head(43,0)+V(0,-15.7,0),head(59,0)+V(0,-15.7,0),.8,1.15,'ffcf8b')
 beam=head(38,8.5)
 # Notebook with a perspective sketch, pen and copper binding
 split=len(g.v)
 X=-64;Y=-5
 # Intersect the shade axis with the page plane. The spot starts to the
 # right of the notebook. Light reaches each line as the lamp pivots.
 hit=beam+down*((7-beam[2])/down[2])
 def strength(x):
  return light*min(1.,1.26*np.exp(-((x-hit[0])/(39.+19*a))**2))
 exposure=strength(X)
 def color(c1,c2):
  return tuple(round(i+(j-i)*exposure)for i,j in zip(rgb(c1),rgb(c2)))
 paper=color('66798a','fff4bd');ink=color('243449','624321')
 def book(x,y,z,w,h,d,col):g.box(X+x,Y+y,z,w,h,d,col)
 book(0,0,0,107,72,2.2,'182236')
 book(0,0,2,106,71,1.1,'e5753f')
 for sign in [-1,1]:
  book(26*sign,0,3,50,68,3.3,color('727580','e0ae74'))
  for col in range(10 if light>.99 else 1):
   cx=26*sign+(-22.5+col*5 if light>.99 else 0)
   exposure=strength(X+cx)
   book(cx,0,6.3,5.04 if light>.99 else 50,68,.65,color('617688','fff4bd'))
  for j in range(2):
   book(26*sign,-34,3.7+1.2*j,50,.4,.3,paper)
 exposure=strength(X)
 for i in range(11):
  book(0,-29+i*5.8,7.1,7,1.25,1.4,'603b34')
  book(0,-29+i*5.8,8.5,4,.9,.2,'ffc67a')
 for j,w in enumerate([22,37,32,38,28,0,26,32,37,22]):
  if w:book(8+w/2,26-5*j,7,w,.9 if j else 2, .18,ink)
 for x,y in [(-27,2)]:
  pts=[V(X+x+p,Y+y+q,7.15)for p,q in [(-15,6),(2,17),(16,8),(0,-2),(-15,-10),(0,-18),(16,-9)]]
  for m,k in [(0,1),(1,2),(2,3),(3,0),(0,4),(3,5),(2,6),(4,5),(5,6)]:tube(pts[m],pts[k],.68,ink,5)
 pp=V(X-61,Y-26,1.3);D=V(-.14,1,0)
 tube(pp,pp+55*D,1.55,gold);tube(pp,pp-6*D,1.55,'f5cb92',7,.12)
 tube(pp+51*D,pp+54*D,1.65,metal)
 g.finish()
 def proj(p):
  x,y,z=p
  k=x*sin(yaw)-y*cos(yaw)
  f=2*sc*1250/(1250-k*cos(pitch)-z*sin(pitch))
  return np.array([368+(x*cos(yaw)+y*sin(yaw))*f,334+(k*sin(pitch)-z*cos(pitch))*f])
 def render(i,j):return draw(g.v[i:j],g.col[i:j],yaw,pitch,sc,167,184,1250)
 lamp,lw=render(0,split);note,nw=render(split,None)
 solid=Image.alpha_composite(note,lamp);wire=Image.alpha_composite(nw,lw)
 return solid,wire,lamp.getbbox(),note.getbbox(),proj(beam),proj(V(X,Y,5)),proj(base),light,orbit,proj(hit),a
