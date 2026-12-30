"""Draw the pictures of D. L. Roy's dhono-dhanno-pushpo-bhora: dl1_art, dl1_side, dl1_bird.

A theatre stage. The boards in front are the play's desert and fort; the backcloth behind them is Bengal.
python3 tools/art/painted_stage.py <output folder>
"""
import math,random,sys
S=sys.argv[1]; R=random.Random(1909); f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
GREEN,FOLD,DEEP='#14463b','#23665a','#0c2e27'; STRAW='#f2dfa2'; ROSE='#c9787c'; BLUE='#93bcc6'; PLUM='#2b1a2f'; HILL='#7a6a86'; RICE='#5f8a45'; SKIN='#a8694c'
rough=lambda i,s,q=.03,d=5:f'<filter id="{i}" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency="{q}" numOctaves="2" seed="{d}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
L,RT,TOP,BOT=200,1400,40,560      # the backcloth
o=[f'<svg viewBox="0 0 1600 700" preserveAspectRatio="xMidYMid slice"><defs>{rough("dl1-cut",5)}<clipPath id="dl1-cloth"><path d="M{L} {TOP}H{RT}V{BOT}H{L}Z"/></clipPath></defs><rect width="1600" height="700" fill="{PLUM}"/><g filter="url(#dl1-cut)">']

# ---- backcloth: monsoon sky, smoky hills, river, rice
o.append(f'<g clip-path="url(#dl1-cloth)"><rect x="{L}" y="{TOP}" width="{RT-L}" height="{BOT-TOP}" fill="{ROSE}"/>')
lump=lambda n,x0,x1,y,r:''.join(f'<circle cx="{f(x0+(x1-x0)*(i+.5)/n)}" cy="{f(y+R.uniform(-12,12))}" r="{f(r*R.uniform(.75,1.25))}"/>' for i in range(n))
o.append(f'<g fill="{PLUM}"><rect x="{L}" y="{TOP}" width="{RT-L}" height="112"/>'+lump(9,330,790,156,36)+lump(10,760,1310,172,40)+lump(4,420,640,184,26)+lump(5,900,1130,206,30)+'</g>')
curl=lambda x,y,w:f'M{x} {y}c{w*.1:.0f} {-w*.3:.0f} {w*.42:.0f} {-w*.32:.0f} {w*.5:.0f} {-w*.02:.0f}c{w*.12:.0f} {-w*.22:.0f} {w*.42:.0f} {-w*.2:.0f} {w*.5:.0f} {w*.06:.0f}'
o.append(f'<path fill="none" stroke="{HILL}" stroke-width="5" stroke-linecap="round" d="'+''.join(curl(*c) for c in ((420,172,110),(560,150,120),(700,178,90),(820,166,130),(980,190,120),(1130,160,110)))+'"/>')
o.append(f'<path fill="{HILL}" d="M{L} 352L300 300L372 322L470 268L556 318L640 290L742 340L840 330L930 292L1010 322L1112 262L1206 316L1290 288L{RT} 330V380H{L}Z"/>')
# thin forked lightning, from inside the clouds down to the hills
def bolt(x,y,parts):
    pts=[(x,y)]
    for dx,dy in parts: pts.append((pts[-1][0]+dx,pts[-1][1]+dy))
    n=len(pts); w=lambda i:7*(1-i/(n-1))+.6
    return 'M'+'L'.join(f'{f(a-w(i))} {b}' for i,(a,b) in enumerate(pts))+'L'+'L'.join(f'{f(a+w(i))} {b}' for i,(a,b) in reversed(list(enumerate(pts))))+'Z'
o.append(f'<path fill="{STRAW}" d="'+bolt(640,150,((-22,34),(20,16),(-34,40),(18,14),(-30,44)))+bolt(636,202,((30,18),(-4,14),(34,28)))+bolt(1010,168,((20,32),(-18,16),(30,36),(-14,14),(22,40)))+bolt(1010,218,((-28,20),(4,12),(-26,26)))+'"/>')
o.append(f'<path fill="{RICE}" d="M{L} 350C420 336 640 352 800 344C980 336 1200 352 {RT} 342V{BOT}H{L}Z"/>')
def river(y):
    t=(y-344)/(BOT-344); return 800+95*math.sin(t*5.2)*(1-t*.2), 10+150*t**1.35
def stalks():
    y=364; out=[]
    while y<BOT+14:
        t=(y-344)/(BOT-344); step=9+20*t; h=10+34*t; x=L+R.uniform(0,step)
        while x<RT:
            c,w=river(min(y,BOT))
            if abs(x-c)>w+6+8*t:
                b=(.45+.55*math.sin(x/(60+70*t)+y/26))*h*.95
                out.append(f'M{f(x)} {f(y)}q{f(b*.15)} {f(-h*.75)} {f(b)} {f(-h+abs(b)*.35)}')
            x+=step*R.uniform(.85,1.15)
        y+=9+15*t
    return ''.join(out)
o.append(f'<path fill="none" stroke="{STRAW}" stroke-width="2.6" stroke-linecap="round" d="{stalks()}"/>')
ys=list(range(344,BOT+9,8)); a=[(river(y)[0]-river(y)[1],y) for y in ys]; b=[(river(y)[0]+river(y)[1],y) for y in ys]
o.append(f'<path fill="{BLUE}" d="M'+'L'.join(f'{f(x)} {y}' for x,y in a+b[::-1])+'Z"/>')
o.append(f'<g fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round">')
for _ in range(20):
    y=R.uniform(410,550); c,w=river(y); l=w*R.uniform(.2,.5); x=c+R.uniform(-.8,.4)*w; o.append(f'<path d="M{f(x)} {f(y)}q{f(l/2)} -5 {f(l)} 0"/>')
o.append('</g>')
bx,by=river(452)[0]+6,452
o.append(f'<g transform="translate({f(bx)} {by})"><path fill="{STRAW}" stroke="{PLUM}" stroke-width="3" d="M4 -10C44 -28 48 -72 6 -98Z"/><path stroke="{PLUM}" stroke-width="5" d="M4 -4V-102"/><path fill="{PLUM}" d="M-52 -18C-34 -8 34 -8 56 -22C46 8 -38 10 -52 -18Z"/></g>')
o.append(f'<g fill="none" stroke="{PLUM}" stroke-width="4.5" stroke-linecap="round">'+''.join(f'<path d="M{x} {y}q{w*.5:.0f} {-w*.6:.0f} {w} 0q{w*.5:.0f} {-w*.6:.0f} {w} 0"/>' for x,y,w in ((840,270,13),(884,250,16),(912,284,10),(560,292,9)))+'</g></g>')
# the roller that the cloth hangs on
o.append(f'<path fill="{STRAW}" d="M{L} {BOT-4}H{RT}V{BOT+12}H{L}Z"/>')

# ---- stage floor
o.append(f'<path fill="{HILL}" d="M0 {BOT+12}H1600V660H0Z"/><g stroke="{PLUM}" stroke-width="4">'+''.join(f'<path d="M{800+(i-10)*78} {BOT+12}L{800+(i-10)*118} 662"/>' for i in range(21))+'</g>')

# ---- front boards: sand, then the fort, each with the edge of the board showing
dune='M170 612V500C250 462 330 452 410 476C480 498 540 548 660 590L690 612Z'
o.append(f'<path fill="{PLUM}" transform="translate(9 0)" d="{dune}"/><path fill="{STRAW}" d="{dune}"/><g fill="none" stroke="{ROSE}" stroke-width="5" stroke-linecap="round"><path d="M200 516C260 488 330 484 392 504M196 548C280 516 360 520 440 552M230 584C310 556 400 560 500 590M470 556C500 566 530 578 556 588"/></g>')
def merlons(x,y,w,n,h=17):
    s=w/n; return ''.join(f'<path d="M{f(x+i*s+2)} {y}v{-h*.6:.0f}q{f(s*.38)} {-h} {f(s*.76)} 0v{h*.6:.0f}Z"/>' for i in range(n))
def dome(x,y,w): return f'<path d="M{x-w} {y}C{x-w*1.12:.0f} {y-w*.9:.0f} {x-w*.3:.0f} {y-w*1.1:.0f} {x} {y-w*1.75:.0f}C{x+w*.3:.0f} {y-w*1.1:.0f} {x+w*1.12:.0f} {y-w*.9:.0f} {x+w} {y}Z"/><path d="M{x-w*.9:.0f} {y}h6v34h-6ZM{x-3} {y}h6v34h-6ZM{x+w*.9-6:.0f} {y}h6v34h-6ZM{x-w*1.1:.0f} {y+30}h{w*2.2:.0f}v10h{-w*2.2:.0f}Z"/>'
fort=(f'<path d="M1010 612V470H1110V400H1196V430H1290V360H1376V430H1440V612Z"/>'+merlons(1010,470,100,5)+merlons(1110,400,86,4)+merlons(1196,430,94,5)+merlons(1290,360,86,4)
      +dome(1153,342,28)+dome(1333,302,30)+'<path d="M1000 612L1022 470H1062L1050 612Z"/>')
o.append(f'<g transform="translate(-78 0)"><g fill="{ROSE}" transform="translate(-8 0)">{fort}</g><g fill="{PLUM}">{fort}</g>')
arch=lambda x,y,w,h:f'<path d="M{x} {y}v{-h*.6:.0f}q{w*.12:.0f} {-h*.3:.0f} {w/2} {-h*.4:.0f}q{w*.38:.0f} {h*.1:.0f} {w/2} {h*.4:.0f}v{h*.6:.0f}Z"/>'
o.append(f'<g fill="{STRAW}">'+arch(1198,612,72,104)+''.join(arch(x,y,14,28) for x,y in ((1128,446),(1162,446),(1306,408),(1340,408),(1214,474),(1244,474),(1306,460),(1340,460),(1128,500),(1162,500)))+f'</g><path fill="none" stroke="{ROSE}" stroke-width="4" d="M1112 520H1190M1288 482H1400M1068 540H1190M1276 540H1420"/></g>')

# ---- the bard boys
def boy(x,s,arm,hands,turban,coat,sash,extra=''):
    st=f'stroke="{PLUM}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
    limb=f'<path fill="none" stroke="{PLUM}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" d="{arm}"/><path fill="none" stroke="{coat}" stroke-width="9.5" stroke-linecap="round" stroke-linejoin="round" d="{arm}"/>'
    palms=''.join(f'<circle cx="{a}" cy="{b}" r="6" fill="{SKIN}" {st}/>' for a,b in hands)
    return f'''<g transform="translate({x} 636) scale({s})"><ellipse cy="2" rx="34" ry="6" fill="{PLUM}"/><g {st}>
<path fill="{SKIN}" d="M-14 0L-12 -40H-3L-4 0ZM4 0L3 -40H12L14 0Z"/><path fill="none" stroke="{turban}" stroke-width="6" d="M-15 -136C-26 -124 -22 -108 -28 -96"/><path fill="{SKIN}" d="M-6 -116H6V-98H-6Z"/>
<path fill="{coat}" d="M-14 -104C-20 -84 -24 -56 -30 -30C-10 -21 12 -21 30 -30C24 -56 20 -84 14 -104C6 -109 -6 -109 -14 -104Z"/><path fill="none" d="M0 -60L-2 -27M-10 -58L-15 -30M10 -58L15 -30"/><path fill="{sash}" d="M-21 -72C-8 -66 10 -66 21 -72L23 -62C10 -55 -8 -55 -23 -62Z"/>
<ellipse cy="-125" rx="16" ry="17" fill="{SKIN}"/><path fill="{turban}" d="M-19 -130C-25 -150 -8 -158 4 -156C20 -155 25 -141 19 -130C8 -138 -8 -138 -19 -130Z"/><path fill="none" d="M-14 -145C-2 -150 8 -146 17 -138"/></g>
<path stroke="{PLUM}" stroke-width="3" stroke-linecap="round" fill="none" d="M-9 -126q3 -4 6 0M4 -126q3 -4 6 0"/><ellipse cy="-115" rx="3.6" ry="4.6" fill="{PLUM}"/>{limb}{palms}{extra}</g>'''
fiddle=f'<path stroke="{PLUM}" stroke-width="10" stroke-linecap="round" d="M4 -72L58 -124"/><path stroke="{STRAW}" stroke-width="5" stroke-linecap="round" d="M4 -72L58 -124"/><circle cx="2" cy="-70" r="14" fill="{STRAW}" stroke="{PLUM}" stroke-width="3"/><path stroke="{PLUM}" stroke-width="3.5" stroke-linecap="round" d="M12 -114L46 -64"/><circle cx="40" cy="-106" r="6" fill="{SKIN}" stroke="{PLUM}" stroke-width="3"/>'
drum=f'<path fill="{STRAW}" stroke="{PLUM}" stroke-width="3" stroke-linejoin="round" d="M-25 -78H25L21 -44H-21Z"/><path fill="none" stroke="{PLUM}" stroke-width="2.5" d="M-23 -74L-11 -47L0 -75L11 -47L23 -74"/>'+''.join(f'<circle cx="{a}" cy="-79" r="6" fill="{SKIN}" stroke="{PLUM}" stroke-width="3"/>' for a in (-13,13))
o.append(boy(486,.96,'M-13 -97L-31 -78L-14 -66M13 -97L30 -90L40 -106',(),ROSE,BLUE,ROSE,fiddle))
o.append(boy(602,1.05,'M-13 -97L-36 -108L-48 -132M13 -97L36 -108L48 -132',((-50,-137),(50,-137)),GREEN,ROSE,STRAW))
o.append(boy(712,.9,'M-13 -97L-32 -86L-18 -78M13 -97L32 -86L18 -78',(),ROSE,GREEN,ROSE,drum))

# ---- footlights
o.append(f'<path fill="{PLUM}" d="M0 658H1600V700H0Z"/>')
for i in range(20):
    x=40+i*80; o.append(f'<path fill="{STRAW}" d="M{x-26} 692C{x-28} 658 {x-12} 646 {x} 646C{x+12} 646 {x+28} 658 {x+26} 692Z"/><path fill="none" stroke="{PLUM}" stroke-width="3" d="M{x} 652V690M{x-10} 656L{x-13} 690M{x+10} 656L{x+13} 690"/>')

# ---- curtain
def drape(side):
    x=(lambda v:v) if side<0 else (lambda v:1600-v)
    p=lambda pts:' '.join(c if isinstance(c,str) else f'{f(x(c[0]))} {f(c[1])}' for c in pts)
    d=p(['M',(-20,0),'H' if False else 'L',(400,0),'C',(392,150),(300,300),(196,392),'C',(214,420),(222,440),(214,458),'C',(238,540),(250,610),(246,668),'L',(-20,668),'Z'])
    g=f'<path fill="{PLUM}" transform="translate({-side*9} 5)" d="{d}"/><path fill="{GREEN}" d="{d}"/><g fill="none" stroke-linecap="round">'
    for k in range(7):
        t=k/6; top=20+350*t; w=5+5*((k*5)%3); col=FOLD if k%2 else DEEP
        g+=f'<path stroke="{col}" stroke-width="{w+4}" d="'+p(['M',(top,20),'C',(top*.98,160),(60+top*.62,300),(52+128*t,396)])+f'"/><path stroke="{col}" stroke-width="{w+2}" d="'+p(['M',(50+136*t,462),'C',(34+178*t,540),(16+212*t,600),(10+222*t,660)])+'"/>'
    return g+f'</g><path fill="{STRAW}" stroke="{PLUM}" stroke-width="4" d="'+p(['M',(-20,392),'C',(60,424),(150,420),(204,388),'L',(222,452),'C',(150,480),(60,480),(-20,452),'Z'])+'"/><path fill="none" stroke="'+ROSE+'" stroke-width="6" stroke-dasharray="14 12" d="'+p(['M',(-10,424),'C',(60,452),(150,450),(208,420)])+'"/>'
# the closed curtain: each half gathers towards its side when the page opens, and at rest it has no width (see poets/dwijendralal.css)
shut=f'<path fill="{GREEN}" d="M0 0H806V652H0Z"/><g fill="none" stroke-linecap="round">'+''.join(f'<path stroke="{FOLD if k%2 else DEEP}" stroke-width="{12+6*(k%3)}" d="M{28+k*50} 20C{20+k*50} 220 {38+k*50} 430 {28+k*50} 620"/>' for k in range(16))+f'</g><path fill="none" stroke="{STRAW}" stroke-width="16" stroke-dasharray="6 5" d="M0 644H806"/><path stroke="{PLUM}" stroke-width="5" d="M804 0V652"/>'
drapes='</g>'+''.join(f'<g filter="url(#dl1-cut)">{drape(side)}</g>' for side in (-1,1))+f'<g class="shut" transform="scale(0 1)">{shut}</g><g transform="translate(1600 0) scale(-1 1)"><g class="shut" transform="scale(0 1)">{shut}</g></g><g filter="url(#dl1-cut)">'
o.append(drapes)
n=8; w=1600/n
for i in range(n):
    x=i*w; d=f'M{f(x-6)} -10H{f(x+w+6)}V40C{f(x+w*.8)} 112 {f(x+w*.2)} 112 {f(x-6)} 40Z'
    o.append(f'<path fill="{GREEN}" stroke="{PLUM}" stroke-width="4" d="{d}"/><g fill="none" stroke="{FOLD}" stroke-width="7" stroke-linecap="round"><path d="M{f(x+w*.12)} 24C{f(x+w*.3)} 62 {f(x+w*.7)} 62 {f(x+w*.88)} 24"/></g><path fill="none" stroke="{DEEP}" stroke-width="7" stroke-linecap="round" d="M{f(x+w*.2)} 6C{f(x+w*.36)} 30 {f(x+w*.64)} 30 {f(x+w*.8)} 6"/><path fill="none" stroke="{STRAW}" stroke-width="15" stroke-dasharray="5 4" d="M{f(x+2)} 44C{f(x+w*.2)} 108 {f(x+w*.8)} 108 {f(x+w-2)} 44"/>')
for i in range(1,n): o.append(f'<path fill="{STRAW}" stroke="{PLUM}" stroke-width="3" d="M{f(i*w-9)} 22h18l-3 16l10 44h-32l10 -44Z"/>')
o.append('</g></svg>'); open(S+'/dl1_art.svg','w').write(''.join(o))

# ---- side picture: it follows the verses down, and the page stretches it to about twice its height
NS='vector-effect="non-scaling-stroke"'
o=[f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" fill="{PLUM}"/>']
# verse 1 and 2: moon, planets, stars
for _ in range(74):
    x,y=R.uniform(3,97),R.uniform(26,268); w=R.choice([1.3,1.9,2.8,4])
    if math.hypot(x-60,(y-86)*2)<34: continue
    o.append(f'<path fill="{R.choice([STRAW,STRAW,STRAW,ROSE,BLUE])}" d="M{f(x)} {f(y-w*.8)}L{f(x+w*.3)} {f(y-w*.15)}L{f(x+w)} {f(y)}L{f(x+w*.3)} {f(y+w*.15)}L{f(x)} {f(y+w*.8)}L{f(x-w*.3)} {f(y+w*.15)}L{f(x-w)} {f(y)}L{f(x-w*.3)} {f(y-w*.15)}Z"/>')
o.append(f'<path fill="{STRAW}" d="M66 72A26 13 0 1 0 84 93A21 10.5 0 1 1 66 72Z"/>')
for x,y,r,c in ((22,132,8,ROSE),(76,168,5.5,BLUE),(30,206,4,STRAW)): o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.5}" fill="{c}"/>')
o.append(f'<path {NS} fill="none" stroke="{STRAW}" stroke-width="3" d="M8 135C14 139 32 131 36 128"/>')
# verse 2: the night gathers into black clouds over a rose sky
o.append(f'<rect y="306" width="100" height="150" fill="{ROSE}"/><g fill="{PLUM}"><rect y="300" width="100" height="20"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.52:.1f}"/>' for x,y,r in ((4,310,20),(30,316,19),(55,308,21),(80,318,20),(100,308,17),(66,328,13),(18,330,11)))+'</g>')
o.append(f'<path {NS} fill="none" stroke="{HILL}" stroke-width="3" stroke-linecap="round" d="M8 314C12 306 24 306 28 313C32 307 41 308 43 314M62 318C66 310 77 311 80 317C83 312 91 312 93 318"/>')
o.append(f'<path fill="{STRAW}" d="M52 302L30 344L41 341L27 374L36 371L22 404L52 362L43 365L58 332L47 335Z"/><path {NS} fill="none" stroke="{PLUM}" stroke-width="2.5" stroke-linecap="round" d="'+''.join(f'M{x} {y}l-4 12' for x,y in ((72,344),(84,352),(92,340),(66,364),(79,374),(90,378),(12,350),(8,374)))+'"/>')
# verse 3: smoky hills, then rice with the river through it
o.append(f'<path fill="{HILL}" d="M0 432L16 410L34 428L58 396L78 424L100 404V462H0Z"/><path fill="{RICE}" d="M0 452C30 446 70 456 100 448V694H0Z"/>')
def bank(y):
    t=(y-450)/220; return 52+20*math.sin(t*6.6)*(1-t*.5), 2.5+13*t+52*max(0,(y-618)/74)**2.2
o.append(f'<path {NS} fill="none" stroke="{STRAW}" stroke-width="2.4" stroke-linecap="round" d="')
y=462
while y<692:
    x=R.uniform(0,6)
    while x<100:
        c,w=bank(y)
        if abs(x-c)>w+3: b=5.5*math.sin(x/17+y/19); o.append(f'M{f(x)} {f(y)}q{f(b*.2)} -5 {f(b)} -7')
        x+=R.uniform(5.2,7)
    y+=8.4
o.append('"/>')
ys=range(448,703,4); l=[(bank(y)[0]-bank(y)[1],y) for y in ys]; r=[(bank(y)[0]+bank(y)[1],y) for y in ys]
o.append(f'<path fill="{BLUE}" d="M'+'L'.join(f'{f(x)} {y}' for x,y in l+r[::-1])+f'Z"/><rect y="692" width="100" height="210" fill="{BLUE}"/>')
o.append(f'<path {NS} fill="none" stroke="{GREEN}" stroke-width="2.5" stroke-linecap="round" d="M46 604h12M50 626h16M40 646h14M58 660h14M30 678h16M62 684h18M8 696h12"/>')
# verse 4: the flowering tree, birds and bees
o.append(f'<path fill="{PLUM}" d="M44 900C48 866 46 842 40 816L20 774L25 772L43 806L45 770H53L54 800L74 778L78 782L57 818C54 846 56 874 64 900Z"/><g fill="{GREEN}">'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.55:.1f}"/>' for x,y,r in ((26,764,24),(50,744,27),(76,762,23),(17,775,15),(85,775,14),(50,770,24),(36,728,16),(66,726,16)))+'</g>')
n=0
while n<30:
    x,y=R.uniform(6,94),R.uniform(720,794)
    if not any(math.hypot(x-a,(y-b)/.55)<c-4 for a,b,c in ((26,764,24),(50,744,27),(76,762,23),(17,775,15),(85,775,14),(50,770,24),(36,728,16),(66,726,16))): continue
    c,m=R.choice([(ROSE,STRAW),(ROSE,STRAW),(STRAW,ROSE)]); n+=1
    o.append(f'<g transform="translate({f(x)} {f(y)}) scale(1 .5)"><g fill="{c}">'+''.join(f'<circle cx="{f(3*math.cos(k*1.2566))}" cy="{f(3*math.sin(k*1.2566))}" r="2.4"/>' for k in range(5))+f'</g><circle r="1.8" fill="{m}"/></g>')
for x,y,t in ((12,826,12),(82,832,-10),(26,852,-14),(74,866,16),(90,808,8),(10,874,6)):
    o.append(f'<g transform="translate({x} {y}) scale(1 .5) rotate({t})"><g fill="#fff" stroke="{PLUM}" stroke-width=".6"><ellipse cx="-1" cy="-4.4" rx="2.6" ry="4"/><ellipse cx="2.6" cy="-4" rx="2.3" ry="3.6"/></g><ellipse rx="6" ry="3.6" fill="{STRAW}" stroke="{PLUM}" stroke-width="1"/><path stroke="{PLUM}" stroke-width="1.6" d="M-1.6 -3.4V3.4M1.8 -3.4V3.4"/></g>')
# verse 5: the mother's feet, with the red dye on the soles, on the earth among fallen flowers
o.append(f'<path fill="{STRAW}" d="M0 896C26 888 70 900 100 892V1000H0Z"/>')
def foot(x,m): return (f'<g transform="translate({x} 948) scale({m} .52) rotate(5)" fill="{ROSE}"><path d="M-10 -34C-16 -18 -8 -4 -9 14C-11 34 -7 46 1 46C10 46 12 32 9 14C7 0 16 -12 13 -30C10 -42 -5 -44 -10 -34Z"/>'
    +''.join(f'<circle cx="{a}" cy="{b}" r="{c}"/>' for a,b,c in ((-9,-50,5.6),(-1,-54,4.2),(6,-52,3.6),(12,-47,3.2),(16.5,-40,2.8)))+f'<path fill="{STRAW}" d="M1 -28L5 -20L1 -12L-3 -20Z"/></g>')
o.append(foot(30,-1)+foot(70,1))
for x,y in ((8,914),(50,912),(92,918),(50,982),(7,972),(93,976)): o.append(f'<g transform="translate({x} {y}) scale(1 .5)"><g fill="{GREEN}">'+''.join(f'<circle cx="{f(3*math.cos(k*1.2566))}" cy="{f(3*math.sin(k*1.2566))}" r="2.4"/>' for k in range(5))+f'</g><circle r="1.8" fill="{ROSE}"/></g>')
# the curtain hem at the top
o.append(''.join(f'<path fill="{GREEN}" d="M{x-1} -2H{x+51}V8C{x+42} 25 {x+8} 25 {x-1} 8Z"/><path {NS} fill="none" stroke="{STRAW}" stroke-width="7" stroke-dasharray="3 3" d="M{x} 9C{x+9} 25 {x+41} 25 {x+50} 9"/>' for x in (0,50)))
o.append('</svg>'); open(S+'/dl1_side.svg','w').write(''.join(o))

# ---- small piece: a singing doyel, black and white, that goes down with the reader
ST=f'stroke="{PLUM}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
body='M66 -26C62 -40 42 -44 32 -32C22 -20 -2 -18 -18 -2L-52 -30L-62 -22L-34 12C-26 34 2 42 24 30C42 20 46 2 50 -8C60 -10 66 -16 66 -26Z'
open(S+'/dl1_bird.svg','w').write(f'''<svg viewBox="-72 -58 168 118"><path d="{body}M62 -30L88 -42L68 -24L86 -14L60 -18" fill="{STRAW}" stroke="{STRAW}" stroke-width="11" stroke-linejoin="round"/><path fill="none" stroke="{STRAW}" stroke-width="10" stroke-linecap="round" d="M2 34V52M18 32V52"/>
<path fill="none" stroke="{PLUM}" stroke-width="3.5" stroke-linecap="round" d="M2 34V52M18 32V52M-5 53H9M11 53H25"/><path fill="{PLUM}" {ST} d="{body}"/><path fill="{PLUM}" d="M60 -33L88 -42L66 -26ZM62 -24L86 -14L58 -17Z"/>
<path fill="#fff" d="M-26 14C-16 34 6 38 24 27C36 20 42 8 44 -2C28 12 -4 20 -26 14Z"/><path fill="#fff" d="M-14 0C0 -12 18 -10 26 -4C14 0 -2 4 -14 0Z"/><path fill="#fff" d="M-48 -22L-28 0L-32 2L-54 -20Z"/><circle cx="50" cy="-28" r="4" fill="{STRAW}"/><circle cx="51" cy="-28" r="1.8" fill="{PLUM}"/></svg>''')
