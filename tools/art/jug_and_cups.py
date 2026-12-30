"""Draw the pictures of Nazrul's e-kon-modhur-shorab-dile: nz6_art, nz6_side, nz6_cup.

A jug pours red wine on to a gramophone record, and cups of every kind come running for it at night.
The cupbearer in the song is the Prophet, so no person, face or feet are ever drawn here.
python3 tools/art/jug_and_cups.py <output folder>
"""
import math,random,sys
S=sys.argv[1]; R=random.Random(1937); f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'); K='#12100f'; W='#e4e2db'; RED='#c4161f'
rough=lambda i,s,q=.035,d=3:f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="{q}" numOctaves="2" seed="{d}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
def star(x,y,w,fill=W): return f'<path fill="{fill}" d="M{f(x)} {f(y-w)}l{f(w*.35)} {f(w*.65)} {f(w*.9)} {f(w*.35)} {f(-w*.9)} {f(w*.35)} {f(-w*.35)} {f(w)} {f(-w*.35)} {f(-w)} {f(-w*.9)} {f(-w*.35)} {f(w*.9)} {f(-w*.35)}Z"/>'

o=[f'<svg viewBox="0 0 2100 560" preserveAspectRatio="xMinYMid slice"><defs>{rough("nz6-cut",6)}</defs><rect width="2100" height="560" fill="{K}"/><g filter="url(#nz6-cut)">']
for _ in range(190):
    x,y=R.uniform(0,2100),R.uniform(0,330)
    if (x<440 and y>20) or math.hypot(x-905,y-140)<120: continue
    o.append(star(x,y,R.choice([3,4,5,8,11])))
# the thin moon of the last nights of Ramadan, lit on its left side
o.append(f'<path fill="{W}" d="M911.8 56.3A84 84 0 1 0 965.2 198.5A76 76 0 1 1 911.8 56.3Z"/>')
# far town: flat roofs and date palms
def palm(x,y,h):
    leaves=''.join(f'<path d="M0 0C{f(18*c)} {f(-22+6*abs(c))} {f(34*c)} {f(-14+10*abs(c))} {f(44*c)} {f(12+8*abs(c))}C{f(30*c)} {f(-2)} {f(16*c)} {f(-6)} 0 0Z"/>' for c in (-1,-.55,.55,1,.12))
    return f'<g transform="translate({x} {y})" fill="{W}"><path d="M-4 0C-2 {-h*.5:.0f} 2 {-h*.7:.0f} 0 {-h}L7 {-h}C8 {-h*.6:.0f} 5 {-h*.4:.0f} 6 0Z"/><g transform="translate(3 {-h})">{leaves}</g></g>'
x=1000
while x<2090:
    w,h=R.uniform(38,86),R.uniform(22,64); o.append(f'<path fill="{W}" stroke="{K}" stroke-width="4" d="M{f(x)} 372V{f(372-h)}H{f(x+w)}V372Z"/>')
    for i in range(int(w//24)): o.append(f'<path fill="{K if R.random()<.6 else RED}" d="M{f(x+11+i*23)} {f(372-h+11)}h8v12h-8Z"/>')
    x+=w-3
    if R.random()<.33: x+=R.uniform(25,70)
for px,py,ph in ((1105,366,96),(1330,366,120),(1376,366,84),(1610,366,108),(1850,366,126),(1898,366,90),(800,370,92),(846,370,66)): o.append(palm(px,py,ph))
# sand
o.append(f'<path fill="{W}" d="M0 398C240 366 420 384 640 374C880 360 1060 384 1300 372C1560 360 1800 384 2100 366V560H0Z"/>')
o.append(f'<g fill="none" stroke="{K}" stroke-linecap="round">')
for i in range(54):
    x,y=R.uniform(560,2080),R.uniform(392,552); L=R.uniform(26,90); o.append(f'<path stroke-width="{f(R.uniform(1.5,3.2))}" d="M{f(x)} {f(y)}q{f(L/2)} {f(-R.uniform(3,9))} {f(L)} 0"/>')
o.append('</g>')

# the record is the pool that the wine falls into; its grooves are the ripples
rings=''
q=.94
while q>.4:
    m=[]; tot=0; c=2*math.pi*180*q
    while tot<.95:
        a,b=R.uniform(.07,.2),R.uniform(.012,.05); m+=[a,b]; tot+=a+b
    rings+=f'<ellipse rx="{f(262*q)}" ry="{f(78*q)}" stroke-width="{f(R.uniform(1.4,3))}" stroke-dasharray="{" ".join(f(v*c) for v in m)}"/>'; q-=R.uniform(.05,.07)
o.append(f'<g transform="translate(330 462)"><ellipse cy="12" rx="266" ry="82" fill="{K}"/><ellipse rx="262" ry="78" fill="{K}" stroke="{W}" stroke-width="5"/><g fill="none" stroke="{W}">{rings}</g><path fill="{RED}" stroke="{W}" stroke-width="4" d="M-112 -4C-104 -34 -52 -40 0 -38C62 -40 112 -28 116 2C112 34 52 40 -4 38C-60 38 -114 28 -112 -4Z"/><g fill="none" stroke="{W}" stroke-width="3"><ellipse cx="-4" rx="66" ry="19" stroke-dasharray="90 22 60 14"/><ellipse cx="-4" rx="34" ry="10" stroke-dasharray="40 12"/></g></g>')
# ripples, seen only while the page opens (see poets/nazrul.css)
o.append('<g transform="translate(330 462)">'+''.join(f'<ellipse class="ripple" style="--after:{a}s" rx="250" ry="74" fill="none" stroke="{RED}" stroke-width="11"/>' for a in (.2,.9,1.6,2.3))+'</g>')
# falling wine
o.append(f'<path fill="{RED}" stroke="{K}" stroke-width="5" d="M352 128C342 150 334 184 330 236C324 310 318 390 306 462C318 470 340 470 350 462C352 384 354 306 358 240C361 200 366 168 372 140Z"/><path fill="none" stroke="{W}" stroke-width="4" stroke-linecap="round" d="M352 172C344 220 341 268 338 312M335 344L332 402"/>')
for x,y,r in ((286,424,9),(268,398,6),(372,416,10),(392,388,6),(300,386,5),(414,424,7)): o.append(f'<path fill="{RED}" stroke="{K}" stroke-width="2.5" d="M{x} {y-r*1.7:.1f}C{x+r*1.2:.1f} {y-r*.2:.1f} {x+r} {y+r} {x} {y+r}C{x-r} {y+r} {x-r*1.2:.1f} {y-r*.2:.1f} {x} {y-r*1.7:.1f}Z"/>')
# the tilted jug: round belly, long neck, thin handle
leaf=''.join(f'<path d="M0 0C10 -14 10 -30 0 -44C-10 -30 -10 -14 0 0Z" transform="rotate({a}) translate(0 -15)"/>' for a in range(0,360,45))
o.append(f'''<g transform="translate(152 214) rotate(56)" stroke-linejoin="round" stroke-linecap="round">
<path d="M-24 -150C-104 -160 -140 -76 -92 -26" fill="none" stroke="{W}" stroke-width="22"/><path d="M-24 -150C-104 -160 -140 -76 -92 -26" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="16 9"/>
<path fill="{W}" stroke="{K}" stroke-width="6" d="M-54 118L-66 146H66L54 118Z"/>
<path fill="{W}" stroke="{K}" stroke-width="6" d="M-26 -196C-22 -140 -18 -112 -34 -90C-122 -58 -140 58 -58 122H58C140 58 122 -58 34 -90C18 -112 22 -140 30 -190L52 -214C24 -222 -10 -218 -34 -210Z"/>
<path fill="{RED}" stroke="{K}" stroke-width="4" d="M-33 -106H33L38 -88H-38Z"/><path fill="none" stroke="{K}" stroke-width="5" d="M-22 -168H25M-21 -152H23"/>
<path fill="none" stroke="{K}" stroke-width="5" d="M-88 -42C-40 -62 40 -62 88 -42M-88 84C-40 104 40 104 88 84"/>
<circle cy="22" r="64" fill="{K}"/><g transform="translate(0 22)" fill="{W}">{leaf}<circle r="11" fill="{RED}"/></g>
</g>''')

# cups of every kind, leaning forward as they run towards the wine
def run(x,y,s,lean,body):
    dash=''.join(f'<path d="M{a} {b}h{c}"/>' for a,b,c in ((66,-70,44),(74,-42,62),(64,-14,40)))
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="6" cy="6" rx="52" ry="8" fill="{K}"/><g stroke="{K}" stroke-width="5" stroke-linecap="round">{dash}</g><g transform="translate(0 -12) rotate({lean})" stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">{body}</g></g>'
goblet=f'<path fill="{RED}" d="M-30 0C-14 -8 -8 -16 -7 -40H7C8 -16 14 -8 30 0Z"/><path fill="{RED}" d="M-46 -122C-46 -70 -26 -40 0 -40C26 -40 46 -70 46 -122Z"/><path fill="{W}" d="M-46 -122L-54 -156L-28 -138L0 -164L28 -138L54 -156L46 -122Z"/><g fill="{W}" stroke-width="3"><circle cx="-20" cy="-92" r="8"/><circle cx="20" cy="-92" r="8"/><circle cy="-74" r="8"/></g>'
bowl=f'<path fill="{K}" stroke="{W}" stroke-width="4" d="M-58 -46C-54 -8 -24 2 0 2C24 2 54 -8 58 -46Z"/><ellipse cy="-46" rx="58" ry="13" fill="{W}"/><path fill="none" stroke="{W}" stroke-width="4" d="M-40 -20C-18 -10 18 -10 40 -20"/>'
clay=f'<path fill="{W}" d="M-22 0H22L34 -66H-34Z"/><path fill="{RED}" d="M-38 -80H38L34 -64H-34Z"/><path fill="none" d="M-26 -34H26" stroke-width="4"/>'
lota=f'<path fill="{K}" stroke="{W}" stroke-width="4" d="M-24 0C-62 -20 -58 -66 -20 -76L-32 -98H32L20 -76C58 -66 62 -20 24 0Z"/><path fill="none" stroke="{W}" stroke-width="4" d="M-45 -38C-20 -28 20 -28 45 -38"/>'
tea=f'<path fill="none" d="M34 -58C70 -62 68 -22 28 -22" stroke-width="9"/><path fill="{W}" d="M-40 -72H40C40 -28 26 0 14 0H-14C-26 0 -40 -28 -40 -72Z"/><g fill="{RED}" stroke-width="3"><circle cx="-14" cy="-42" r="7"/><circle cx="12" cy="-42" r="7"/></g>'
glass=f'<path fill="{W}" d="M-18 0H18L30 -96H-30Z"/><path fill="none" stroke-width="4" d="M-10 -12L-16 -84M0 -12V-84M10 -12L16 -84"/>'
for a in ((700,474,1.02,-15,goblet),(858,522,.98,-13,bowl),(985,452,.8,-16,clay),(1098,524,1.02,-14,lota),(1236,462,.84,-15,tea),(1360,524,1,-13,glass),(1488,456,.76,-15,goblet),(1612,522,.98,-14,clay),(1735,460,.74,-14,bowl),(1862,526,.98,-15,tea),(1985,462,.76,-14,lota)): o.append(run(*a))
o.append('</g></svg>'); open(S+'/nz6_art.svg','w').write(''.join(o))

# side picture: a thread of wine falls through the night, widens, and by the end has filled everything
o=[f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" fill="{K}"/>']
def half(y): return 3.2+1.2*math.sin(y/37) if y<330 else 3.6+(y-330)**1.32/105+1.8*math.sin(y/23)
mid=lambda y:50+7*math.sin(y/88)*(1 if y<700 else max(0,1-(y-700)/200))
ys=range(0,1001,8)
left=[(max(-2,mid(y)-half(y)),y) for y in ys]; right=[(min(102,mid(y)+half(y)),y) for y in ys]
o.append(f'<g fill="{W}">')
for _ in range(130):
    x,y=R.uniform(4,96),R.uniform(6,860); w=R.choice([1.2,1.8,2.6])
    if abs(x-mid(y))<half(y)+4: continue
    o.append(f'<path d="M{f(x)} {f(y-w)}L{f(x+w*1.3)} {f(y)}L{f(x)} {f(y+w)}L{f(x-w*1.3)} {f(y)}Z"/>')
o.append('</g>')
o.append(f'<path fill="{RED}" d="M'+'L'.join(f'{f(a)} {b}' for a,b in left+right[::-1])+'Z"/>')
o.append(f'<g fill="none" stroke="{W}" stroke-linecap="round" stroke-width="3">')
for _ in range(34):
    y=R.uniform(470,985); h=half(y)*.8; x=mid(y)+R.uniform(-h,h); L=min(R.uniform(6,20),h)
    if 4<x-L/2 and x+L/2<96: o.append(f'<path vector-effect="non-scaling-stroke" d="M{f(x-L/2)} {f(y)}q{f(L/2)} {f(-R.uniform(2,4))} {f(L)} 0"/>')
o.append('</g></svg>'); open(S+'/nz6_side.svg','w').write(''.join(o))
# small piece: a cup that goes down with the wine
open(S+'/nz6_cup.svg','w').write(f'<svg viewBox="-50 -50 100 100"><g stroke="{K}" stroke-width="3" stroke-linejoin="round"><path fill="{W}" d="M-22 45C-8 40 -5 32 -4 18H4C5 32 8 40 22 45Z"/><path fill="{W}" d="M-38 -30C-38 6 -20 20 0 20C20 20 38 6 38 -30Z"/><ellipse cy="-30" rx="38" ry="11" fill="{W}"/><ellipse cy="-29" rx="30" ry="7.5" fill="{RED}"/></g><path fill="none" stroke="{K}" stroke-width="2.5" d="M-31 -6C-14 3 14 3 31 -6"/></svg>')
