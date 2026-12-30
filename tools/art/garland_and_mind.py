"""Draw the pictures of Nazrul's amar-aponar-cheye-apon-je-jon: nz8_art, nz8_side, nz8_flower.

A man's head in profile, and inside it the sky of his mind: the gramophone record as the moon, a chakor
flying up to drink its light, stars. Outside are the tamal trees, a dark cloud, a bolt of lightning that
stands still, and a pied crested cuckoo calling for rain that does not fall. The garland he made for his
beloved hangs round his own neck.
python3 tools/art/garland_and_mind.py <output folder>
"""
import math,random,sys
S=sys.argv[1]; R=random.Random(1924); f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'); K='#12100f'; W='#e4e2db'; RED='#c4161f'
rough=lambda i,s,q=.035,d=3:f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="{q}" numOctaves="2" seed="{d}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
MX,MY,MR=392,212,128  # the record, as the moon inside his head

def star(x,y,w): return f'<path d="M{f(x)} {f(y-w)}L{f(x+w*.3)} {f(y-w*.3)}L{f(x+w)} {f(y)}L{f(x+w*.3)} {f(y+w*.3)}L{f(x)} {f(y+w)}L{f(x-w*.3)} {f(y+w*.3)}L{f(x-w)} {f(y)}L{f(x-w*.3)} {f(y-w*.3)}Z"/>'

def grooves(r,label,cx,cy):
    out=[]; q=r-10
    while q>label+8:
        c=2*math.pi*q; m=[]; tot=0
        while tot<.96:
            a,b=R.uniform(.05,.2),R.uniform(.015,.07); m+=[a,b]; tot+=a+b
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{f(q)}" stroke-width="{f(R.uniform(1.3,3.4))}" stroke-dasharray="{" ".join(f(v*c) for v in m)}" stroke-dashoffset="{f(R.uniform(0,c))}"/>'); q-=R.uniform(8,11)
    return ''.join(out)

def flower(x,y,s,turn=0):
    """One garland flower: five red petals round a white heart."""
    petals=''.join(f'<ellipse cx="0" cy="{f(-9*s)}" rx="{f(6.5*s)}" ry="{f(9.5*s)}" transform="rotate({turn+k*72})"/>' for k in range(5))
    return f'<g transform="translate({f(x)} {f(y)})"><g fill="{RED}" stroke="{K}" stroke-width="{f(2.4*s)}">{petals}</g><circle r="{f(5.2*s)}" fill="{W}" stroke="{K}" stroke-width="{f(2*s)}"/></g>'

# The outline of his head, facing left: crown, back, nape, then down the face from brow to throat.
HEAD=('M384 34C500 30 604 104 610 214C614 292 588 342 566 392C552 430 552 520 560 620'
      'L300 620C302 560 300 500 276 466C254 436 214 420 186 408C166 400 168 378 172 362'
      'C150 360 140 346 146 334C136 328 134 316 144 308C126 302 120 290 132 280'
      'C112 274 100 264 110 252C126 232 150 214 156 196C160 150 176 106 212 80C256 48 320 34 384 34Z')

o=[f'<svg viewBox="0 0 1600 600" preserveAspectRatio="xMinYMid slice"><defs>{rough("nz8-cut",6)}<clipPath id="nz8-mind"><path d="{HEAD}"/></clipPath></defs><rect width="1600" height="600" fill="{K}"/>']
# outside: ground cut in short strokes
ground=''.join(f'<path d="M{f(x)} {f(y)}h{f(w)}" stroke-width="{f(t)}"/>' for x,y,w,t in ((R.uniform(640,1600),R.uniform(540,592),R.uniform(20,110),R.uniform(2,5)) for _ in range(80)))
o.append(f'<g filter="url(#nz8-cut)" stroke="{W}" stroke-linecap="round">{ground}</g>')
# the dark cloud, heavy and dry: white with black cuts, nothing falling from it
cloud='M880 210C850 206 836 170 866 152C858 110 902 88 940 104C960 58 1030 50 1060 90C1090 40 1180 40 1206 94C1244 62 1316 74 1326 122C1370 104 1430 126 1428 170C1470 172 1490 214 1456 230C1300 244 1040 240 880 210Z'
cuts=''.join(f'<path d="M{f(x)} {f(y)}c{f(w*.25)} -8 {f(w*.5)} 8 {f(w*.75)} 0s{f(w*.2)} 6 {f(w*.25)} 0"/>' for x,y,w in ((R.uniform(900,1380),R.uniform(120,224),R.uniform(40,90)) for _ in range(26)))
o.append(f'<g filter="url(#nz8-cut)"><path d="{cloud}" fill="{W}"/><g fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round">{cuts}</g></g>')
# lightning that stands still: one red bolt from the cloud to the ground
bolt='M1150 228L1172 228L1150 330L1182 330L1146 430L1172 430L1128 560L1138 446L1112 446L1140 344L1110 344Z'
o.append(f'<g filter="url(#nz8-cut)"><path d="{bolt}" fill="{RED}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/></g>')

def tree(x,base,h,crown,leafy):
    """A tamal or piyal tree: a dark trunk and a crown of round white masses cut with leaf marks."""
    t=f'<path d="M{x-12} {base}C{x-8} {base-h*.4} {x-14} {base-h*.75} {x-4} {base-h}L{x+6} {base-h}C{x+14} {base-h*.75} {x+10} {base-h*.4} {x+16} {base}Z" fill="{W}"/>'
    blobs=[]; marks=[]
    for _ in range(leafy):
        a=R.uniform(0,2*math.pi); d=R.uniform(0,crown*.75); bx,by=x+d*math.cos(a)*1.25,base-h-crown*.2+d*math.sin(a)*.8; r=R.uniform(crown*.32,crown*.5)
        blobs.append(f'<circle cx="{f(bx)}" cy="{f(by)}" r="{f(r)}"/>')
        for _ in range(4):
            u=R.uniform(0,2*math.pi); v=R.uniform(.2,.8)*r; lx,ly=bx+v*math.cos(u),by+v*math.sin(u)
            marks.append(f'<path d="M{f(lx)} {f(ly)}l{f(R.uniform(8,14))} {f(R.uniform(-6,6))}"/>')
    return t+f'<g fill="{W}">{"".join(blobs)}</g><g fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round">{"".join(marks)}</g>'
o.append(f'<g filter="url(#nz8-cut)">{tree(790,566,250,110,14)}{tree(1480,566,190,90,11)}{tree(1010,566,120,62,8)}</g>')
# the pied crested cuckoo on a branch of the near tamal, crest up, beak open to the cloud
cuckoo=f'''<g transform="translate(856 300) rotate(-24)" stroke="{K}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
<path d="M-70 26L-150 58L-142 74L-62 42Z" fill="{K}" stroke="{W}" stroke-width="3"/>
<path d="M-74 20C-60 -14 -10 -26 22 -18C40 -40 70 -40 82 -22L104 -32L90 -12L108 -6L84 -2C80 20 44 40 0 40C-36 40 -66 36 -74 20Z" fill="{W}"/>
<path d="M-64 14C-46 -10 -6 -16 20 -10C6 6 -30 20 -64 14Z" fill="{K}"/>
<path d="M30 -24C34 -50 50 -62 60 -66C56 -54 58 -44 64 -38" fill="{K}" stroke="{W}" stroke-width="3"/>
<circle cx="66" cy="-20" r="5" fill="{K}" stroke="none"/></g>'''
o.append(f'<g filter="url(#nz8-cut)"><path d="M796 386C830 366 872 352 934 346L936 356C876 364 836 378 800 398Z" fill="{W}"/>{cuckoo}</g>')
# his head: black with a thick white edge
o.append(f'<g filter="url(#nz8-cut)"><path d="{HEAD}" fill="{K}" stroke="{W}" stroke-width="11" stroke-linejoin="round"/></g>')
# inside the head: stars, the record as the moon, and the chakor flying up to it
inside=[f'<g clip-path="url(#nz8-mind)"><g fill="{W}" filter="url(#nz8-cut)">']
for _ in range(40):
    x,y=R.uniform(170,600),R.uniform(50,440)
    if math.hypot(x-MX,y-MY)>MR+22 and not (220<x<420 and 300<y<470): inside.append(star(x,y,R.choice([4,5,7,9])))
inside.append('</g>')
inside.append(f'<g class="record" style="transform-origin:{MX}px {MY}px"><circle cx="{MX}" cy="{MY}" r="{MR}" fill="{W}"/><g fill="none" stroke="{K}">{grooves(MR,40,MX,MY)}</g><circle cx="{MX}" cy="{MY}" r="40" fill="{RED}" stroke="{K}" stroke-width="5"/><circle cx="{MX}" cy="{MY}" r="31" fill="none" stroke="{W}" stroke-width="2.5"/><circle cx="{MX}" cy="{MY}" r="5" fill="{K}"/></g>')
chakor=f'''<g transform="translate(318 392) rotate(-52) scale(1.05)" stroke="{K}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
<path d="M-50 4L-82 -10L-80 10L-74 14L-50 18Z" fill="{W}"/>
<path d="M-18 -26C-44 -54 -40 -92 -8 -112L-2 -94L8 -100L8 -80L18 -84L16 -62L28 -62L24 -32Z" fill="{W}"/><path d="M-16 -46C-6 -50 6 -46 14 -40M-20 -66C-8 -72 4 -66 10 -56M-18 -86C-10 -90 -2 -86 2 -78" fill="none" stroke-width="3"/>
<path d="M-54 8C-52 -22 -22 -36 14 -32C34 -30 46 -20 50 -8C54 8 40 26 6 28C-24 30 -54 26 -54 8Z" fill="{W}"/>
<circle cx="58" cy="-24" r="17" fill="{W}"/>
<path d="M72 -30L90 -24L72 -18Z" fill="{RED}" stroke-width="3"/>
<path d="M74 -28C64 -30 54 -30 48 -22C42 -12 44 -2 52 4" fill="none" stroke-width="5"/><circle cx="62" cy="-27" r="3.4" fill="{K}" stroke="none"/>
<path d="M-26 6C-22 14 -22 20 -26 24M-12 8C-8 16 -8 22 -12 27M2 8C6 16 6 22 2 27" fill="none" stroke-width="3.5"/>
<path d="M-4 28L-8 44L-18 48M10 26L10 44L0 50" fill="none" stroke="{RED}" stroke-width="6"/></g>'''
inside.append(f'<g filter="url(#nz8-cut)">{chakor}</g></g>')
o.append(''.join(inside))
# his eye, open, looking down at the garland
o.append(f'<g filter="url(#nz8-cut)" stroke="{W}" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M168 228C180 218 200 218 212 230" stroke-width="6"/><path d="M168 230C182 244 202 246 214 232" stroke-width="5"/><circle cx="186" cy="238" r="6" fill="{W}" stroke="none"/><path d="M162 204C178 194 200 194 216 202" stroke-width="7"/></g>')
# the garland, round his own neck
pts=[]
for i in range(19):
    t=i/18; a=math.pi*(1.05-1.1*t)
    pts.append((428+150*math.cos(a)+R.uniform(-2,2),470+118*math.sin(a)*(1 if math.sin(a)>0 else .25)+R.uniform(-2,2)))
string='M'+'L'.join(f'{f(x)} {f(y)}' for x,y in pts)
o.append(f'<g filter="url(#nz8-cut)"><path d="{string}" fill="none" stroke="{W}" stroke-width="4"/>{"".join(flower(x,y,1.15,R.uniform(0,72)) for x,y in pts)}</g></svg>')
open(S+'/nz8_art.svg','w').write(''.join(o))

# side picture: a dry night, then the cloud and the still lightning, then the garland being strung to the end
o=[f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" fill="{K}"/><g fill="{W}">']
for _ in range(40):
    x,y=R.uniform(8,92),R.uniform(10,300); w=R.choice([1.4,2,2.8])
    o.append(f'<path d="M{f(x)} {f(y-w*1.6)}L{f(x+w*.35)} {f(y-.5)}L{f(x+w)} {f(y)}L{f(x+w*.35)} {f(y+.5)}L{f(x)} {f(y+w*1.6)}L{f(x-w*.35)} {f(y+.5)}L{f(x-w)} {f(y)}L{f(x-w*.35)} {f(y-.5)}Z"/>')
o.append('</g>')
# the cloud: a heavy mass of round billows, drawn flat so that they look round once the picture is stretched
blobs=[]
for _ in range(120):
    y=R.uniform(330,462); x=R.uniform(-4,104); rx=R.uniform(12,22)*(1-.35*(y-330)/132)
    blobs.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx*.27)}"/>')
o.append(f'<g fill="{W}">{"".join(blobs)}</g>')
o.append(''.join(f'<path vector-effect="non-scaling-stroke" d="M{f(x)} {f(y)}q4 -1.2 8 0t8 0" fill="none" stroke="{K}" stroke-width="3" stroke-linecap="round"/>' for x,y in ((R.uniform(4,80),R.uniform(338,450)) for _ in range(16))))
o.append(f'<path d="M46 462L56 462L47 530L60 530L44 600L54 600L38 664L42 606L32 606L44 536L32 536Z" fill="{RED}"/>')
# the garland string winds down and the flowers crowd closer towards the end
pts=[(50+30*math.sin(t*9.5)*min(1,(1-t)*4+.2),690+300*t) for t in [i/240 for i in range(241)]]
o.append(f'<path vector-effect="non-scaling-stroke" d="M{"L".join(f"{f(x)} {f(y)}" for x,y in pts)}" fill="none" stroke="{W}" stroke-width="2.5"/>')
fl=[]; t=0
while t<1:
    x,y=50+30*math.sin(t*9.5)*min(1,(1-t)*4+.2),690+300*t
    fl.append(f'<g transform="translate({f(x)} {f(y)})"><g fill="{RED}">{"".join(f"""<ellipse cx="{f(4*math.cos(k*1.2566))}" cy="{f(1.5*math.sin(k*1.2566))}" rx="3.4" ry="1.6"/>""" for k in range(5))}</g><ellipse rx="2" ry=".9" fill="{W}"/></g>')
    t+=.085-.07*t
o.append(''.join(fl)+'</svg>'); open(S+'/nz8_side.svg','w').write(''.join(o))

# small piece: one flower of the garland
open(S+'/nz8_flower.svg','w').write(f'<svg viewBox="-50 -50 100 100">{flower(0,0,2.45,10)}</svg>')
