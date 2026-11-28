#!/usr/bin/env python3
"""The name repair: a silent character animation. Python + matplotlib generates SVGs."""
from pathlib import Path
import math, os
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path as MPath

ROOT=Path(__file__).resolve().parent
D=16; W=830; H=173; FLOOR=132
N=321; TIMES=[D*i/(N-1) for i in range(N)]
PALETTES={'light':('#24292f','#656d76','#ffffff'),'dark':('#e6edf3','#8b949e','#0d1117')}

def font_path(text,size,x,y,heavy=False):
    default='/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf' if heavy else '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
    filename=os.getenv('TITLE_FONT' if heavy else 'BODY_FONT',default)
    p=FontProperties(fname=filename) if Path(filename).exists() else FontProperties(family='DejaVu Sans',weight='semibold' if heavy else 'normal')
    a=TextPath((0,0),text,size=size,prop=p)
    cmds=[]
    for vs,c in a.iter_segments(curves=True,simplify=False):
        if c==MPath.CLOSEPOLY: cmds.append('Z');continue
        pts=' '.join(f'{x+vs[i]:.2f} {y-vs[i+1]:.2f}' for i in range(0,len(vs),2))
        cmds.append({1:'M',2:'L',3:'Q',4:'C'}[c]+pts)
    return ' '.join(cmds),x+a.get_extents().xmax
from matplotlib.textpath import TextToPath
TITLE_TEXT="Hi, I'm Indresh"
SUBTITLE='Exploring the space between code and cognition.'
FONT=os.getenv('TITLE_FONT','/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf')
FP=FontProperties(fname=FONT,size=43) if Path(FONT).exists() else FontProperties(family='DejaVu Sans',weight='semibold',size=43)
def advance(text):return TextToPath().get_text_width_height_descent(text,FP,False)[0]
BASE=68
# Separate outlines allow each letter to be physically manipulated.
GLYPHS=[]
for i,c in enumerate(TITLE_TEXT):
    if c==' ':continue
    x=20+advance(TITLE_TEXT[:i+1])-advance(c)
    outline,right=font_path(c,43,x,BASE,True)
    GLYPHS.append((i,c,outline,(x+right)/2,BASE-14))
G={c:(x,y) for i,c,p,x,y in GLYPHS if i>=8}
DOT=20+advance(TITLE_TEXT)+5
SUB,_=font_path(SUBTITLE,15,20,157)
def mix(a,b,u):return a+(b-a)*u

def track(t,keys,smooth=False):
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if t<=b:
            u=max(0,min(1,(t-a)/(b-a)))
            if smooth:u=u*u*(3-2*u)
            if isinstance(x,tuple):return tuple(mix(v,w,u) for v,w in zip(x,y))
            return mix(x,y,u)
    return keys[-1][1]

def smooth(t,keys):return track(t,keys,True)

def transform_letter(c,t):
    # The h is crooked, the r/e have swapped places, and the d is upside down.
    if c=='h':return smooth(t,[(0,(9,14,24)),(2.65,(9,14,24)),(3.7,(0,0,0)),(D,(0,0,0))])
    if c=='d':return smooth(t,[(0,(0,0,180)),(7.15,(0,0,180)),(8.35,(0,0,0)),(D,(0,0,0))])
    if c=='r':
        dx=G['e'][0]-G['r'][0]
        return smooth(t,[(0,(dx,0,0)),(4.75,(dx,0,0)),(5.28,(dx,-22,-8)),(5.95,(0,-22,5)),(6.45,(0,0,0)),(D,(0,0,0))])
    if c=='e':
        dx=G['r'][0]-G['e'][0]
        return smooth(t,[(0,(dx,0,0)),(5.28,(dx,0,0)),(5.95,(0,0,0)),(D,(0,0,0))])
    return (0,0,0)

def ball(t):
    return smooth(t,[(0,(DOT+72,128,3.8)),(9.6,(DOT+72,128,3.8)),(10.0,(DOT+70,113,3.8)),(10.9,(DOT+18,102,3.8)),(11.15,(DOT+12,76,3.8)),(11.5,(DOT,64,3.8)),(D,(DOT,64,3.8))])

# Each action has a distinct walking, reaching, holding or recovery pose.
def pose(t):
    hx,rx,dx=G['h'][0],G['r'][0],G['d'][0]
    x=track(t,[(0,850),(.35,850),(2.25,hx+39),(3.9,hx+34),(4.65,rx+21),(6.55,rx+21),(7.1,dx+24),(8.5,dx+24),(9.55,DOT+82),(10,DOT+82),(10.9,DOT+33),(11.5,DOT+30),(12.1,DOT+44),(14.6,DOT+44),(15.65,850),(D,850)])
    walk=any(a<t<b for a,b in [(.35,2.25),(3.9,4.65),(6.55,7.1),(8.5,9.55),(10,10.9),(11.5,12.1),(14.6,15.65)])
    direction=1 if 8.5<t<9.6 or 11.5<t<12.1 or t>14.6 else -1
    front=12.1<=t<=14.6
    phase=t*math.tau*2.7
    gait=math.sin(phase) if walk else 0
    bow=smooth(t,[(0,0),(12.4,0),(12.95,1),(13.65,1),(14.2,0),(D,0)])
    crouch=smooth(t,[(0,0),(9.55,0),(9.82,11),(10.1,0),(D,0)])
    reach=smooth(t,[(0,0),(2.25,0),(2.65,1),(3.7,1),(3.9,0),(4.65,0),(4.75,1),(6.45,1),(6.55,0),(7.1,0),(7.15,1),(8.35,1),(8.5,0),(10.9,0),(11.1,1),(11.5,1),(11.7,0),(D,0)])
    hip=(x,FLOOR-21+crouch-abs(gait)*1.5)
    # Bow is a visible hinge at the waist, with feet planted and head lowered.
    shoulder=(x+(-21*bow if front else direction*(3+4*reach)),hip[1]-25+10*bow)
    head=(shoulder[0]-7*bow+(0 if front else direction),shoulder[1]-11+6*bow)
    feet=[];knees=[];elbows=[];hands=[]
    for i in (0,1):
        sign=1 if i==0 else -1
        fx=x+sign*(7+gait*8);fy=FLOOR-max(0,sign*gait)*7
        feet.append((fx,fy));knees.append(((hip[0]+fx)/2+direction*(2 if walk else 0),(hip[1]+fy)/2))
        rest=(shoulder[0]+sign*(10+gait*7),shoulder[1]+16)
        target=None; blend=0
        if 2.25<t<3.9:
            tx,ty,a=transform_letter('h',t);target=(hx+tx+9+sign*2,G['h'][1]+ty+9+sign*3);blend=reach
        elif 4.65<t<6.55:
            tx,ty,a=transform_letter('r' if i==0 else 'e',t);gx,gy=G['r' if i==0 else 'e'];target=(gx+tx+4,gy+ty+6);blend=reach
        elif 7.1<t<8.5:
            tx,ty,a=transform_letter('d',t);angle=math.radians(a+sign*65);target=(dx+math.cos(angle)*10,G['d'][1]+math.sin(angle)*12);blend=reach
        elif 9.55<t<11.7:
            bx,by,r=ball(t);target=(bx+sign*3,by+2);blend=smooth(t,[(9.55,0),(9.82,1),(11.5,1),(11.7,0)])
        if front:
            # Open arms on arrival; hold one hand near the chest during the bow.
            opening=smooth(t,[(12.1,0),(12.35,1),(12.95,.35),(13.65,.35),(14.2,1),(14.6,0)])
            rest=(shoulder[0]+sign*(10+17*opening),shoulder[1]+16-17*opening)
            if i==0:rest=(mix(rest[0],shoulder[0]+4,bow),mix(rest[1],shoulder[1]+10,bow))
        hand=tuple(mix(a,b,blend) for a,b in zip(rest,target)) if target else rest
        hands.append(hand);elbows.append(((shoulder[0]+hand[0])/2+sign*2,(shoulder[1]+hand[1])/2+3))
    return head,shoulder,hip,knees,feet,elbows,hands,direction,front,bow

def fmt(v):return f'{v:.2f}'
def pt(p):return ' '.join(map(fmt,p))
def line_path(*points):return 'M'+' L'.join(pt(p) for p in points)
def values(fn,t,attr):
    v=fn(0 if t is None else t)
    if t is not None:return str(v),''
    allv=';'.join(str(fn(s)) for s in TIMES)
    return str(v),f'<animate attributeName="{attr}" dur="{D}s" repeatCount="indefinite" values="{allv}" calcMode="linear"/>'
def path(fn,t,stroke,width=1.7):
    v,a=values(fn,t,'d');return f'<path d="{v}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{a}</path>'
def circle(fn,t,color,stroke=None,width=1.7):
    attrs='';anim=''
    for i,k in enumerate(('cx','cy','r')):
        v,a=values(lambda s:fmt(fn(s)[i]),t,k);attrs+=f' {k}="{v}"';anim+=a
    return f'<circle{attrs} fill="{color}"'+(f' stroke="{stroke}" stroke-width="{width}"' if stroke else '')+f'>{anim}</circle>'
def render(theme,t=None):
    fg,muted,bg=PALETTES[theme]
    title=''
    for i,c,outline,x,y in GLYPHS:
        def tf(s,c=c,x=x,y=y,i=i):
            a,b,r=transform_letter(c,s) if i>=8 else (0,0,0)
            return f'translate({a:.2f} {b:.2f}) rotate({r:.2f} {x:.2f} {y:.2f})'
        # animateTransform supports rotation and translation separately, avoiding string interpolation incompatibility.
        def vals(index):return ';'.join(' '.join(f'{z:.2f}' for z in v) for v in [(transform_letter(c,s)[:2] if index==0 else (transform_letter(c,s)[2],x,y)) for s in TIMES])
        if t is None and i>=8 and c in 'hdre':
            title+=f'<g><animateTransform attributeName="transform" type="translate" values="{vals(0)}" dur="{D}s" repeatCount="indefinite"/><g><animateTransform attributeName="transform" type="rotate" values="{vals(1)}" dur="{D}s" repeatCount="indefinite"/><path d="{outline}" fill="{fg}"/></g></g>'
        else:title+=f'<path d="{outline}" fill="{fg}" transform="{tf(t or 0)}"/>'
    body=path(lambda s:line_path(pose(s)[1],pose(s)[2]),t,fg,1.9)
    for i in (0,1):
        body+=path(lambda s,i=i:line_path(pose(s)[2],pose(s)[3][i],pose(s)[4][i],(pose(s)[4][i][0]+(3 if pose(s)[8] and i==0 else -3 if pose(s)[8] else pose(s)[7]*4),pose(s)[4][i][1])),t,fg)
        body+=path(lambda s,i=i:line_path(pose(s)[1],pose(s)[5][i],pose(s)[6][i]),t,fg)
    body+=circle(lambda s:(*pose(s)[0],8),t,bg,fg,1.7)
    for i in (0,1):
        body+=circle(lambda s,i=i:(pose(s)[0][0]+((-2.7 if i==0 else 2.7) if pose(s)[8] else pose(s)[7]*2.4),pose(s)[0][1]-.8+pose(s)[9]*2,.85),t,fg)
    body+=path(lambda s:line_path((pose(s)[0][0]-2,pose(s)[0][1]+3),(pose(s)[0][0],pose(s)[0][1]+4),(pose(s)[0][0]+2,pose(s)[0][1]+3)),t,fg,.8)
    ground=path(lambda s:line_path((pose(s)[2][0]-12,FLOOR+2),(pose(s)[2][0]+12,FLOOR+2)),t,muted,.7)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Hi, I’m Indresh. {SUBTITLE} A stick figure repairs the name and bows in welcome."><title>Hi, I’m Indresh — the name repair</title>'+title+f'<path d="{SUB}" fill="{muted}"/>'+ground+body+circle(ball,t,fg)+'</svg>'

if __name__=='__main__':
    out=ROOT/'assets';out.mkdir(exist_ok=True)
    for theme in PALETTES:
        (out/f'hero-{theme}.svg').write_text(render(theme))
        (out/f'hero-{theme}-still.svg').write_text(render(theme,12.35))
