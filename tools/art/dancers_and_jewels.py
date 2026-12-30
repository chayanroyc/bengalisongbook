"""Draw the pictures of D. L. Roy's aji-nutono-rotone: dl2_art, dl2_side, dl2_jewel.

A theatre stage set for the wedding night in Nurjahan, Act 2, scene 6. On the boards in front, court dancers
whirl between two arches while a drummer and a vina player sit at the sides. The bride is not in this scene, so she is not drawn.
On the backcloth behind them is the song: Nature at dawn, wearing a string of jewels, with new rays over sea and land.
python3 tools/art/dancers_and_jewels.py <output folder>
"""
import math,random,sys
S=sys.argv[1]; R=random.Random(1908); f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
GREEN,FOLD,DEEP='#14463b','#23665a','#0c2e27'; STRAW='#f2dfa2'; ROSE='#c9787c'; BLUE='#93bcc6'; PLUM='#2b1a2f'; HILL='#7a6a86'; RICE='#5f8a45'; SKIN='#a8694c'
rough=lambda i,s,q=.03,d=5:f'<filter id="{i}" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency="{q}" numOctaves="2" seed="{d}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
gem=lambda x,y,w,c:f'<path fill="{c}" stroke="{PLUM}" stroke-width="2.5" stroke-linejoin="round" d="M{f(x)} {f(y-w)}L{f(x+w*.7)} {f(y)}L{f(x)} {f(y+w)}L{f(x-w*.7)} {f(y)}Z"/>'
spark=lambda x,y,w,c:f'<path fill="{c}" d="M{f(x)} {f(y-w)}L{f(x+w*.25)} {f(y-w*.25)}L{f(x+w)} {f(y)}L{f(x+w*.25)} {f(y+w*.25)}L{f(x)} {f(y+w)}L{f(x-w*.25)} {f(y+w*.25)}L{f(x-w)} {f(y)}L{f(x-w*.25)} {f(y-w*.25)}Z"/>'
L,RT,TOP,BOT=200,1400,40,560      # the backcloth
SUN=(800,330)
o=[f'<svg viewBox="0 0 1600 700" preserveAspectRatio="xMidYMid slice"><defs>{rough("dl2-cut",5)}<clipPath id="dl2-cloth"><path d="M{L} {TOP}H{RT}V{BOT}H{L}Z"/></clipPath></defs><rect width="1600" height="700" fill="{PLUM}"/><g filter="url(#dl2-cut)">']

# ---- backcloth: the last of the night, a rose dawn, the sun coming up out of the sea, green and gold land
o.append(f'<g clip-path="url(#dl2-cloth)"><rect x="{L}" y="{TOP}" width="{RT-L}" height="{BOT-TOP}" fill="{ROSE}"/><path fill="{PLUM}" d="M{L} {TOP}H{RT}V120C1100 98 500 98 {L} 120Z"/>')
# rays: long flat wedges from the sun, cut off by the sea
rays=''
for k in range(13):
    a=math.pi*(1.06+k*.072); b=a+.026
    rays+=f'M{SUN[0]} {SUN[1]}L{f(SUN[0]+900*math.cos(a))} {f(SUN[1]+900*math.sin(a))}L{f(SUN[0]+900*math.cos(b))} {f(SUN[1]+900*math.sin(b))}Z'
o.append(f'<path fill="{STRAW}" opacity="1" d="{rays}"/><circle cx="{SUN[0]}" cy="{SUN[1]}" r="74" fill="{STRAW}" stroke="{PLUM}" stroke-width="5"/>')
# the necklace that Nature wears: a thread from corner to corner, with jewels, and a drop above the sun
neck=lambda t:(L+(RT-L)*t, 70+150*math.sin(math.pi*t)**1.4)
pts=[neck(i/60) for i in range(61)]
o.append(f'<path fill="none" stroke="{STRAW}" stroke-width="5" d="M'+'L'.join(f'{f(x)} {f(y)}' for x,y in pts)+'"/>')
cols=[ROSE,BLUE,STRAW,GREEN]
for i in range(1,24):
    x,y=neck(i/24)
    if abs(x-800)<30: continue
    o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="7" fill="{STRAW}" stroke="{PLUM}" stroke-width="2.5"/>' if i%2 else gem(x,y,15,cols[(i//2)%4]))
dx,dy=neck(.5)
o.append(f'<path fill="{STRAW}" stroke="{PLUM}" stroke-width="3" d="M{dx-16} {dy-4}H{dx+16}L{dx+10} {dy+14}H{dx-10}Z"/><path fill="{GREEN}" stroke="{PLUM}" stroke-width="3" stroke-linejoin="round" d="M{dx} {dy+10}C{dx+22} {dy+34} {dx+20} {dy+58} {dx} {dy+66}C{dx-20} {dy+58} {dx-22} {dy+34} {dx} {dy+10}Z"/><circle cx="{dx}" cy="{dy+76}" r="7" fill="{STRAW}" stroke="{PLUM}" stroke-width="2.5"/>')
# the sea, with the sun's path broken on it
o.append(f'<path fill="{BLUE}" d="M{L} {SUN[1]}H{RT}V420H{L}Z"/><g fill="none" stroke-linecap="round"><g stroke="{STRAW}" stroke-width="7">'+''.join(f'<path d="M{f(800-w/2)} {y}h{f(w)}"/>' for w,y in ((120,348),(96,366),(150,384),(80,402)))+f'</g><g stroke="{GREEN}" stroke-width="4">'+''.join(f'<path d="M{x} {y}q14 -8 28 0q14 -8 28 0"/>' for x,y in ((280,350),(420,376),(560,356),(1000,354),(1120,382),(1260,360),(330,404),(1180,406)))+'</g></g>')
# land: blue hills far off, then green fields with strips of gold, and diamonds of dew
o.append(f'<path fill="{HILL}" d="M{L} 430L280 404L360 420L460 392L540 416L620 404L700 424L900 424L980 398L1080 418L1170 394L1260 414L{RT} 400V450H{L}Z"/>')
o.append(f'<path fill="{RICE}" d="M{L} 440C420 428 640 446 800 438C980 430 1200 446 {RT} 436V{BOT}H{L}Z"/>')
o.append(f'<g fill="{STRAW}">'+''.join(f'<path d="M{a} {b}C{a+60} {b-8} {a+140} {b-6} {a+200} {b-12}L{a+214} {b+12}C{a+150} {b+16} {a+70} {b+18} {a+4} {b+26}Z"/>' for a,b in ((330,462),(1060,456)))+'</g>')
o.append(f'<g fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round">'+''.join(f'<path d="M{a} {b}c30 -4 60 -4 90 -8"/>' for a,b in ((350,472),(1080,466)))+'</g>')
n=0
while n<26:
    x,y=R.uniform(L+20,RT-20),R.uniform(452,548)
    if abs(x-800)<260 and y>470: continue
    o.append(spark(x,y,R.choice([5,7,9]),'#fff' if n%3 else STRAW)); n+=1
for x,y,w in ((330,170,9),(1290,180,10),(470,268,7),(1110,272,8),(640,206,6),(960,214,6)): o.append(spark(x,y,w,'#fff'))
o.append('</g>')
# the roller that the cloth hangs on
o.append(f'<path fill="{STRAW}" d="M{L} {BOT-4}H{RT}V{BOT+12}H{L}Z"/>')

# ---- stage floor, with a carpet for the dancers
o.append(f'<path fill="{HILL}" d="M0 {BOT+12}H1600V660H0Z"/><g stroke="{PLUM}" stroke-width="4">'+''.join(f'<path d="M{800+(i-10)*78} {BOT+12}L{800+(i-10)*118} 662"/>' for i in range(21))+'</g>')
o.append(f'<path fill="{ROSE}" stroke="{PLUM}" stroke-width="4" d="M520 590H1080L1150 652H450Z"/><path fill="none" stroke="{STRAW}" stroke-width="5" stroke-dasharray="10 8" d="M536 598H1064L1124 646H476Z"/>')

# ---- front boards: two Mughal arches, each a pillar with a cusped half-arch, the board's edge showing
def arch_board(side):
    x=(lambda v:v) if side<0 else (lambda v:1600-v)
    p=lambda pts:' '.join(c if isinstance(c,str) else f'{f(x(c[0]))} {f(c[1])}' for c in pts)
    board=p(['M',(214,612),'L',(214,250),'L',(470,250),'L',(470,282),'C',(440,280),(420,292),(418,312),'C',(400,304),(380,312),(380,334),'C',(360,330),(344,344),(346,366),'C',(330,370),(322,388),(328,406),'C',(316,414),(312,430),(318,446),'L',(318,612),'Z'])
    edge=f'<path fill="{ROSE}" transform="translate({-side*9} 0)" d="{board}"/><path fill="{PLUM}" d="{board}"/>'
    jali=''.join(f'<path fill="{STRAW}" d="'+p(['M',(a,b-9),'L',(a+6,b),'L',(a,b+9),'L',(a-6,b),'Z'])+'"/>' for a in range(232,312,16) for b in range(270,300,18))
    capital=f'<path fill="{STRAW}" d="'+p(['M',(206,452),'H',(330,452),'V',(470,),'H',(206,),'Z'])+'"/>' if False else f'<path fill="{STRAW}" d="'+p(['M',(206,452),'L',(328,452),'L',(328,466),'L',(206,466),'Z'])+'"/><path fill="none" stroke="'+STRAW+'" stroke-width="4" d="'+p(['M',(240,480),'L',(240,600),'M',(292,480),'L',(292,600)])+'"/>'
    trim=f'<path fill="none" stroke="{STRAW}" stroke-width="4" d="'+p(['M',(470,264),'C',(430,264),(406,278),(404,300),'C',(386,296),(366,306),(366,326),'C',(348,326),(332,342),(334,360),'C',(318,366),(310,384),(316,400),'C',(304,410),(300,424),(306,440)])+'"/>'
    return edge+jali+capital+trim
o.append(arch_board(-1)+arch_board(1))


# ---- the musicians: a drummer at the left, a vina player at the right, both sitting
st=f'stroke="{PLUM}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
def sitter(x,s,turban,coat,instrument,arms,hands):
    limb=f'<path fill="none" stroke="{PLUM}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" d="{arms}"/><path fill="none" stroke="{coat}" stroke-width="9.5" stroke-linecap="round" stroke-linejoin="round" d="{arms}"/>'
    palms=''.join(f'<circle cx="{a}" cy="{b}" r="6" fill="{SKIN}" {st}/>' for a,b in hands)
    return f'''<g transform="translate({x} 640) scale({s})"><g {st}><path fill="{coat}" d="M-44 0C-46 -14 -30 -24 0 -24C30 -24 46 -14 44 0Z"/>
<path fill="{coat}" d="M-16 -86C-22 -66 -24 -44 -26 -22C-8 -16 8 -16 26 -22C24 -44 22 -66 16 -86C8 -91 -8 -91 -16 -86Z"/><path fill="{SKIN}" d="M-6 -98H6V-82H-6Z"/>
<ellipse cy="-107" rx="15" ry="16" fill="{SKIN}"/><path fill="{turban}" d="M-18 -112C-24 -132 -8 -140 4 -138C19 -137 24 -124 18 -112C8 -120 -8 -120 -18 -112Z"/></g>
<path stroke="{PLUM}" stroke-width="3" stroke-linecap="round" fill="none" d="M-8 -108q3 -4 6 0M4 -108q3 -4 6 0"/>{instrument}{limb}{palms}</g>'''
drum=f'<g {st}><path fill="{STRAW}" d="M-58 -46C-58 -62 58 -62 58 -46V-22C58 -6 -58 -6 -58 -22Z"/><ellipse cx="-58" cy="-34" rx="9" ry="16" fill="{ROSE}"/><ellipse cx="58" cy="-34" rx="9" ry="16" fill="{ROSE}"/><path fill="none" d="M-48 -54L-34 -14M-24 -56L-10 -12M0 -57L14 -12M24 -56L38 -14"/></g>'
vina=f'<g {st}><path fill="{STRAW}" d="M-70 -150L60 -20L52 -12L-78 -142Z"/><circle cx="-70" cy="-150" r="22" fill="{ROSE}"/><circle cx="52" cy="-16" r="26" fill="{ROSE}"/><path fill="none" stroke-width="2" d="M-64 -150L58 -28M-72 -142L50 -20"/>'+''.join(f'<path d="M{-50+k*14} {-126+k*14}l8 -8"/>' for k in range(7))+'</g>'
o.append(sitter(440,.92,ROSE,BLUE,drum,'M-14 -78L-40 -58L-54 -40M14 -78L40 -58L54 -40',((-56,-38),(56,-38))))
o.append(sitter(1110,.92,GREEN,STRAW,vina,'M-14 -78L-30 -92L-36 -112M14 -78L26 -60L18 -44',((-38,-116),(16,-42))))

# ---- three dancers in mid-turn, their skirts flaring out, bells at the ankles
def dancer(x,s,flip,skirt,bodice,veil,arms,hands,lift):
    sk=f'M-12 -94C-26 -70 -48 -40 -70 {-6-lift}C-50 {6-lift} -30 4 -10 8C10 4 30 {6+lift} 70 {-4+lift}C50 -40 26 -70 12 -94Z'
    hem=f'M-66 {-10-lift}C-44 {0-lift} -24 0 -8 3C10 0 30 {2+lift} 66 {-8+lift}'
    folds=''.join(f'<path d="M{a} -86L{b} {c}"/>' for a,b,c in ((-6,-34,-2),(0,-4,6),(6,30,0)))
    limb=f'<path fill="none" stroke="{PLUM}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" d="{arms}"/><path fill="none" stroke="{SKIN}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round" d="{arms}"/>'
    palms=''.join(f'<circle cx="{a}" cy="{b}" r="5.5" fill="{SKIN}" {st}/>' for a,b in hands)
    return f'''<g transform="translate({x} 630) scale({s*flip} {s})"><ellipse cy="10" rx="54" ry="6" fill="{PLUM}"/>
<path fill="none" stroke="{veil}" stroke-width="12" stroke-linecap="round" d="M8 -150C40 -160 70 -140 86 -110C96 -92 104 -84 118 -82"/>
<g {st}><path fill="{SKIN}" d="M-12 2L-11 22H-2L-2 2ZM4 2L5 22H14L14 2Z"/><path fill="{skirt}" d="{sk}"/><g fill="none">{folds}</g><path fill="none" stroke="{STRAW}" stroke-width="7" stroke-dasharray="8 6" d="{hem}"/>
<path fill="{bodice}" d="M-12 -94L-14 -126C-6 -132 6 -132 14 -126L12 -94Z"/><path fill="{SKIN}" d="M-5 -140H5V-126H-5Z"/>
<ellipse cy="-150" rx="14" ry="15" fill="{SKIN}"/><path fill="{PLUM}" d="M-15 -152C-18 -170 -4 -172 4 -170C16 -168 18 -158 15 -150C6 -160 -6 -160 -15 -152Z"/><circle cx="-12" cy="-164" r="8" fill="{PLUM}"/></g>
<path fill="none" stroke="{veil}" stroke-width="9" stroke-linecap="round" d="M-14 -160C-30 -150 -40 -128 -46 -100"/>
<path stroke="{PLUM}" stroke-width="3" stroke-linecap="round" fill="none" d="M-8 -152q3 -4 6 0M3 -152q3 -4 6 0"/>
<g fill="{STRAW}" stroke="{PLUM}" stroke-width="2">'''+''.join(f'<circle cx="{a}" cy="20" r="3.4"/>' for a in (-13,-7,6,12))+f'</g>{limb}{palms}</g>'
o.append(dancer(640,1.06,1,BLUE,ROSE,ROSE,'M-12 -122L-38 -140L-46 -172M12 -122L40 -110L66 -120',((-46,-178),(70,-122)),10))
o.append(dancer(800,1.16,-1,STRAW,GREEN,BLUE,'M-12 -122L-30 -150L-14 -184M12 -122L30 -150L14 -184',((-12,-190),(12,-190)),-12))
o.append(dancer(962,1.04,-1,ROSE,BLUE,STRAW,'M-12 -122L-38 -104L-54 -90M12 -122L36 -142L44 -172',((-56,-88),(44,-178)),14))

# ---- footlights
o.append(f'<path fill="{PLUM}" d="M0 658H1600V700H0Z"/>')
for i in range(20):
    x=40+i*80; o.append(f'<path fill="{STRAW}" d="M{x-26} 692C{x-28} 658 {x-12} 646 {x} 646C{x+12} 646 {x+28} 658 {x+26} 692Z"/><path fill="none" stroke="{PLUM}" stroke-width="3" d="M{x} 652V690M{x-10} 656L{x-13} 690M{x+10} 656L{x+13} 690"/>')

# ---- curtain, as in the first Ray song: drapes at the sides, and two halves that open when the page opens
def drape(side):
    x=(lambda v:v) if side<0 else (lambda v:1600-v)
    p=lambda pts:' '.join(c if isinstance(c,str) else f'{f(x(c[0]))} {f(c[1])}' for c in pts)
    d=p(['M',(-20,0),'L',(400,0),'C',(392,150),(300,300),(196,392),'C',(214,420),(222,440),(214,458),'C',(238,540),(250,610),(246,668),'L',(-20,668),'Z'])
    g=f'<path fill="{PLUM}" transform="translate({-side*9} 5)" d="{d}"/><path fill="{GREEN}" d="{d}"/><g fill="none" stroke-linecap="round">'
    for k in range(7):
        t=k/6; top=20+350*t; w=5+5*((k*5)%3); col=FOLD if k%2 else DEEP
        g+=f'<path stroke="{col}" stroke-width="{w+4}" d="'+p(['M',(top,20),'C',(top*.98,160),(60+top*.62,300),(52+128*t,396)])+f'"/><path stroke="{col}" stroke-width="{w+2}" d="'+p(['M',(50+136*t,462),'C',(34+178*t,540),(16+212*t,600),(10+222*t,660)])+'"/>'
    return g+f'</g><path fill="{STRAW}" stroke="{PLUM}" stroke-width="4" d="'+p(['M',(-20,392),'C',(60,424),(150,420),(204,388),'L',(222,452),'C',(150,480),(60,480),(-20,452),'Z'])+'"/><path fill="none" stroke="'+ROSE+'" stroke-width="6" stroke-dasharray="14 12" d="'+p(['M',(-10,424),'C',(60,452),(150,450),(208,420)])+'"/>'
# the closed curtain: each half gathers towards its side when the page opens, and at rest it has no width (see poets/dwijendralal.css)
shut=f'<path fill="{GREEN}" d="M0 0H806V652H0Z"/><g fill="none" stroke-linecap="round">'+''.join(f'<path stroke="{FOLD if k%2 else DEEP}" stroke-width="{12+6*(k%3)}" d="M{28+k*50} 20C{20+k*50} 220 {38+k*50} 430 {28+k*50} 620"/>' for k in range(16))+f'</g><path fill="none" stroke="{STRAW}" stroke-width="16" stroke-dasharray="6 5" d="M0 644H806"/><path stroke="{PLUM}" stroke-width="5" d="M804 0V652"/>'
o.append('</g>'+''.join(f'<g filter="url(#dl2-cut)">{drape(side)}</g>' for side in (-1,1))+f'<g class="shut" transform="scale(0 1)">{shut}</g><g transform="translate(1600 0) scale(-1 1)"><g class="shut" transform="scale(0 1)">{shut}</g></g><g filter="url(#dl2-cut)">')
n=8; w=1600/n
for i in range(n):
    x=i*w; d=f'M{f(x-6)} -10H{f(x+w+6)}V40C{f(x+w*.8)} 112 {f(x+w*.2)} 112 {f(x-6)} 40Z'
    o.append(f'<path fill="{GREEN}" stroke="{PLUM}" stroke-width="4" d="{d}"/><g fill="none" stroke="{FOLD}" stroke-width="7" stroke-linecap="round"><path d="M{f(x+w*.12)} 24C{f(x+w*.3)} 62 {f(x+w*.7)} 62 {f(x+w*.88)} 24"/></g><path fill="none" stroke="{DEEP}" stroke-width="7" stroke-linecap="round" d="M{f(x+w*.2)} 6C{f(x+w*.36)} 30 {f(x+w*.64)} 30 {f(x+w*.8)} 6"/><path fill="none" stroke="{STRAW}" stroke-width="15" stroke-dasharray="5 4" d="M{f(x+2)} 44C{f(x+w*.2)} 108 {f(x+w*.8)} 108 {f(x+w-2)} 44"/>')
for i in range(1,n): o.append(f'<path fill="{STRAW}" stroke="{PLUM}" stroke-width="3" d="M{f(i*w-9)} 22h18l-3 16l10 44h-32l10 -44Z"/>')
o.append('</g></svg>'); open(S+'/dl2_art.svg','w').write(''.join(o))

# ---- side picture: it follows the four verses down, and the page stretches it to about twice its height
NS='vector-effect="non-scaling-stroke"'
o=[f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" fill="{PLUM}"/>']
# verse 1: the night with a string of jewels, then dawn, the sun's rays and the sea
neck=lambda t:(100*t, 14+60*math.sin(math.pi*t)**1.5)
o.append(f'<path {NS} fill="none" stroke="{STRAW}" stroke-width="2.5" d="M'+'L'.join(f'{f(x)} {f(y)}' for x,y in (neck(i/30) for i in range(31)))+'"/>')
for i in range(1,10):
    x,y=neck(i/10); c=[ROSE,BLUE,STRAW,GREEN][i%4]
    o.append(f'<path fill="{c}" d="M{f(x)} {f(y-6)}L{f(x+3.4)} {f(y)}L{f(x)} {f(y+6)}L{f(x-3.4)} {f(y)}Z"/>' if i!=5 else f'<path fill="{GREEN}" d="M50 {f(y)}C58 {f(y+8)} 58 {f(y+20)} 50 {f(y+24)}C42 {f(y+20)} 42 {f(y+8)} 50 {f(y)}Z"/>')
o.append(f'<rect y="112" width="100" height="78" fill="{ROSE}"/><path fill="{STRAW}" d="'+''.join(f'M50 190L{f(50+140*math.cos(a))} {f(190+140*math.sin(a)*.6)}L{f(50+140*math.cos(a+.06))} {f(190+140*math.sin(a+.06)*.6)}Z' for a in (math.pi*(1.08+k*.12) for k in range(8)))+'"/>')
o.append(f'<path fill="{STRAW}" d="M30 190A20 11 0 0 1 70 190Z"/><rect y="190" width="100" height="70" fill="{BLUE}"/><path {NS} fill="none" stroke="{STRAW}" stroke-width="4" stroke-linecap="round" d="M38 198h24M42 210h16M36 222h28M44 236h12"/>')
o.append(f'<path {NS} fill="none" stroke="{GREEN}" stroke-width="2.5" stroke-linecap="round" d="M6 204q5 -3 10 0q5 -3 10 0M70 218q5 -3 10 0q5 -3 10 0M10 244q5 -3 10 0q5 -3 10 0M72 250q5 -3 10 0"/>')
# verse 2: something old and soiled being wiped away, and under it green land, gold and diamonds
o.append(f'<rect y="260" width="100" height="70" fill="{HILL}"/><g fill="{PLUM}">'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.5:.1f}"/>' for x,y,r in ((14,274,12),(10,300,8),(30,284,6)))+'</g>')
o.append(f'<path fill="{ROSE}" d="M-4 330L60 262L72 262L8 330Z"/><path fill="{STRAW}" d="M30 330L94 262L104 262L40 330Z"/>')
o.append(f'<path fill="{RICE}" d="M0 330C30 322 70 334 100 326V520H0Z"/><g fill="{STRAW}">'+''.join(f'<path d="M0 {y}C30 {y-6} 70 {y+2} 100 {y-6}V{y+8}C70 {y+14} 30 {y+6} 0 {y+12}Z"/>' for y in (364,420,476))+'</g>')
for x,y,w in ((14,350,4),(70,346,3),(40,396,4.5),(86,402,3),(18,448,3.5),(60,456,4),(34,500,3),(80,506,4)):
    o.append(f'<path fill="#fff" d="M{x} {y-w*1.6}L{x+w*.3} {y-w*.3}L{x+w} {y}L{x+w*.3} {y+w*.3}L{x} {y+w*1.6}L{x-w*.3} {y+w*.3}L{x-w} {y}L{x-w*.3} {y-w*.3}Z"/>')
# verse 3: the vina and the drum wake the song, and the sound spreads from a small ring inside to the whole width
o.append(f'<rect y="520" width="100" height="240" fill="{GREEN}"/>')
o.append(f'<path fill="{STRAW}" d="M47 540H53V700H47Z"/><ellipse cx="50" cy="548" rx="12" ry="8" fill="{ROSE}"/><ellipse cx="50" cy="700" rx="14" ry="9" fill="{ROSE}"/><path {NS} fill="none" stroke="{PLUM}" stroke-width="1.5" d="M48.5 556V692M51.5 556V692"/>')
o.append(f'<g fill="none" stroke-linecap="round">'+''.join(f'<ellipse {NS} cx="50" cy="620" rx="{r}" ry="{r*.9:.1f}" stroke="{c}" stroke-width="3"/>' for r,c in ((14,STRAW),(24,ROSE),(36,STRAW),(50,BLUE),(66,ROSE),(84,STRAW)))+'</g>')
o.append(f'<path fill="{STRAW}" d="M30 732C30 722 70 722 70 732V748C70 758 30 758 30 748Z"/><ellipse cx="30" cy="740" rx="4" ry="8" fill="{ROSE}"/><ellipse cx="70" cy="740" rx="4" ry="8" fill="{ROSE}"/>')
# verse 4: new light over earth and heaven, and lamps floating on the water
o.append(f'<rect y="760" width="100" height="120" fill="{STRAW}"/>')
for x,y,w,c in ((14,778,4,ROSE),(42,770,3,BLUE),(76,782,4.5,ROSE),(28,806,3,GREEN),(62,800,3.5,BLUE),(88,818,3,GREEN),(10,836,3.5,BLUE),(48,832,4,ROSE),(74,850,3,GREEN),(24,862,3,ROSE)):
    o.append(f'<path fill="{c}" d="M{x} {y-w*1.6}L{x+w*.3} {y-w*.3}L{x+w} {y}L{x+w*.3} {y+w*.3}L{x} {y+w*1.6}L{x-w*.3} {y+w*.3}L{x-w} {y}L{x-w*.3} {y-w*.3}Z"/>')
o.append(f'<rect y="880" width="100" height="120" fill="{BLUE}"/><path {NS} fill="none" stroke="{GREEN}" stroke-width="2.5" stroke-linecap="round" d="M6 900h14M60 908h16M30 930h12M78 944h14M8 962h16M50 974h14M24 992h12"/>')
def lamp(x,y):
    return (f'<path fill="{SKIN}" d="M{x-9} {y}C{x-8} {y+6} {x+8} {y+6} {x+9} {y}Z"/><path fill="{STRAW}" d="M{x} {y-14}C{x+4} {y-8} {x+3} {y-2} {x} {y-1}C{x-3} {y-2} {x-4} {y-8} {x} {y-14}Z"/>'
            f'<path {NS} fill="none" stroke="{STRAW}" stroke-width="2.5" stroke-linecap="round" d="M{x-3} {y+10}h6M{x-2} {y+16}h4"/>')
o.append(''.join(lamp(x,y) for x,y in ((22,914),(70,928),(40,958),(84,978),(14,984))))
# the curtain hem at the top
o.append(''.join(f'<path fill="{GREEN}" d="M{x-1} -2H{x+51}V8C{x+42} 25 {x+8} 25 {x-1} 8Z"/><path {NS} fill="none" stroke="{STRAW}" stroke-width="7" stroke-dasharray="3 3" d="M{x} 9C{x+9} 25 {x+41} 25 {x+50} 9"/>' for x in (0,50)))
o.append('</svg>'); open(S+'/dl2_side.svg','w').write(''.join(o))

# ---- small piece: one jewel, an emerald drop in a gold setting with a pearl below, that goes down with the reader
open(S+'/dl2_jewel.svg','w').write(f'''<svg viewBox="-40 -62 80 124"><g stroke="{PLUM}" stroke-width="3" stroke-linejoin="round">
<circle cy="-50" r="7" fill="none" stroke="{STRAW}" stroke-width="5"/><path fill="{STRAW}" d="M-20 -40H20L13 -22H-13Z"/>
<path fill="{GREEN}" d="M0 -30C26 -4 26 24 0 34C-26 24 -26 -4 0 -30Z"/><path fill="none" stroke="{FOLD}" stroke-width="4" d="M0 -18C12 -2 12 16 0 24"/>
<path fill="#fff" stroke="none" d="M-7 -10C-12 -2 -12 6 -10 10C-6 4 -5 -4 -7 -10Z"/><circle cy="46" r="10" fill="{STRAW}"/></g></svg>''')
