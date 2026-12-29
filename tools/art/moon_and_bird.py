"""Draw the pictures of Nazrul's kholo-kholo-go-duar: nz4_art, nz4_side, nz4_moon.

python3 tools/art/moon_and_bird.py <output folder>
"""
import math,random,sys
S=sys.argv[1]; R=random.Random(1929); f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'); K='#12100f'; W='#e4e2db'; RED='#c4161f'
rough=lambda i,s,q=.035,d=3:f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="{q}" numOctaves="2" seed="{d}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
mx,my,mr,sea=1090,300,262,430
def star(x,y,w): return f'<path d="M{f(x)} {f(y-w)}l{f(w*.35)} {f(w*.65)} {f(w*.9)} {f(w*.35)} {f(-w*.9)} {f(w*.35)} {f(-w*.35)} {f(w)} {f(-w*.35)} {f(-w)} {f(-w*.9)} {f(-w*.35)} {f(w*.9)} {f(-w*.35)}Z"/>'
def wave(y,x0,x1,A,per,ph,th,step=12):
    n=int((x1-x0)/step); xs=[x0+(x1-x0)*i/n for i in range(n+1)]; e=lambda i:min(1,min(i,n-i)/4)
    up=[(x,y+A*math.sin(x/per+ph)-th*e(i)*(.55+.45*math.sin(x/per+ph+1))) for i,x in enumerate(xs)]; dn=[(x,y+A*math.sin(x/per+ph)+th*.4*e(i)) for i,x in reversed(list(enumerate(xs)))]
    return '<path d="M'+'L'.join(f'{f(a)} {f(b)}' for a,b in up+dn)+'Z"/>'
o=[f'<svg viewBox="0 0 1600 600" preserveAspectRatio="xMinYMid slice"><defs>{rough("nz4-cut",6)}<clipPath id="nz4-sky"><rect width="1600" height="{sea}"/></clipPath></defs><rect width="1600" height="600" fill="{K}"/><g fill="{W}" filter="url(#nz4-cut)">']
for _ in range(80):
    x,y=R.uniform(0,1600),R.uniform(0,sea-40)
    if math.hypot(x-mx,y-my)>mr+30 and not (120<x<760 and y>60): o.append(star(x,y,R.choice([3,4,5,8])))
o.append('</g>')
# the moon is a record
o.append(f'<g clip-path="url(#nz4-sky)"><g class="record" style="transform-origin:{mx}px {my}px"><circle cx="{mx}" cy="{my}" r="{mr}" fill="{W}"/><g fill="none" stroke="{K}">')
q=mr-12
while q>96:
    c=2*math.pi*q; m=[]; tot=0
    while tot<.97:
        a,b=R.uniform(.05,.2),R.uniform(.012,.07); m+= [a,b]; tot+=a+b
    o.append(f'<circle cx="{mx}" cy="{my}" r="{f(q)}" stroke-width="{f(R.uniform(1.2,3.6))}" stroke-dasharray="{" ".join(f(v*c) for v in m)}" stroke-dashoffset="{f(R.uniform(0,c))}"/>'); q-=R.uniform(8,11)
o.append(f'</g><circle cx="{mx}" cy="{my}" r="84" fill="{RED}" stroke="{K}" stroke-width="5"/><circle cx="{mx}" cy="{my}" r="70" fill="none" stroke="{W}" stroke-width="2.5"/><circle cx="{mx}" cy="{my}" r="7" fill="{K}"/></g></g>')
# the tide of moonlight
o.append(f'<g fill="{W}" filter="url(#nz4-cut)">')
y=sea+3; k=0
while y<606:
    d=(y-sea)/170; spread=mr*(.95-.25*d)+R.uniform(-30,30)
    o.append(wave(y,mx-spread,mx+spread,3+4*d,38+30*d,k*1.7,4+9*d)); 
    for side in (-1,1):
        x=mx+side*(spread+40)
        while 0<x<1600:
            L=R.uniform(60,200)*(1+d); a,b=sorted((x,x+side*L)); o.append(wave(y+R.uniform(-3,3),max(-10,a),min(1610,b),2+4*d,34+30*d,R.uniform(0,6),1.6+4*d)); x+=side*(L+R.uniform(40,170))
    y+=11+13*d; k+=1
o.append('</g>')
# branch and bird
leaf=lambda x,y,s,r:f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M0 0C22 -30 70 -34 112 -4C70 22 24 24 0 0Z"/><path d="M8 -1C40 -8 70 -8 100 -4M34 -6L46 -18M56 -7L68 -19M36 -5L50 8M58 -6L72 6" fill="none" stroke="{K}" stroke-width="3"/></g>'
o.append(f'<g fill="{W}" filter="url(#nz4-cut)"><path d="M-20 432C90 420 210 416 330 400C430 386 520 372 640 330L644 338C530 388 440 408 340 422C220 440 100 446 -20 462Z"/><path d="M150 424C170 380 176 340 160 290L170 288C190 340 188 384 172 424Z"/>')
for a in ((160,292,1,-112),(168,330,.9,-20),(158,340,.95,-160),(60,434,1,24),(20,440,.9,-150),(520,376,.9,24),(600,350,1,-38),(640,334,1.05,-6),(560,364,.8,-74),(250,414,.85,38)): o.append(leaf(*a))
o.append('</g>')
bars=''.join(f'<path d="M{f(300+i*13-j*9)} {f(258+i*4+j*25)}q12 9 24 0"/>' for j in range(5) for i in range(5-j//2))
tail=''.join(f'<path d="M{f(262-i*11)} {f(402+i*24)}L{f(296-i*12)} {f(410+i*24)}"/>' for i in range(5))
o.append(f'''<g filter="url(#nz4-cut)" stroke="{K}" stroke-linejoin="round" stroke-linecap="round"><path d="M250 392L186 556L226 566L300 408Z" fill="{W}" stroke-width="7"/><g fill="none" stroke-width="7">{tail}</g>
<path d="M238 380C206 306 246 222 318 192C322 140 372 108 424 126L506 70L468 134L520 156L446 172C450 256 416 342 330 396C296 410 256 408 238 380Z" fill="{W}" stroke-width="7"/>
<path d="M468 134L440 142L446 172" fill="{RED}" stroke-width="5"/><path d="M506 70L468 134L440 142" fill="none" stroke-width="5"/>
<path d="M262 250C310 236 340 276 322 330C304 372 268 388 246 380C232 340 236 280 262 250Z" fill="{K}" stroke-width="4"/><g fill="none" stroke="{W}" stroke-width="5"><path d="M264 272C292 268 308 290 300 322M258 298C280 296 290 314 284 344M252 326C266 326 272 342 268 364"/></g>
<g fill="none" stroke-width="4.5" transform="translate(44 -4)">{bars}</g>
<circle cx="398" cy="150" r="19" fill="{RED}" stroke-width="6"/><circle cx="400" cy="150" r="7" fill="{K}" stroke="none"/><path d="M322 400L318 424M344 390L346 416" stroke-width="8"/></g>''')
cry=lambda x,y,s:f'<path d="M0 0L{f(70*s)} {f(-52*s)}L{f(58*s)} {f(-20*s)}L{f(104*s)} {f(-28*s)}L{f(66*s)} {f(4*s)}L{f(92*s)} {f(26*s)}Z" transform="translate({x} {y})"/>'
o.append(f'<g fill="{RED}" filter="url(#nz4-cut)">{cry(532,118,.55)}{cry(604,96,.8)}{cry(706,62,1.1)}</g></svg>')
open(S+'/nz4_art.svg','w').write(''.join(o))
# side picture: night sky, then moonlight rising like a tide
o=[f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" fill="{K}"/><g fill="{W}">']
for _ in range(46):
    x,y=R.uniform(6,94),R.uniform(8,430); w=R.choice([1.6,2.2,3.2]); o.append(f'<path d="M{f(x)} {f(y-w*1.5)}L{f(x+w*.4)} {f(y-.6)}L{f(x+w)} {f(y)}L{f(x+w*.4)} {f(y+.6)}L{f(x)} {f(y+w*1.5)}L{f(x-w*.4)} {f(y+.6)}L{f(x-w)} {f(y)}L{f(x-w*.4)} {f(y-.6)}Z"/>')
y=330; k=0
while y<1004:
    d=(y-330)/670; o.append(wave(y,-6,106,2+2.6*d,7.5+5*d,k*1.35,.8+6.4*d,4)); y+=17-4.5*d; k+=1
o.append('</g></svg>'); open(S+'/nz4_side.svg','w').write(''.join(o))
g=''.join(f'<circle r="{r}" stroke-dasharray="{a} {b} {c} {d}"/>' for r,a,b,c,d in ((41,60,9,38,14),(36,30,7,52,8),(31,44,10,20,6),(26,24,8,36,5)))
open(S+'/nz4_moon.svg','w').write(f'<svg viewBox="-50 -50 100 100"><circle r="46" fill="{W}" stroke="{K}" stroke-width="4"/><g fill="none" stroke="{K}" stroke-width="1.6">{g}</g><circle r="16" fill="{RED}" stroke="{K}" stroke-width="2.5"/><circle r="2.6" fill="{K}"/></svg>')
