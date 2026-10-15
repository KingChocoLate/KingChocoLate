from math import cos,sin,pi,sqrt
import ctypes as ct
import numpy as np
from pathlib import Path
from PIL import Image
from functools import lru_cache
from random import Random
lib=ct.CDLL(str(Path(__file__).absolute().parent/'render.so'))
FN=lib.render
FN.argtypes=[ct.c_int]*3+[ct.c_void_p]*4
FN.restype=None
W,H=740,448
@lru_cache(None)
def rgb(c):
 return tuple(bytes.fromhex(c)) if isinstance(c,str) else c
def tint(c,t):
 return tuple(round(max(0,min(255,x*t+(1-t)*j))) for j,x in zip((23,13,50),rgb(c)))
class Geo:
 def __init__(s):
  s.v=[];s.col=[];s.parts=[];s.part=0;s.light=[]
 def face(s,verts,c,a=1,glow=None):
  s.v.append(verts);s.col.append(tint(c,a));s.parts.append(s.part);s.light.append(rgb(glow) if glow else (0,0,0))
 def rings(s,rings,c,cap=True,glow=None):
  for ii,(ra,rb) in enumerate(zip(rings,rings[1:])):
   for j in range(len(ra)):
    a,b,d,e=ra[j-1],ra[j],rb[j],rb[j-1]
    dx,dy=b[0]-a[0],b[1]-a[1];r=max(.0001,sqrt(dx*dx+dy*dy))
    k=.78+.24*(-dy*.84+dx*.51)/r
    if d[2]==a[2]:k=1.
    s.face((a,b,d,e),c,k,glow)
  if cap:
   ring=rings[-1]
   if len(ring)==4:s.face(ring,c,1.17,glow)
   else:
    o=tuple(sum(x)/len(ring) for x in zip(*ring))
    for j in range(len(ring)):s.face((ring[j-1],ring[j],o,o),c,1.12,glow)
 def box(s,x,y,z,l,w,h,c,top=None,glow=None):
  sizes=[(l,w,z),(*(top if top else (l,w)),z+h)]
  s.rings([[(x+u/2*dx,y+v/2*dy,zz)for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]for dx,dy,zz in sizes],c,glow=glow)
 def lathe(s,x,y,z,profile,c,n=12,glow=None):
  angles=[j*2*pi/n for j in range(n)]
  s.rings([[(x+r*cos(a),y+r*sin(a),z+t) for a in angles]for r,t in profile],c,glow=glow)
 def finish(s):
  s.v=np.array(s.v,'f');s.col=np.array(s.col,'f');s.parts=np.array(s.parts);s.light=np.array(s.light,'f')
  return s
def draw(v,c,yaw,pitch,scale,ybase,xbase=153,persp=1300):
 xx,yy,zz=v[:,:,0],v[:,:,1],v[:,:,2]
 k=xx*sin(yaw)-yy*cos(yaw)
 depth=k*cos(pitch)+zz*sin(pitch)
 f=2*scale*persp/(persp-depth)
 p=np.stack((2*xbase+(xx*cos(yaw)+yy*sin(yaw))*f, 2*ybase+(k*sin(pitch)-zz*cos(pitch))*f,depth),-1).astype('f',order='C')
 colors=np.ascontiguousarray(c.clip(0,255),dtype=np.uint8)
 solid=np.zeros((H,W,4),'B');wire=np.zeros_like(solid)
 FN(W,H,len(v),p.ctypes.data,colors.ctypes.data,solid.ctypes.data,wire.ctypes.data)
 return Image.fromarray(solid),Image.fromarray(wire)
def ease(t):
 t=min(max(0,t),1);return t*t*(3-2*t)
