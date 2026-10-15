from pathlib import Path
from lamp import *
from letters import GL
from PIL import ImageDraw,ImageFont,ImageFilter,ImageChops
import sys
def loadfont(name,size):
 try:return ImageFont.truetype(name,size)
 except OSError:
  return ImageFont.truetype("DejaVuSans-Bold.ttf",round(size*.89))
mono=lambda n:loadfont('DejaVuSansMono-Bold.ttf',n)
grotesk=lambda n:loadfont('SpaceGrotesk_700Bold.ttf',n)
W,H=1280,448
def mix(c,d,t):
 t=max(0,min(1,t))
 return tuple(round(a+(b-a)*t) for a,b in zip(rgb(c),rgb(d)))
def bg():
 rng=Random(48);Y,X=np.mgrid[0:224,0:640]
 im=Image.new('RGB',(640,224))
 d=ImageDraw.Draw(im)
 def r(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),fill=rgb(c))
 def l(points,c,width=1):d.line(points,fill=rgb(c),width=width)
 def spot(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),fill=rgb(c))
 for y in range(224):
  c=mix('101526','3c7d8c',(y+4)/108) if y<110 else mix('527b89','db8372',(y-110)/32)
  r(0,y,640,1,c)
 # Skyline in the studio window
 for j in range(185):
  x,y=rng.randrange(640),rng.randrange(110)
  r(x,y,1,1,rng.choice(['639997','94b5a8','487989']))
 for j in range(3):
  x=-1
  while x<640:
   w=rng.randint(6+j*4,18+j*9);h=rng.randrange(9+j*3,52+j*3)
   if x>375 and x<578:h=int(h*.66)
   y=146-h
   c=rng.choice([['427488','446884'],['284662','224660'],['142a40','1c3345']][j])
   r(x,y,w,h,c);r(x,y,w,1,mix(c,'ff8d72',.23))
   if rng.random()<.45:
    r(x+2,y-3,w//2,4,c);r(x+3,y-11,1,11,c);r(x+3,y-11,1,1,'ff775f')
   for k in range(x+2,x+w-3,4):
    for a in range(y+3,146,4):
     if rng.random()>.67:r(k,a,rng.choice((1,2,3)),1,rng.choice(['507993','51768d','507993','85b3af','ffac6d']))
   x+=w+rng.randint(-1,4)
 for y,h,k in [(143,3,'0f2336'),(146,1,'558590'),(147,6,'0b1927'),(153,1,'558590')]:r(0,y,640,h,k)
 for x in (26,205,313,598):
  r(x,0,7,145,'0b1c2b');r(x+7,0,1,145,'345563');r(x,0,1,145,'44707b')
 for j in range(48):
  x=rng.randrange(640);y=rng.randrange(65,145)
  l([(x,y),(x+23,y-28)],'385067')
 # Perspective grid on the work surface
 for y in range(154,224):r(0,y,640,1,mix('233b4a','0b1325',(y-154)/55))
 for j in range(-14,10):
  x=449+j*27;l([(x,154),(x+round(j*31),224)],'365361')
 for y in [157,161,166,173,182,194,210,223]:r(0,y,640,1,'345061')
 for i in range(94):
  x,y=rng.randint(160,640),rng.randint(156,222)
  r(x,y,rng.randint(1,29),1,mix('1f3548','47606b',rng.random()*.55))
 # Small stack of field notebooks
 for j,(x,w,c) in enumerate([(54,91,'b4573b'),(49,88,'305068'),(56,84,'e28346')]):
  y=182-j*8;r(x,y,w,7,c);r(x+5,y+1,w-5,4,'b9a990');r(x+6,y+3,w-6,1,'726768')
 # soft atmospheric tint and wall shadow
 pix=np.array(im).astype(float)
 v=np.clip((X-209)/180,0,1);v=v*v*(3-2*v)
 pix=pix*(.12+.76*v[:,:,None])+np.array([11,16,27])*(1-v[:,:,None])
 pix+=np.exp(-((X-383)/85)**2-((Y-106)/80)**2)[:,:,None]*[4,21,18]
 pix+=np.exp(-((X-82)/190)**2-((Y-196)/38)**2)[:,:,None]*[32,9,0]
 pix*=1-(.28*((X-420)/420)**2+.30*((Y-110)/125)**2)[:,:,None]
 im=Image.fromarray(np.uint8(pix.clip(0,255))).resize((W,H),0);d=ImageDraw.Draw(im)
 # Technical drafting marks
 for x,y,dx,dy in [(24,24,1,1),(1255,24,-1,1),(1255,423,-1,-1),(24,423,1,-1)]:
  l([(x+16*dx,y),(x,y),(x,y+16*dy)],'799fa5',2)
 for i in range(31):
  x=45+i*40
  r(x,421,1,5 if i%5 else 9,'526670')
 for j in range(25):r(1243-(j%4==0)*6,70+12*j,5+(j%4==0)*6,1,'47737b')
 for i in range(3):
  x=66+15*i
  d.polygon([(x,92),(x+7,76),(x+15,76),(x+8,92)],fill=['#ff683b','#ff9751','#ffc87d'][i])
 d.text((124,84),'COMPUTER VISION',font=mono(23),anchor='lm',fill='#bce7e1')
 # pixel lettering
 for dx,dy,col in [(3,6,'7d392b'),(0,0,'fff6dc')]:
  x=65+dx
  for k in 'SOPHAT ODOM':
   for j,row in enumerate(GL[k].split('/')):
    for i,b in enumerate(row):
     if b=='1':r(x+i*7,121+dy+j*7,7,7,col)
   x+=(len(row)+1)*7
 d.text((66,212),'Concept   /   Voice-controlled desk lamp',font=grotesk(27),anchor='lm',fill='#b9d0d2')
 return im
def overlay(im,t):
 d=ImageDraw.Draw(im)
 n=0 if t<33 or t>=205 else 1 if t<100 else 2
 # The request stays visible throughout the scan and motor movement.
 k='“Move the light to my notes.”'
 fs=36
 while grotesk(fs).getlength(k)>487:fs-=1
 d.rounded_rectangle([65,255,598,319],radius=12,fill='#0b1825',outline='#496774',width=2)
 d.text((118,286),k,font=grotesk(fs),fill='#fff3d5',anchor='lm')
 for i in range(7):
  h=round(3+abs(sin(i*1.98+t*.26))*(5+10*sin(i*pi/6)**2)) if t<=45 else [4,9,6,13,8,5,3][i]
  d.line((80+i*5,286-h,80+i*5,286+h),width=3,fill='#ffad66')
 for j,k in enumerate(['DETECT','MAP IN 3D','AIM LIGHT']):
  x=[66,226,426][j];w=[132,172,172][j]
  bg=['#ff9863','#72e9de','#ffc57b'][j]
  d.rounded_rectangle((x,343,x+w,381),4,fill=bg if n==j else '#0c1825',outline=bg if n==j else '#49616b',width=2)
  d.text((x+w/2,362),k,font=mono(22),fill='#0d1b2a' if n==j else '#a2bac0',anchor='mm')
  if j!=2:
   d.line((x+w+5,362,x+w+22,362),fill='#90aab7',width=2)
   d.line(((x+w+17,357),(x+w+22,362),(x+w+17,367)),fill='#90aab7',width=2)
def illum(im,beam,spot,power,angle):
 a=np.asarray(im).astype(float)
 x,y=beam;m,n=spot
 Y,X=np.mgrid[:448,:740]
 t=np.clip((Y-y)/(n-y),0,1)
 width=65+70*angle
 rad=45+(width-45)*t
 off=np.abs(X-(x+(m-x)*t))/rad
 cone=np.maximum(0,1-off**4)*np.clip((Y-y+7+(X-x)*(.48-.34*angle))/13,0,1)*np.clip((n-Y+20)/30,0,1)
 pool=np.exp(-((X-m)/width)**2-((Y-n)/(25+17*angle))**2)
 core=np.exp(-((X-m)/(.72*width))**4-((Y-n)/14)**2)
 hot=np.exp(-((X-x)/55)**2-((Y-y)/21)**2)
 a+=np.clip(X/75,0,1)[:,:,None]*power*(cone*(.43-.18*t)+pool*.65+core*.44+hot*.74)[:,:,None]*[255,179,68]
 return Image.fromarray(np.uint8(a.clip(0,255)))
def frame(t,base,data):
 art,wire,box,note,beam,book,bp,power,orbit,spot,angle=data
 bg=base.copy()
 im=bg.crop((540,0,1280,448))
 sh=Image.new('L',im.size);pen=ImageDraw.Draw(sh)
 for (x,y),w,h in [(bp,81,22),(book,133,28)]:
  pen.ellipse((x-w,y-h+9,x+w,y+h+4),fill=172)
 im.paste('#020713',(0,0,740,448),sh.filter(ImageFilter.GaussianBlur(10)))
 if power:im=illum(im,beam,spot,power,angle)
 if t>=32 and t<99:
  f=ease((t-32)/23)*(1-ease((t-78)/21))
  extent=int(f*680)-6
  a=wire.crop((0,0,max(extent,0),448))
  if extent>0:art.paste(a,(0,0))
  mask=wire.getchannel('A').filter(ImageFilter.GaussianBlur(8)).point(lambda x:int(x*.37*f))
  im.paste('#33deee',(0,0,740,448),mask)
  # circular base rings and a gradated scan line
  d=ImageDraw.Draw(im)
  x,y=bp
  for i in (0,1):
   w=93+i*11;h=(32+15*orbit)+i*6
   for j in (0,120,240):
    d.arc((x-w,y-h,x+w,y+h),j+3*t,j+3*t+98,fill=mix('273e4a','54cec7',f),width=2)
  if 48<extent<636:
   for i in range(-12,13):d.line((extent+i,28,extent+i,402),fill=mix(im.getpixel((extent+i,112)),'56efeb',.44*(1-abs(i)/13)))
 im.paste(art,(0,0),art)
 d=ImageDraw.Draw(im)
 if 32<t<99 and 48<extent<636:
  d.line((extent,28,extent,402),fill='#c1ffeb',width=2)
  for yy in [28,402]:d.line((extent-6,yy,extent+6,yy),fill='#85fff4',width=4)
 def bbox(b,label,c,coord):
  x,y,x1,y1=b
  if label!='DESK LAMP':x+=31
  x-=9;y-=9;x1+=9;y1+=9
  for X,i in [(x,1),(x1,-1)]:
   for Y,j in [(y,1),(y1,-1)]:
    d.line([(X+19*i,Y),(X,Y),(X,Y+17*j)],fill=c,width=3)
  f=mono(20);w=int(f.getlength(label))+21
  u,v=coord
  d.rectangle((u,v,u+w,v+28),fill=c)
  d.text((u+w/2,v+14),label,anchor='mm',fill='#101f2b',font=f)
 if t<33:
  bbox(box,'DESK LAMP','#ffb56d',(box[0]+4,box[1]-40))
  bbox(note,'NOTEBOOK','#90e9de',(note[0]+22,note[1]-43))
 if 100<=t<129:
  bbox(note,'MY NOTES','#ffbb6b',(note[0]+22,note[1]-43))
 bg.paste(im,(540,0));overlay(bg,t)
 return bg
def run(sample):
 base=bg()
 ts=[0,66,110,131,166] if sample else list(range(T))
 frames=[]
 for t in ts:
  data=scene(t);a=frame(t,base,data)
  for box in data[2:4]:
   assert box[0]>0 and box[1]>0 and box[2]<740 and box[3]<445, (t,box)
  if sample:a.save('frame-%d.png'%t)
  frames.append(a)
 if sample:return
 pics=[0,12,36,48,53,65,74,87,107,118,124,130,135,140,150,164,170]
 ref=Image.new('RGB',(1280,448*len(pics)))
 for j,i in enumerate(pics):ref.paste(frames[i],(0,j*448))
 pal=ref.quantize(256)
 out=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
 out[0].save('workbench.gif',save_all=True,append_images=out[1:],loop=0,duration=60,disposal=1,optimize=True)
 frames[166].save('workbench.png')
if __name__=='__main__':run('--test' in sys.argv)
