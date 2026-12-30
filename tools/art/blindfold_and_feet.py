"""Draw the pictures of Nazrul's chokher-badhon-khule-de-ma: nz7_art, nz7_side, nz7_face.

A blindfolded man gropes in front of a spinning gramophone record. Five hands strike at him, one for each
trouble that the song names. His fingers nearly touch the Mother's feet, and he cannot see them.
On the right are the children who still want to play.
python3 tools/art/blindfold_and_feet.py <output folder>
"""
import math,random,sys
S=sys.argv[1]; R=random.Random(1948); f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'); K='#12100f'; W='#e4e2db'; RED='#c4161f'
CX,CY=330,262
NEAR='translate(-50 101) scale(.82)'  # draws him small enough for a phone to show the Mother's foot beside his hand
rough=lambda i,s,q=.035,d=3:f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="{q}" numOctaves="2" seed="{d}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'

def grooves(r,label):
    out=[]; q=r-8
    while q>label+6:
        c=2*math.pi*q; m=[]; tot=0
        while tot<.95:
            a,b=R.uniform(.05,.18),R.uniform(.02,.07); m+=[a,b]; tot+=a+b
        out.append(f'<circle r="{f(q)}" stroke-width="{f(R.uniform(1.4,3))}" stroke-dasharray="{" ".join(f(v*c) for v in m)}" stroke-dashoffset="{f(R.uniform(0,c))}"/>'); q-=R.uniform(9,13)
    return ''.join(out)

def bones(lines,fill,edge=8):
    """Limbs as thick round strokes: first the outline, then the filling, so that joined limbs read as one shape."""
    draw=lambda col,more:''.join(f'<path d="{d}" stroke="{col}" stroke-width="{f(w+more)}"/>' for d,w in lines)
    return f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{draw(K,edge*2)}{draw(fill,0)}</g>'

FINGERS=[('M50 -24L104 -46',17),('M58 -8L126 -16',18),('M58 8L122 14',18),('M50 22L104 40',16),('M22 -24L46 -66',18)]
def hand(x,y,turn,size=1,flip=1,arm=420,fill=W):
    lines=[(f'M{-arm} 0L-6 0',46),('M4 0L46 0',62)]+FINGERS
    creases=f'<g fill="none" stroke="{K}" stroke-width="3.5" stroke-linecap="round"><path d="M16 14C30 6 34 -8 30 -22M34 24C44 12 50 2 64 0M-14 -16V14M-22 -14V10"/></g>'
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({size} {size*flip})">{bones(lines,fill)}{creases}</g>'

def foot(x,y,size,flip):
    """A foot seen from the front with the toes down, red along the edge as if painted with alta."""
    shape='M-42 -600L-40 -400C-44 -250 -50 -200 -62 -150C-84 -96 -92 -58 -80 -22C-60 14 56 18 78 -18C92 -58 74 -106 56 -152C46 -200 42 -250 40 -400L42 -600Z'
    top='M-42 -600L-40 -400C-44 -250 -50 -200 -58 -150C-70 -104 -72 -78 -60 -58C-40 -36 36 -34 56 -56C68 -84 60 -112 50 -152C44 -200 42 -250 40 -400L42 -600Z'
    toes=''.join(f'<g transform="translate({a} {b}) rotate({r})"><ellipse rx="{c}" ry="{d}" fill="{RED}"/><path d="M{f(-c*.5)} {f(d*.2)}C{f(-c*.5)} {f(d*.85)} {f(c*.5)} {f(d*.85)} {f(c*.5)} {f(d*.2)}Z" fill="{W}" stroke="none"/></g>' for a,b,c,d,r in ((-58,14,23,31,6),(-20,24,16,26,2),(12,22,15,24,-3),(40,13,14,21,-8),(65,-1,12,18,-14)))
    bells=lambda yy,half,sag:''.join(f'<circle cx="{f(half*t)}" cy="{f(yy+sag*(1-t*t))}" r="8.5" fill="{W}" stroke="{K}" stroke-width="3"/>' for t in [i/4-1 for i in range(9)])
    return f'<g transform="translate({x} {y}) scale({size*flip} {size})" stroke="{W}" stroke-width="6" stroke-linejoin="round">{toes}<path d="{shape}" fill="{RED}"/><path d="{top}" fill="{K}" stroke-width="3"/><path d="M-50 -196C-24 -176 26 -176 48 -196" fill="none" stroke-width="12"/><path d="M-26 -72V-128M-4 -70V-136M18 -72V-128" fill="none" stroke-width="3" stroke-linecap="round"/>{bells(-186,50,19)}</g>'

def child(x,y,size,flip,girl,legs,arms,cloth=False):
    limbs=[(f'M0 -62L{a} {b}L{c} {d}',13) for a,b,c,d in legs]+[(f'M0 -112L{a} {b}L{c} {d}',10) for a,b,c,d in arms]
    dress='<path d="M-13 -120L13 -120L34 -46L-32 -46Z"/>' if girl else '<path d="M-15 -120L15 -120L17 -52L-17 -52Z"/>'
    hair='<path d="M-16 -146C-30 -142 -30 -128 -36 -118" fill="none" stroke-width="8" stroke-linecap="round"/>' if girl else ''
    end=arms[0][2:]; rag=f'<path d="M{end[0]} {end[1]}c14 -16 24 8 40 -6c12 -10 22 4 32 -4l2 14c-14 8 -22 -4 -34 6c-16 12 -26 -10 -40 4Z" fill="{RED}" stroke="{K}" stroke-width="2"/>' if cloth else ''
    return f'<g transform="translate({x} {y}) scale({size*flip} {size})" fill="{W}" stroke="{W}" stroke-linejoin="round"><g fill="none" stroke-linecap="round">{"".join(f"""<path d="{d}" stroke-width="{w}"/>""" for d,w in limbs)}</g>{hair}{dress}<circle cy="-146" r="21"/>{rag}</g>'

# header picture
lr=70
o=[f'<svg viewBox="0 0 2100 560" preserveAspectRatio="xMinYMid slice"><defs>{rough("nz7-cut",6)}</defs><rect width="2100" height="560" fill="{K}"/>']
o.append(f'<g filter="url(#nz7-cut)" transform="{NEAR}"><g transform="translate({CX} {CY})"><g class="record" style="transform-origin:0 0"><circle r="252" fill="{K}" stroke="{W}" stroke-width="7"/><g fill="none" stroke="{W}">{grooves(252,lr)}</g><circle r="{lr}" fill="{RED}"/></g></g></g>')
# the ground, cut in short strokes
ground=''.join(f'<path d="M{f(x)} {f(y)}h{f(w)}" stroke-width="{f(t)}"/>' for x,y,w,t in ((R.uniform(500,2090),R.uniform(506,554),R.uniform(20,110),R.uniform(2,5)) for _ in range(105)))
o.append(f'<g filter="url(#nz7-cut)" stroke="{W}" stroke-linecap="round">{ground}</g>')
o.append(f'<g filter="url(#nz7-cut)">{foot(579,474,.94,1)}{foot(766,474,.94,-1)}</g>')
kids=[(985,508,1.75,1,True,[(22,-34,50,-6),(-20,-32,-44,-16)],[(34,-128,58,-152),(-30,-98,-52,-112)]),
      (1165,470,1.35,-1,False,[(26,-36,30,0),(-24,-30,-54,-24)],[(36,-120,64,-134),(-28,-92,-46,-112)]),
      (1350,512,1.85,1,False,[(20,-32,20,0),(-24,-34,-54,-10)],[(30,-140,48,-176),(-34,-104,-58,-122)],True),
      (1575,476,1.4,-1,True,[(24,-34,52,-12),(-18,-32,-30,0)],[(36,-122,62,-146),(-32,-98,-56,-116)]),
      (1740,510,1.7,1,True,[(18,-32,34,0),(-24,-32,-56,-20)],[(34,-132,54,-162),(-32,-98,-54,-108)]),
      (1935,478,1.45,-1,False,[(26,-34,56,-14),(-20,-32,-32,0)],[(34,-128,56,-156),(-30,-96,-50,-116)])]
o.append(f'<g filter="url(#nz7-cut)">{"".join(child(*k) for k in kids)}</g>')
# the blindfolded man
body=f'<path d="M{CX-46} 300C{CX-60} 338 {CX-128} 336 {CX-150} 392C{CX-160} 440 {CX-120} 520 {CX-116} 580H{CX+116}C{CX+120} 520 {CX+160} 440 {CX+150} 392C{CX+128} 336 {CX+60} 338 {CX+46} 300Z" fill="{W}" stroke="{K}" stroke-width="8"/>'
marks=f'<g fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"><path d="M{CX-84} 372C{CX-50} 388 {CX-26} 384 {CX-10} 372M{CX+84} 372C{CX+50} 388 {CX+26} 384 {CX+10} 372"/><path d="M{CX-96} 440C{CX-74} 428 {CX-50} 430 {CX-34} 446M{CX+96} 440C{CX+74} 428 {CX+50} 430 {CX+34} 446M{CX-94} 464C{CX-72} 452 {CX-46} 454 {CX-30} 470M{CX+94} 464C{CX+72} 452 {CX+46} 454 {CX+30} 470M{CX-92} 488C{CX-70} 476 {CX-44} 478 {CX-28} 494M{CX+92} 488C{CX+70} 476 {CX+44} 478 {CX+28} 494M{CX-90} 512C{CX-68} 500 {CX-46} 502 {CX-30} 518M{CX+90} 512C{CX+68} 500 {CX+46} 502 {CX+30} 518"/></g>'
left=bones([(f'M{CX-122} 402C{CX-190} 440 {CX-214} 452 {CX-238} 486',52)],W)+hand(CX-240,488,128,.86,1,10)
right=bones([(f'M{CX+122} 402C{CX+160} 446 {CX+190} 456 {CX+222} 452',52)],W)+hand(CX+224,452,2,.86,1,10)
head=f'''<g transform="rotate(-9 {CX} 200)" stroke="{K}" stroke-linejoin="round" stroke-linecap="round">
<path d="M{CX-32} 268V326H{CX+32}V268Z" fill="{W}" stroke-width="8"/>
<path d="M{CX-88} 180C{CX-116} 84 {CX-40} 56 {CX+4} 62C{CX+72} 52 {CX+116} 104 {CX+90} 184C{CX+100} 236 {CX-100} 236 {CX-88} 180Z" fill="{K}" stroke="{W}" stroke-width="6"/>
<path d="M{CX-74} 150C{CX-84} 236 {CX-40} 300 {CX} 300C{CX+40} 300 {CX+84} 236 {CX+74} 150C{CX+40} 116 {CX-40} 116 {CX-74} 150Z" fill="{W}" stroke-width="7"/>
<path d="M{CX-6} 208C{CX-12} 226 {CX-16} 236 {CX-2} 238C{CX+6} 240 {CX+12} 238 {CX+14} 234" fill="none" stroke-width="6"/><path d="M{CX-24} 268C{CX-12} 256 {CX+14} 256 {CX+26} 268C{CX+12} 280 {CX-12} 280 {CX-24} 268Z" fill="{K}" stroke-width="4"/>
<path d="M{CX+86} 176C{CX+130} 170 {CX+150} 206 {CX+192} 196L{CX+184} 226C{CX+146} 232 {CX+122} 204 {CX+88} 198Z" fill="{RED}" stroke-width="6"/><path d="M{CX+86} 182C{CX+112} 206 {CX+110} 240 {CX+140} 262L{CX+112} 274C{CX+86} 252 {CX+90} 222 {CX+76} 200Z" fill="{RED}" stroke-width="6"/>
<path d="M{CX-88} 152C{CX-50} 136 {CX+50} 136 {CX+90} 156L{CX+88} 206C{CX+50} 190 {CX-50} 190 {CX-86} 204Z" fill="{RED}" stroke-width="7"/><path d="M{CX-70} 168C{CX-30} 156 {CX+30} 156 {CX+68} 170M{CX-64} 184C{CX-30} 174 {CX+10} 174 {CX+40} 180" fill="none" stroke-width="4"/>
<circle cx="{CX+90}" cy="184" r="17" fill="{RED}" stroke-width="6"/></g>'''
o.append(f'<g filter="url(#nz7-cut)" transform="{NEAR}">{body}{marks}{left}{right}{head}</g>')
# five hands: sorrow, grief, debt, want, sickness
five=[(92,96,32,.88,1),(66,300,-6,.88,-1),(232,34,66,.8,-1),(392,24,98,.8,1),(516,108,122,.84,1)]
o.append(f'<g filter="url(#nz7-cut)" transform="{NEAR}">{"".join(hand(*h,arm=700) for h in five)}</g></svg>')
open(S+'/nz7_art.svg','w').write(''.join(o))

# side picture: his path turns round and round, blows fall on it from both sides, and it stops just short of two feet
o=[f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" fill="{K}"/><g fill="none" stroke-linecap="round" stroke-linejoin="round">']
pts=[]
for i in range(1301):
    t=i/1300; y=8+868*t; calm=min(1,(1-t)*5); loop=t*2*math.pi*11
    pts.append((50+calm*(26*math.sin(loop)+9*math.sin(loop*.37)),y+calm*32*math.cos(loop)))
o.append(f'<path vector-effect="non-scaling-stroke" stroke="{W}" stroke-width="3.5" d="M{"L".join(f"{f(x)} {f(y)}" for x,y in pts)}"/>')
for i in range(46):
    y=330+i*10.4+R.uniform(-4,4); side=1 if i%2 else -1; a=0 if side<0 else 100; long=R.uniform(16,34)
    o.append(f'<path vector-effect="non-scaling-stroke" stroke="{W if i%3 else RED}" stroke-width="{f(R.uniform(4,8))}" d="M{a} {f(y)}L{f(a-side*long)} {f(y+R.uniform(-5,5))}"/>')
o.append('</g>')
for x,m in ((33,1),(67,-1)):
    toes=''.join(f'<ellipse cx="{f(x+m*a)}" cy="{f(b)}" rx="{c}" ry="{d}"/>' for a,b,c,d in ((7,912,4.4,7),(1,908,3,5.4),(-4,910.5,2.7,5),(-8.4,915,2.4,4.4),(-12,921,2.1,3.8)))
    o.append(f'<g fill="{RED}">{toes}<path d="M{f(x+m*11)} 930C{f(x+m*11)} 918 {f(x-m*13)} 920 {f(x-m*13)} 936C{f(x-m*13)} 950 {f(x-m*7)} 954 {f(x-m*7)} 966C{f(x-m*7)} 986 {f(x+m*8)} 986 {f(x+m*8)} 966C{f(x+m*8)} 952 {f(x+m*11)} 944 {f(x+m*11)} 930Z"/></g>')
o.append('</svg>'); open(S+'/nz7_side.svg','w').write(''.join(o))

# small piece: his face with the cloth round it
open(S+'/nz7_face.svg','w').write(f'<svg viewBox="-50 -50 100 100"><g stroke="{K}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"><circle r="36" cy="2" fill="{W}"/><path d="M-37 -4C-40 -44 40 -44 37 -4C20 -18 -20 -18 -37 -4Z" fill="{K}" stroke="{W}" stroke-width="2.5"/><path d="M34 -4L49 -12L48 0L38 3L47 16L36 16L31 4Z" fill="{RED}"/><path d="M-37 -9C-16 -16 16 -16 37 -9V7C16 0 -16 0 -37 7Z" fill="{RED}"/><path d="M-3 8C-6 15 2 16 4 13M-9 25C-3 20 4 20 9 25" fill="none"/></g></svg>')
