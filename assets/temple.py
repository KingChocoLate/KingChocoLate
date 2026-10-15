"""A procedural, Angkor-inspired temple. No photographs or measured scan data.

Run python temple.py with numpy, scipy and pillow installed. The generator
uses DM Sans and DM Mono when available, otherwise it uses common system fonts.
Use --still for a PNG preview. The rendered GIF needs no external services.
"""
from pathlib import Path
import sys
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 1200, 334
rng = np.random.default_rng(240)
pi = np.pi
cloud = []


def points(x, y, z, strength=1., gold=0.):
    cloud.append(np.stack(np.broadcast_arrays(x, y, z, strength, gold), axis=-1).reshape(-1, 5))


def box(x, y, z, w, d, h, strength=.5, gold=0., step=1.8):
    # Horizontal traces over the four facades.
    for side in (-1, 1):
        for cross, width, depth in [(False, w, d), (True, d, w)]:
            u = np.linspace(-width/2, width/2, max(2, int(width / step)))[:, None]
            v = side * depth / 2
            t = np.linspace(0, h, max(2, int(h / step)+1))
            points(x+(v if cross else u), y+(u if cross else v), z+t,
                   strength*(.7 if cross else 1.), gold)


def tower(x, y, z, scale):
    # A cruciform base and a sequence of fluted, tapering tiers.
    def block(base, w, d, h, light=.5, gold=0.):
        box(x, y, z+base*scale, scale*w, scale*d, scale*h, light, gold)
    for j in range(3):
        block(j*5, 75-j*5, 75-j*5, 2, .62)
    for j in [-1, 1]:
        for k in [-1, 1]:
            box(x+scale*j*21, y+scale*k*21, z+scale*11, 11*scale, 11*scale, 34*scale, .38)
    block(11, 50, 38, 35, .27)
    block(12, 28, 64, 30, .42)
    for j in range(15):
        block(41+j, 34-2*j, 67-j*1.1, .35, .48, .18)
    for j in (-1, 1):
        box(x+scale*9*j, y-32.5*scale, z+11*scale, 2*scale, 2*scale, 28*scale, .9, .96)
    for i in range(4):
        block(47+i*3, 56+i*2, 54+i*2, 1., .72, .2)
    for i, (base, r, tall) in enumerate([(57,31,24),(81,28,21),(102,24,18),
                                       (120,20,16),(136,16,13),(149,12,12),(161,8,10),(171,4,12)]):
        n = max(10,int(r*scale*3.7))
        a = np.linspace(0,2*pi,n,endpoint=False)[:,None]
        t = np.linspace(0,1,max(5,int(tall*scale/1.4)))
        rib = (.5+.5*np.cos(12*a))**3
        crown = (.5+.5*np.cos(8*a))**7
        radius = r * (1-.23*t+.135*rib+.07*np.cos(4*a)+.12*np.exp(-((t-.15)/.09)**2))
        if i==7:
            radius *= (1-t)
        height = base+t*tall + (crown*t**3*9 if i<6 else 0)
        points(x+scale*radius*np.cos(a), y+scale*radius*np.sin(a), z+scale*height,
               .32+.55*rib+.34*(t<.22)+.35*crown, np.clip((i-2)/5+.8*crown+.37*(t<.15),0,1))
        # Small corner pinnacles rise above each main cornice.
        if i<6:
            for angle in np.arange(8)*pi/4:
                u = np.linspace(0,1,14)
                rad = r*(1.19-.15*u)*scale
                points(x+rad*np.cos(angle), y+rad*np.sin(angle), z+scale*(base+u*tall*1.25),.69,.8)


def geometry():
    for j in range(5):
        box(0,0,j*3,392-6*j,164-5*j,1,.37)
    for x in range(-174,175,8):
        box(x,-65,14,2.3,3,19,.35)
    for j in range(10):
        box(0,0,34+j*1.3,364-j*1.5,140-j*2,.2,.28+.22*(j%3==0))
    for x in (-163,163):
        tower(x,-57,11,.29)
    for x in (-87,87):
        tower(x,58,46,.65)
        tower(x,-46,36,.74)
    tower(0,12,47,1.04)
    for j in range(20):
        box(0,-119+j*4,2.3*j,52-j*.7,4,1,.54,.11)
        for side in (-1,1):
            box(side*(26-j*.35),-119+j*4,2.3*j,2,4,5,.6,.84)
    data = np.concatenate(cloud)
    data[:,:3] += rng.normal(0,.18,data[:,:3].shape)
    data[:,3] *= rng.uniform(.42,1.16,len(data))
    return data.T


def font(name, size, fallback):
    for loc in [name+'.ttf', fallback+'.ttf','DejaVuSans.ttf']:
        try:
            return ImageFont.truetype(loc, size)
        except OSError:
            continue
    return ImageFont.load_default()


def lettering():
    # Rasterize the unchanged type once, independently of the moving points.
    s = 3
    art = Image.new('RGB',(W*s,H*s),'#07191f')
    draw = ImageDraw.Draw(art)
    def label(x, y, message, family, size, color, tracking=0):
        fallback='DejaVuSans-Bold' if 'Bold' in family else 'DejaVuSans'
        f = font(family,size*s,fallback)
        for c in message:
            draw.text((round(x*s), y*s), c, fill=color, font=f, anchor='ls')
            x += f.getlength(c)/s+tracking
    label(65,191,'Sophat Odom','DMSans_700Bold',79,'#f5f5e9',-3.1)
    label(69,242,'Phnom Penh, Cambodia','DMSans_400Regular',27,'#a4c4c3',.12)
    label(113,101,'COMPUTER VISION','DMMono_400Regular',20,'#64e5cc',2.65)
    # An aperture made of six vanes.
    for k in range(6):
        a=k*pi/3
        def vertex(r,delta):
            return (s*(83+r*np.cos(a+delta)),s*(94+r*np.sin(a+delta)))
        draw.polygon([vertex(15,0),vertex(15,.94),vertex(6,1.58),vertex(6,.50)],
                     fill='#ffbf69' if k==4 else '#64e5cc')
    return np.array(art.resize((W,H),Image.Resampling.LANCZOS)).astype(float)


X,Y,Z,L,G = geometry()
BASE = lettering()
yy,xx = np.mgrid[:H,:W]
halo = np.exp(-((xx-907)/242)**2-((yy-155)/179)**2)
BASE += halo[:,:,None]*[0,17,19]
for _ in range(380):
    x,y = rng.integers(534,1192),rng.integers(12,278)
    BASE[y,x] += np.array([68,130,118])*rng.uniform(.13,.77)
for x in [651,1153]:
    for y in [34,275]:
        BASE[y,x-5:x+6] = BASE[y-5:y+6,x] = [52,101,101]

def render(phase):
    # Rotate about the vertical axis, then use a pinhole camera above the horizon.
    yaw=.31*np.sin(phase+.48)
    pitch=.105+.041*np.sin(phase)
    u=X*np.cos(yaw)-Y*np.sin(yaw)
    v=Y*np.cos(yaw)+X*np.sin(yaw)
    z=Z-110
    depth=v*np.cos(pitch)-z*np.sin(pitch)
    f=.988*900/(900+depth)
    xp=905+u*f
    yp=155-(z*np.cos(pitch)+v*np.sin(pitch))*f
    wave = np.exp(-((Z-(115+144*np.sin(phase-.98)))/12)**2)
    exposure = (.63+.61*wave)*L*np.exp(-depth/179)
    warm = G*.94
    # Splat each point bilinearly into one of two emission channels.
    buf = np.zeros((H,570,2),dtype=np.float32)
    ix,iy = np.floor(xp).astype(int),np.floor(yp).astype(int)
    for i in [0,1]:
        for j in [0,1]:
            value = exposure*(1-np.abs(xp-ix-i))*(1-np.abs(yp-iy-j))
            indices = (iy+j)*570+(ix+i-630)
            for layer,weight in enumerate([1-warm, warm]):
                buf[:,:,layer] += np.bincount(indices,value*weight,minlength=H*570).reshape(H,570)
    # Low-amplitude ripples in the reflected points below the temple.
    ripples = np.arange(H-290)
    for i in ripples:
        buf[290+i] += np.roll(buf[289-i],int(4*np.sin(i*.41+phase)+2*np.sin(i*14)),axis=0)*(.37*(1-i/44))
    light = buf+gaussian_filter(buf,(1.1,1.1,0))*.62+gaussian_filter(buf,(5,5,0))*.29
    rgb = light[:,:,0,None]*[.31,1.45,1.34]+light[:,:,1,None]*[2.1,.98,.29]
    out=BASE.copy()
    out[:,630:] += (255-out[:,630:])*(1-np.exp(-rgb))
    return Image.fromarray(out.clip(0,255).astype('uint8'))


if __name__ == '__main__':
    first=render(0)
    first.save(HERE/'temple.png')
    if '--still' not in sys.argv:
        palette=first.quantize(64)
        # Reserve the small brass accents even when teal dominates the histogram.
        colors=palette.getpalette()[:192]
        for color in [(255,191,105),(229,165,104),(255,220,165),(172,116,65),
                      (223,135,53),(253,206,123),(189,152,87),(138,105,70)]:
            colors.extend(color)
        palette.putpalette(colors)
        frames=[render(t).quantize(palette=palette,dither=Image.Dither.NONE)
                for t in np.linspace(0,2*pi,84,endpoint=False)]
        frames[0].save(HERE/'temple.gif',save_all=True,append_images=frames[1:],
                       loop=0,duration=90,disposal=1,optimize=False)
