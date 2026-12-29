"""Draw the pictures of Nazrul's khelicho-e-bissho-loye: nz5_art, nz5_side, nz5_top.

The child plays alone in space. The planets are gramophone records, some whole and some broken.
python3 tools/art/child_and_toys.py <output folder>
"""
import math,random,sys
S=sys.argv[1]; R=random.Random(1935); f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'); K='#12100f'; W='#e4e2db'; RED='#c4161f'
rough=lambda i,s,q=.035,d=3:f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="{q}" numOctaves="2" seed="{d}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
def star(x,y,w,fill=W): return f'<path fill="{fill}" d="M{f(x)} {f(y-w)}l{f(w*.35)} {f(w*.65)} {f(w*.9)} {f(w*.35)} {f(-w*.9)} {f(w*.35)} {f(-w*.35)} {f(w)} {f(-w*.35)} {f(-w)} {f(-w*.9)} {f(-w*.35)} {f(w*.9)} {f(-w*.35)}Z"/>'
def grooves(r,label):
    out=[]; q=r-7
    while q>label+5:
        c=2*math.pi*q; m=[]; tot=0
        while tot<.95:
            a,b=R.uniform(.06,.2),R.uniform(.015,.06); m+=[a,b]; tot+=a+b
        out.append(f'<circle r="{f(q)}" stroke-width="{f(R.uniform(1.2,2.8))}" stroke-dasharray="{" ".join(f(v*c) for v in m)}" stroke-dashoffset="{f(R.uniform(0,c))}"/>'); q-=R.uniform(6.5,9)
    return ''.join(out)
def record(x,y,r,label=RED,body=K,line=W,turn=0):
    lr=r*.33
    return f'<g transform="translate({x} {y}) rotate({turn})"><circle r="{r}" fill="{body}" stroke="{line}" stroke-width="5"/><g fill="none" stroke="{line}">{grooves(r,lr)}</g><circle r="{f(lr)}" fill="{label}" stroke="{line}" stroke-width="3"/><circle r="{f(max(3,r*.045))}" fill="{K}"/></g>'
def broken(x,y,r,turn,gap,name):
    """One record snapped in two along a jagged line."""
    jag=[(-r*1.1,R.uniform(-8,8))]+[(-r+2*r*i/7,(-1)**i*r*R.uniform(.06,.17)) for i in range(1,7)]+[(r*1.1,0)]
    edge='L'.join(f'{f(a)} {f(b)}' for a,b in jag); far=r*1.2; out=[f'<defs><clipPath id="{name}-a"><path d="M{edge}L{f(far)} {f(-far)}L{f(-far)} {f(-far)}Z"/></clipPath><clipPath id="{name}-b"><path d="M{edge}L{f(far)} {f(far)}L{f(-far)} {f(far)}Z"/></clipPath></defs>']
    disc=record(0,0,r)
    for part,dx,dy,rot in (('a',-gap*.4,-gap,-7),('b',gap*.4,gap*.55,5)):
        out.append(f'<g transform="translate({f(x+dx)} {f(y+dy)}) rotate({turn+rot})"><g clip-path="url(#{name}-{part})">{disc}</g><path d="M{edge}" fill="none" stroke="{W}" stroke-width="5" clip-path="url(#{name}-c)"/></g>')
    out.insert(1,f'<clipPath id="{name}-c"><circle r="{r+2}"/></clipPath>')
    return ''.join(out)

o=[f'<svg viewBox="0 0 2100 560" preserveAspectRatio="xMinYMid slice"><defs>{rough("nz5-cut",6)}</defs><rect width="2100" height="560" fill="{K}"/><g filter="url(#nz5-cut)">']
for _ in range(150):
    x,y=R.uniform(0,2100),R.uniform(0,540)
    if math.hypot(x-285,y-190)<155 or (60<x<520 and y>200) or (x>610 and y>270): continue
    o.append(star(x,y,R.choice([3,4,5,8,11])))
o.append('</g>')
# toys: whole and broken records, the red sun, the moon, big stars
o.append('<g filter="url(#nz5-cut)">')
o.append(record(985,428,92,label=W,turn=70)); o.append(broken(1400,392,120,-24,24,'nz5-b1')); o.append(record(1650,412,108,turn=20)); o.append(broken(1215,150,56,38,14,'nz5-b2')); o.append(broken(1985,430,84,62,18,'nz5-b3')); o.append(record(1830,456,62,label=W))
rays=''.join(f'<path d="M0 {-r0}L8 {-72}L-8 {-72}Z" transform="rotate({a})"/>' for a,r0 in ((i*18,108 if i%2 else 92) for i in range(20)))
o.append(f'<g transform="translate(735 420)" fill="{RED}">{rays}<circle r="62" stroke="{K}" stroke-width="5"/></g>')
o.append(f'<circle cx="1180" cy="430" r="86" fill="{W}"/><circle cx="1214" cy="414" r="75" fill="{K}"/>')
for x,y,w in ((862,500,28),(1080,505,24),(1264,500,30),(1532,504,26),(1745,508,22),(1905,508,22),(640,505,20),(1100,300,17),(1560,250,20),(900,300,16)): o.append(star(x,y,w))
for x0,y0 in ((1215,150),(1400,300),(1985,330)):
    for _ in range(9):
        x,y=x0+R.uniform(-110,110),y0+R.uniform(-60,40); a=R.uniform(5,12); o.append(f'<path fill="{W}" stroke="{K}" stroke-width="2" d="M{f(x)} {f(y)}l{f(a)} {f(-a*.5)} {f(a*.4)} {f(a)}Z"/>')
o.append('</g><g transform="translate(-3 15) scale(.93)">')
# the child, looking down at the record in his hands
cx=310
curl=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}"/>'
curls=''.join(curl(f(cx+126*math.cos(math.radians(a))),f(186+118*math.sin(math.radians(a))),R.choice([27,30,33])) for a in range(-190,20,19))
swirl=''.join(f'<path d="M{f(cx+126*math.cos(math.radians(a))-12)} {f(188+118*math.sin(math.radians(a)))}a12 12 0 1 1 12 11"/>' for a in range(-190,20,19))
def sole(x,y,rot,flip):
    toes=''.join(f'<ellipse cx="{f(flip*a)}" cy="{b}" rx="{c}" ry="{d}"/>' for a,b,c,d in ((-29,-83,18,21),(2,-93,13,16),(25,-86,11.5,14),(43,-73,10.5,12.5),(57,-56,9.5,11)))
    pad=f'<path d="M{-46*flip} -40C{-48*flip} -70 {50*flip} -74 {56*flip} -28C{58*flip} 6 {36*flip} 22 {34*flip} 50C{32*flip} 88 {-26*flip} 88 {-30*flip} 50C{-32*flip} 18 {-46*flip} 0 {-46*flip} -40Z"/>'
    lines=f'<path d="M{-30*flip} -34C{-6*flip} -20 {24*flip} -22 {42*flip} -36M{-24*flip} -8C{-4*flip} 2 {16*flip} 2 {32*flip} -6M{-16*flip} 58C{-6*flip} 68 {10*flip} 68 {20*flip} 58" fill="none" stroke-width="4"/>'
    return f'<g transform="translate({x} {y}) rotate({rot})" fill="{RED}" stroke="{K}" stroke-width="6">{pad}{toes}{lines}</g>'
o.append(f'''<g filter="url(#nz5-cut)" stroke="{K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" fill="{W}">
<path d="M{cx-112} 330C{cx-150} 420 {cx-140} 540 {cx} 548C{cx+140} 540 {cx+150} 420 {cx+112} 330C{cx+70} 276 {cx-70} 276 {cx-112} 330Z"/>
<path d="M{cx-70} 520C{cx-120} 560 {cx-200} 550 {cx-214} 500C{cx-222} 440 {cx-150} 420 {cx-92} 446Z"/><path d="M{cx+70} 520C{cx+120} 560 {cx+200} 550 {cx+214} 500C{cx+222} 440 {cx+150} 420 {cx+92} 446Z"/>
<g fill="{K}" stroke="{W}" stroke-width="5">{curls}</g>
<ellipse cx="{cx-119}" cy="206" rx="22" ry="28"/><ellipse cx="{cx+119}" cy="206" rx="22" ry="28"/>
<path d="M{cx-118} 180C{cx-122} 92 {cx+122} 92 {cx+118} 180C{cx+124} 268 {cx+58} 312 {cx} 312C{cx-58} 312 {cx-124} 268 {cx-118} 180Z"/>
<path d="M{cx-117} 178C{cx-118} 84 {cx+118} 84 {cx+117} 178C{cx+92} 150 {cx+74} 132 {cx+52} 140C{cx+34} 118 {cx+8} 124 {cx-4} 142C{cx-26} 120 {cx-52} 128 {cx-62} 148C{cx-86} 142 {cx-104} 156 {cx-117} 178Z" fill="{K}" stroke="{W}" stroke-width="4"/>
<g fill="none" stroke="{W}" stroke-width="4">{swirl}</g>
<g fill="none"><path d="M{cx-78} 206C{cx-64} 226 {cx-36} 226 {cx-22} 208M{cx+22} 208C{cx+36} 226 {cx+64} 226 {cx+78} 206" stroke-width="8"/><path d="M{cx-70} 219l-7 11M{cx-52} 224l-2 13M{cx-35} 220l5 11M{cx+70} 219l7 11M{cx+52} 224l2 13M{cx+35} 220l-5 11" stroke-width="5"/><path d="M{cx-82} 180C{cx-66} 168 {cx-40} 168 {cx-26} 178M{cx+26} 178C{cx+40} 168 {cx+66} 168 {cx+82} 180" stroke-width="6"/><path d="M{cx-9} 238C{cx-14} 252 {cx+14} 252 {cx+9} 238" stroke-width="5"/><path d="M{cx-26} 272C{cx-12} 286 {cx+14} 286 {cx+28} 268" stroke-width="7"/></g>
</g>''')
o.append(f'<g filter="url(#nz5-cut)">{sole(cx-176,474,-16,-1)}{sole(cx+176,474,16,1)}</g>')
o.append(f'<g class="record" style="transform-origin:{cx}px 432px">{record(cx,432,84)}</g>')
hand=lambda s:f'<path d="M{cx+s*112} 332C{cx+s*156} 372 {cx+s*138} 430 {cx+s*96} 452C{cx+s*84} 470 {cx+s*52} 468 {cx+s*56} 450C{cx+s*44} 444 {cx+s*48} 428 {cx+s*62} 428C{cx+s*56} 414 {cx+s*74} 406 {cx+s*84} 416C{cx+s*98} 396 {cx+s*92} 376 {cx+s*70} 352Z"/><path d="M{cx+s*58} 450L{cx+s*74} 446M{cx+s*62} 430L{cx+s*78} 432" stroke-width="4"/>'
o.append(f'<g filter="url(#nz5-cut)" fill="{W}" stroke="{K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">{hand(-1)}{hand(1)}</g></g></svg>')
open(S+'/nz5_art.svg','w').write(''.join(o))

# side picture: the string of his toy swings, snaps into pieces, is joined again and comes to rest
o=[f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" fill="{K}"/><g fill="{W}">']
for _ in range(120):
    x,y=R.uniform(5,95),R.uniform(6,994); w=R.choice([1.2,1.8,2.6]); o.append(f'<path d="M{f(x)} {f(y-w)}L{f(x+w*.5)} {f(y-.4)}L{f(x+w*1.3)} {f(y)}L{f(x+w*.5)} {f(y+.4)}L{f(x)} {f(y+w)}L{f(x-w*.5)} {f(y+.4)}L{f(x-w*1.3)} {f(y)}L{f(x-w*.5)} {f(y-.4)}Z"/>')
o.append(f'</g><g fill="none" stroke-linecap="round" vector-effect="non-scaling-stroke">')
def amp(y): return 34 if y<330 else 34*(1-(y-640)/300) if 640<y<940 else 0 if y>=940 else 34
def at(y): return 50+amp(y)*math.sin(y/27)
line=lambda a,b,jx=0,rot=0:'M'+'L'.join(f'{f(at(y)+jx+rot*(y-(a+b)/2))} {f(y)}' for y in [a+(b-a)*i/max(6,int((b-a)/4)) for i in range(max(6,int((b-a)/4))+1)])
for d,col,w in ((line(0,335),W,4),(line(640,1001),W,4)): o.append(f'<path vector-effect="non-scaling-stroke" stroke="{col}" stroke-width="{w}" d="{d}"/>')
y=345
while y<632:
    L=R.uniform(7,17); col=RED if R.random()<.3 else W; o.append(f'<path vector-effect="non-scaling-stroke" stroke="{col}" stroke-width="4" d="{line(y,min(y+L,634),R.uniform(-13,13),R.uniform(-1.2,1.2))}"/>'); y+=L*.72+3
o.append('</g></svg>'); open(S+'/nz5_side.svg','w').write(''.join(o))
# small piece: a spinning top made from a record
rings=''.join(f'<ellipse cy="-4" rx="{a}" ry="{b}" stroke-dasharray="{c} 7 {d} 5"/>' for a,b,c,d in ((37,11.5,40,22),(30,9.3,18,34),(24,7.4,26,12)))
open(S+'/nz5_top.svg','w').write(f'<svg viewBox="-50 -50 100 100"><path d="M-43 0C-34 20 -10 26 0 47C10 26 34 20 43 0Z" fill="{RED}" stroke="{W}" stroke-width="3" stroke-linejoin="round"/><ellipse cy="-4" rx="44" ry="14" fill="{K}" stroke="{W}" stroke-width="3"/><g fill="none" stroke="{W}" stroke-width="1.6">{rings}</g><ellipse cy="-4" rx="15" ry="5" fill="{RED}" stroke="{W}" stroke-width="2"/><path d="M-4 -5L-3 -38H3L4 -5Z" fill="{W}" stroke="{K}" stroke-width="1.5"/><circle cy="-40" r="6" fill="{W}" stroke="{K}" stroke-width="1.5"/></svg>')
