"""Draw the pictures of Nazrul's amar-hate-kali-mukhe-kali: nz9_art, nz9_side, nz9_drop.

A child's open exercise book. On the left page the letters ম and ক are written large in red, the gramophone
record is a great blot of ink under them, and the child's inky hands have left their prints. On the right page
are times tables in black, which run down the page like tears and turn into rain. Everything a phone shows of
the header, the left page, holds the letters, the record and the hands. Beyond the book is
what the Mother writes on: the sky, the leaves of the forest and the sea.
python3 tools/art/ink_and_letters.py <output folder> <font file>
The letters are taken from Anek Bangla (SIL Open Font License, github.com/google/fonts, ofl/anekbangla),
made static at weight 800 and width 100, because a hand-drawn ক or ম would look wrong to a Bengali reader.
"""
import math,random,sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
S,FONT=sys.argv[1],TTFont(sys.argv[2]); R=random.Random(1942); f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'); K='#12100f'; W='#e4e2db'; RED='#c4161f'
rough=lambda i,s,q=.035,d=3:f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="{q}" numOctaves="2" seed="{d}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
BX,BY,BW,BH=50,96,410,470   # the left page; the right page sits beside it
LX,LY,LR=262,398,122        # the record, as a blot of ink on the left page, below the two letters

def letters(text,size,x,y):
    """Outlines of the font's letters, baseline at y, as one path."""
    gs=FONT.getGlyphSet(); cmap=FONT.getBestCmap(); s=size/FONT['head'].unitsPerEm; out=[]
    for ch in text:
        if ch==' ': x+=size*.32; continue
        g=cmap[ord(ch)]; pen=SVGPathPen(gs); gs[g].draw(TransformPen(pen,(s,0,0,-s,x,y))); out.append(pen.getCommands()); x+=FONT['hmtx'][g][0]*s
    return ' '.join(out),x

def grooves(r,label):
    out=[]; q=r-9
    while q>label+7:
        c=2*math.pi*q; m=[]; tot=0
        while tot<.95:
            a,b=R.uniform(.05,.18),R.uniform(.02,.07); m+=[a,b]; tot+=a+b
        out.append(f'<circle r="{f(q)}" stroke-width="{f(R.uniform(1.3,2.8))}" stroke-dasharray="{" ".join(f(v*c) for v in m)}" stroke-dashoffset="{f(R.uniform(0,c))}"/>'); q-=R.uniform(8,12)
    return ''.join(out)

def handprint(x,y,turn,size):
    """A small child's hand pressed flat in ink: a palm and five fingers."""
    fingers=''.join(f'<path d="M{a} {b}L{c} {d}" stroke-width="{w}"/>' for a,b,c,d,w in ((-22,-18,-34,-56,13),(-8,-24,-11,-66,14),(6,-24,9,-68,14),(19,-20,28,-60,13),(26,4,52,-14,13)))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({size})"><ellipse cx="0" cy="0" rx="30" ry="32" fill="{K}"/><g stroke="{K}" stroke-linecap="round">{fingers}</g></g>'

def drip(x,y,length,width):
    """Ink running down from a mark, thinning and ending in a drop."""
    return f'<path d="M{f(x-width/2)} {f(y)}C{f(x-width/2)} {f(y+length*.5)} {f(x-width*.25)} {f(y+length*.8)} {f(x-width*.3)} {f(y+length)}A{f(width*.42)} {f(width*.42)} 0 1 0 {f(x+width*.3)} {f(y+length)}C{f(x+width*.25)} {f(y+length*.8)} {f(x+width/2)} {f(y+length*.5)} {f(x+width/2)} {f(y)}Z" fill="{K}"/>'

def leaf(x,y,turn,size):
    veins=''.join(f'<path d="M0 {f(-t)}L{f(s*.34)} {f(-t-14)}M0 {f(-t)}L{f(-s*.34)} {f(-t-14)}" />' for t,s in ((30,70),(62,80),(94,78),(126,64),(156,42)))
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({size})"><path d="M0 0C-52 -40 -58 -130 0 -200C58 -130 52 -40 0 0Z" fill="{K}" stroke="{W}" stroke-width="7" stroke-linejoin="round"/><g fill="none" stroke="{W}" stroke-width="4" stroke-linecap="round"><path d="M0 8V-178"/>{veins}</g></g>'

def star(x,y,w): return f'<path d="M{f(x)} {f(y-w)}L{f(x+w*.25)} {f(y-w*.25)}L{f(x+w)} {f(y)}L{f(x+w*.25)} {f(y+w*.25)}L{f(x)} {f(y+w)}L{f(x-w*.25)} {f(y+w*.25)}L{f(x-w)} {f(y)}L{f(x-w*.25)} {f(y-w*.25)}Z"/>'

# header picture
o=[f'<svg viewBox="0 0 1600 600" preserveAspectRatio="xMinYMid slice"><defs>{rough("nz9-cut",5)}{rough("nz9-fine",2.5,.05,5)}</defs><rect width="1600" height="600" fill="{K}"/>']
# what the Mother writes on: the sky, the leaves of the forest, the sea
stars=''.join(star(R.uniform(930,1590),R.uniform(28,210),R.choice((6,8,10,14,20))) for _ in range(38))
o.append(f'<g filter="url(#nz9-cut)" fill="{W}">{stars}</g>')
leaves=''.join(leaf(x,y,t,s) for x,y,t,s in ((975,470,-28,1.05),(1060,455,-8,1.25),(1160,470,14,1.1),(1250,450,-18,1.3),(1350,468,8,1.15),(1440,452,-12,1.3),(1535,470,20,1.1),(1600,460,-6,1.2)))
o.append(f'<g filter="url(#nz9-cut)">{leaves}</g>')
waves=[]
for row in range(6):
    y=486+row*21; ph=R.uniform(0,40); pts=[]
    for i in range(0,121):
        x=905+i*6; pts.append(f'{f(x)} {f(y+6*math.sin((x+ph)/30*math.pi)+2*math.sin((x+ph)/11))}')
    waves.append(f'<path d="M{"L".join(pts)}" stroke-width="{f(5-row*.45)}"/>')
o.append(f'<g filter="url(#nz9-cut)" fill="none" stroke="{W}" stroke-linecap="round"><rect x="900" y="478" width="700" height="122" fill="{K}" stroke="none"/>{"".join(waves)}</g>')
# the exercise book, tilted a little
rules=''.join(f'<path d="M{BX+8} {y}H{BX+BW-8}M{BX+BW+18} {y}H{BX+2*BW+2}"/>' for y in range(BY+64,BY+BH-10,34))
book=(f'<path d="M{BX} {BY}L{BX+BW} {BY+8}L{BX+BW} {BY+BH+4}L{BX+6} {BY+BH}Z" fill="{W}" stroke="{K}" stroke-width="6"/>'
      f'<path d="M{BX+BW+10} {BY+8}L{BX+2*BW+10} {BY-2}L{BX+2*BW+4} {BY+BH-6}L{BX+BW+10} {BY+BH+4}Z" fill="{W}" stroke="{K}" stroke-width="6"/>'
      f'<g fill="none" stroke="{K}" stroke-width="2">{rules}</g>'
      f'<g fill="none" stroke="{RED}" stroke-width="3"><path d="M{BX+46} {BY+4}V{BY+BH-2}M{BX+BW+56} {BY+6}V{BY+BH}"/></g>'
      f'<path d="M{BX+BW+5} {BY+8}V{BY+BH+4}" stroke="{K}" stroke-width="10"/>')
splash=''.join(f'<circle cx="{f(LX+(LR+d)*math.cos(a))}" cy="{f(LY+(LR+d)*math.sin(a))}" r="{f(r)}" fill="{K}"/>' for a,d,r in ((R.uniform(0,2*math.pi),R.uniform(4,40),R.uniform(3,13)) for _ in range(26)))
runs=''.join(drip(LX+dx,LY+math.sqrt(LR*LR-dx*dx)-6,R.uniform(40,110),R.uniform(12,22)) for dx in (-96,-40,18,70,112))
record=(f'<g transform="translate({LX} {LY})"><g class="record" style="transform-origin:0 0"><circle r="{LR}" fill="{K}"/>'
        f'<g fill="none" stroke="{W}">{grooves(LR,40)}</g><circle r="40" fill="{RED}"/><circle r="6" fill="{W}"/></g></g>')
hands=handprint(104,526,-14,.9)+handprint(420,520,16,.8)+handprint(838,520,22,.85)
# the two letters on lines of their own, in quotation marks as the song has them, so that they never read as the word কম
ma,_=letters('‘ম’',100,BX+66,BY+142); ka,_=letters('‘ক’',100,BX+226,BY+142)
sums=''.join(letters(t,50,BX+BW+76,y)[0]+' ' for t,y in (('২ × ৩ = ৬',BY+142),('৪ × ৫ = ২০',BY+226),('৭ × ৮ = ৫৬',BY+310),('৯ × ৯ = ৮১',BY+394)))
tears=''.join(drip(x,BY+402,R.uniform(30,56),R.uniform(8,12)) for x in (BX+BW+92,BX+BW+190,BX+BW+300))
o.append(f'<g filter="url(#nz9-cut)" transform="rotate(-3 470 330)">{book}<path d="{ka} {ma}" fill="{RED}" filter="url(#nz9-fine)"/><path d="{sums}" fill="{K}"/>{tears}{runs}{splash}{record}{hands}</g>')
# the tears run off the page and fall as rain
rain=''.join(f'<path d="M{f(x)} {f(y)}l-4 {f(l)}"/>' for x,y,l in ((R.uniform(500,900),R.uniform(560,590),R.uniform(10,26)) for _ in range(30)))
o.append(f'<g filter="url(#nz9-cut)" stroke="{W}" stroke-width="3" stroke-linecap="round">{rain}</g></svg>')
open(S+'/nz9_art.svg','w').write(''.join(o))

# side picture: a ruled page with red letters, ink running down it into rain, then leaves, then the sea
o=[f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" fill="{K}"/><rect x="10" width="80" height="236" fill="{W}"/><g fill="none" stroke-linecap="round" stroke-linejoin="round">']
o.append(''.join(f'<path vector-effect="non-scaling-stroke" stroke="{K}" stroke-width="1.5" d="M12 {y}H88"/>' for y in range(26,236,21)))
o.append(f'<path vector-effect="non-scaling-stroke" stroke="{RED}" stroke-width="2.5" d="M24 0V236"/>')
for i,y in enumerate(range(20,222,21)):
    x=32+R.uniform(0,10); pts=[(x+k*5,y+(3 if k%2 else -3)+R.uniform(-1,1)) for k in range(R.randint(5,10))]
    o.append(f'<path vector-effect="non-scaling-stroke" stroke="{RED if i%3==0 else K}" stroke-width="3" d="M{"L".join(f"{f(a)} {f(b)}" for a,b in pts)}"/>')
for x in (30,52,74):
    o.append(f'<path vector-effect="non-scaling-stroke" stroke="{K}" stroke-width="5" d="M{x} {f(R.uniform(150,200))}V236"/>')
for i in range(70):
    y=R.uniform(244,560); x=R.uniform(10,90); depth=(y-240)/320
    o.append(f'<path vector-effect="non-scaling-stroke" stroke="{W}" stroke-width="{f(2+2*depth)}" d="M{f(x)} {f(y)}l-1.5 {f(8+18*depth)}"/>')
for y,x,s in ((610,34,1),(650,66,1.1),(700,30,1.15),(742,62,1.05),(784,38,.95)):
    w=16*s
    o.append(f'<path vector-effect="non-scaling-stroke" stroke="{W}" stroke-width="3" d="M{x} {y+30}C{f(x-w)} {y+16} {f(x-w)} {y-14} {x} {y-30}C{f(x+w)} {y-14} {f(x+w)} {y+16} {x} {y+30}ZM{x} {y+36}V{y-24}M{x} {y-6}L{f(x+w*.6)} {y-16}M{x} {y-6}L{f(x-w*.6)} {y-16}M{x} {y+10}L{f(x+w*.6)} {y}M{x} {y+10}L{f(x-w*.6)} {y}"/>')
for y in range(828,1000,13):
    ph=R.uniform(0,10); pts=[(x,y+3*math.sin((x+ph)/8*math.pi)) for x in range(0,101,4)]
    o.append(f'<path vector-effect="non-scaling-stroke" stroke="{W}" stroke-width="{f(2+(y-828)/60)}" d="M{"L".join(f"{f(a)} {f(b)}" for a,b in pts)}"/>')
o.append('</g></svg>'); open(S+'/nz9_side.svg','w').write(''.join(o))

# small piece: a drop of ink, which is also a tear
open(S+'/nz9_drop.svg','w').write(f'<svg viewBox="-50 -50 100 100"><path d="M0 -44C12 -22 30 -2 30 16A30 30 0 1 1 -30 16C-30 -2 -12 -22 0 -44Z" fill="{K}" stroke="{W}" stroke-width="4" stroke-linejoin="round"/><path d="M-16 12C-17 22 -11 30 -2 33" fill="none" stroke="{W}" stroke-width="4" stroke-linecap="round"/><circle cx="14" cy="22" r="4" fill="{RED}"/></svg>')
