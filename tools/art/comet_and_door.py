"""Draw the pictures of the first two songs and the two poets' borders.

Nazrul, amar-bifol-pujanjoli: nz_art (header), nz_river (side), nz_flower (drifting piece).
Tagore, aponare-diye-rochili: tg_art, tg_wall, tg_flute.
tiles.py holds the sea and alpana borders that are pasted into poets/*.css.

python3 tools/art/comet_and_door.py <output folder>
"""
import math,random,sys,urllib.parse
S=sys.argv[1]; R=random.Random(1922); f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def rough(i,s,freq=.035,seed=3): return f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
# ---- Nazrul: comet and record, cut in wood
cx,cy,rr=1190,650,455; o=[]
o.append('<svg viewBox="0 0 1600 600" preserveAspectRatio="xMidYMid slice"><defs>'+rough('nz-cut',7)+'</defs><rect width="1600" height="600" fill="#12100f"/><g fill="#e4e2db" filter="url(#nz-cut)">')
for _ in range(95):
    x,y=R.uniform(0,1600),R.uniform(0,560)
    if math.hypot(x-cx,y-cy)<rr+25: continue
    w=R.choice([3,4,5,8]); o.append(f'<path d="M{f(x)} {f(y-w)}l{f(w*.35)} {f(w*.65)} {f(w*.9)} {f(w*.35)} {f(-w*.9)} {f(w*.35)} {f(-w*.35)} {f(w)} {f(-w*.35)} {f(-w)} {f(-w*.9)} {f(-w*.35)} {f(w*.9)} {f(-w*.35)}Z"/>')
hx,hy=742,318
for i in range(30):
    t=i/29; a=math.radians(181+t*30+R.uniform(-.5,.5)); L=R.uniform(480,1000)*(1-.35*abs(t-.5)); w=R.uniform(6,17)
    ex,ey=hx+L*math.cos(a),hy+L*math.sin(a); nx,ny=-math.sin(a),math.cos(a); mx,my=hx+L*.42*math.cos(a),hy+L*.42*math.sin(a)
    red=' fill="#c4161f"' if i in (9,20) else ''
    o.append(f'<path{red} d="M{f(hx)} {f(hy)}L{f(mx+nx*w*.55)} {f(my+ny*w*.55)} {f(ex)} {f(ey)} {f(mx-nx*w*.55)} {f(my-ny*w*.55)}Z"/>')
pts=[]
for i in range(36):
    a=math.radians(i*10); q=(58 if i%2 else 38)+R.uniform(-4,5); pts.append(f'{f(hx+q*math.cos(a))} {f(hy+q*math.sin(a))}')
o.append(f'<path d="M{"L".join(pts)}Z"/><circle cx="{hx}" cy="{hy}" r="25" fill="#12100f"/><circle cx="{hx}" cy="{hy}" r="15" fill="#c4161f"/>')
o.append(f'</g><g class="record"><circle cx="{cx}" cy="{cy}" r="{rr}" fill="#12100f" stroke="#e4e2db" stroke-width="9"/><g fill="none" stroke="#e4e2db">')
q=rr-20
while q>176:
    c=2*math.pi*q; d=[]
    v=lambda s:R.uniform(-s,s)
    d=[(.03+v(.01),0),(.09+v(.03),1),(.40+v(.02),0),(.035+v(.012),1),(.02,0),(.10+v(.03),1),(.07+v(.02),0),(.05+v(.02),1),(.02,0),(.03+v(.01),1)]
    d.append((max(.02,1-sum(k for k,_ in d)),0)); m=[]
    for k,on in d:
        if m and m[-1][1]==on: m[-1][0]+=k
        else: m.append([k,on])
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{f(q)}" stroke-width="{f(R.uniform(1.6,4.6))}" stroke-dasharray="0 {" ".join(f(k*c) for k,_ in m)}"/>'); q-=R.uniform(7.5,10)
o.append(f'</g><circle cx="{cx}" cy="{cy}" r="158" fill="#c4161f" stroke="#e4e2db" stroke-width="6"/><circle cx="{cx}" cy="{cy}" r="138" fill="none" stroke="#e4e2db" stroke-width="2.5"/><circle cx="{cx}" cy="{cy}" r="9" fill="#12100f"/></g></svg>')
open(S+'/nz_art.svg','w').write(''.join(o))
# river engraved: one thread of tears that becomes many
r=['<svg class="river" viewBox="0 0 100 1000" preserveAspectRatio="none"><g fill="none" stroke="currentColor">']
for k in range(-8,9):
    y0=0 if k==0 else 60+abs(k)*78+R.uniform(-25,25); p=[]
    for i in range(41):
        y=y0+(1001-y0)*i/40; s=(y/1000)**1.15; x=50+k*5.9*s*(1 if k else 0)+(5.5*math.sin(y/62+k*.18))*(.45+s*.4); p.append(f'{f(min(99.5,max(.5,x)))} {f(y)}')
    r.append(f'<path vector-effect="non-scaling-stroke" stroke-width="{f([3.4,1.5,2.6,1.2][abs(k)%4])}" d="M{"L".join(p)}"/>')
r.append('</g></svg>'); open(S+'/nz_river.svg','w').write(''.join(r))
b=''.join(f'<path d="M0 -8C-15 -20 -13 -44 0 -47C13 -44 15 -20 0 -8Z" transform="rotate({a})"/>' for a in range(0,360,45)); c=''.join(f'<path d="M0 -16V-38M-5 -20L-6 -33M5 -20L6 -33" transform="rotate({a})"/>' for a in range(0,360,45))
open(S+'/nz_flower.svg','w').write(f'<svg viewBox="-50 -50 100 100"><g fill="#c4161f" stroke="#12100f" stroke-width="3">{b}</g><g stroke="#12100f" stroke-width="2.4" fill="none">{c}</g><circle r="9" fill="#12100f"/></svg>')
# engraved sea, a tile that repeats sideways
W,H,n=480,150,15; t=[]
for j in range(n):
    y=9+j*(H-6)/n; A=3+j*.35; per=[3,4,2,5][j%4]; ph=j*1.7; th=1+j*.42
    up=[(x,y+A*math.sin(2*math.pi*per*x/W+ph)-th*(.55+.45*math.sin(2*math.pi*per*x/W+ph+1.1))) for x in range(0,W+1,10)]; dn=[(x,y+A*math.sin(2*math.pi*per*x/W+ph)+th*.45) for x in range(W,-1,-10)]
    t.append('M'+'L'.join(f'{f(x)} {f(yy)}' for x,yy in up+dn)+'Z')
sea=lambda col:"url(\"data:image/svg+xml,"+urllib.parse.quote(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><path fill="{col}" d="{"".join(t)}"/></svg>',safe="=/ :'<>".replace('<','').replace('>',''))+"\")"
# ---- Tagore: a painted arch with an open door
K='#1b1310'
leaf=lambda x,y,s,rot,n=7,spread=250:''.join(f'<path d="M0 0C-9 -14 -11 -38 0 -58C11 -38 9 -14 0 0Z" transform="translate({x} {y}) rotate({f(rot-spread/2+spread*i/(n-1))}) scale({s})"/>' for i in range(n))
petal=''.join(f'<path d="M0 -30C-17 -48 -13 -74 0 -92C13 -74 17 -48 0 -30Z" transform="rotate({a})"/><path d="M0 -44V-76" transform="rotate({a})"/><circle cy="-108" r="4.5" fill="#f7efe0" transform="rotate({a+15})"/>' for a in range(0,360,30))
arch='M32 545L32 268C32 218 60 203 90 199C84 152 118 119 160 117C174 76 208 62 230 24C252 62 286 76 300 117C342 119 376 152 370 199C400 203 428 218 428 268L428 545Z'
flute='<g transform="translate(322 527) rotate(-9)"><rect x="-92" y="-10" width="184" height="20" rx="5" fill="#d2691e" stroke-width="6"/><path d="M-70 -10V10M72 -10V10" stroke-width="4"/><g fill="'+K+'" stroke="none"><ellipse cx="-50" rx="6" ry="4"/>'+''.join(f'<circle cx="{x}" r="4"/>' for x in (-14,4,22,40,57))+'</g></g>'
open(S+'/tg_art.svg','w').write(f'''<svg viewBox="0 0 460 570"><defs>{rough('tg-brush',9,.022,8)}{rough('tg-line',5,.03,5)}<clipPath id="tg-arch"><path d="{arch}"/></clipPath></defs>
<g clip-path="url(#tg-arch)"><rect width="460" height="570" fill="#a4948c"/><path d="M0 436H460V570H0Z" fill="#4d4f7c"/><g filter="url(#tg-brush)" stroke="{K}" stroke-linejoin="round" stroke-linecap="round" fill="none">
<rect x="134" y="176" width="192" height="262" fill="#d2611b" stroke-width="9"/><rect x="158" y="200" width="144" height="238" fill="#f4d35e" stroke-width="6"/>
<circle cx="230" cy="330" r="38" fill="#d2611b" stroke-width="6"/><path d="M230 272V248M230 388V412M172 330H186M274 330H288M190 290L200 299M270 290L260 299M190 370L200 361M270 370L260 361" stroke-width="7"/>
<path d="M158 200L92 232V486L158 438Z" fill="#5e7a3c" stroke-width="8"/><path d="M146 226L106 246V336L146 322ZM146 342L106 356V454L146 424Z" stroke-width="5"/>
<path d="M302 200L368 232V486L302 438Z" fill="#5e7a3c" stroke-width="8"/><path d="M314 226L354 246V336L314 322ZM314 342L354 356V454L314 424Z" stroke-width="5"/>
<path d="M24 438H90M370 438H436" stroke-width="7"/><path d="M52 300H78M44 330H70M396 292H416M388 322H420M398 352H424" stroke-width="6"/>
<g fill="#7d9b4e" stroke-width="5">{leaf(136,166,.95,-38)}{leaf(326,164,.95,38)}{leaf(230,120,.82,180,7,210)}</g><g fill="#f7efe0" stroke-width="3"><circle cx="136" cy="166" r="9"/><circle cx="326" cy="164" r="9"/><circle cx="230" cy="120" r="9"/><circle cx="150" cy="156" r="6"/><circle cx="312" cy="154" r="6"/></g>
</g><g filter="url(#tg-line)" stroke="#f7efe0" stroke-width="8" fill="none" stroke-linecap="round" transform="translate(214 498) scale(.95 .4)">{petal}<circle r="17"/></g><g filter="url(#tg-brush)" stroke="{K}">{flute}</g></g>
<path d="{arch}" fill="none" stroke="{K}" stroke-width="15" stroke-linejoin="round" filter="url(#tg-brush)"/><path d="M50 545L49 276C49 236 76 220 106 215" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round" filter="url(#tg-brush)"/></svg>''')
# painted wall
R=random.Random(1333); rows=44; h=1000/rows; b=[]
for i in range(rows):
    off=-17 if i%2 else 0
    for k in range(4):
        x=off+k*34; x0,x1=max(0,x),min(100,x+34)
        if x1-x0<4 or R.random()<max(0,(i/rows-.18)/.8)**1.15: continue
        b.append(f'M{f(x0)} {f(i*h)}H{f(x1)}V{f(i*h+h)}H{f(x0)}Z')
open(S+'/tg_wall.svg','w').write(f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" style="fill:var(--light)"/><path style="fill:var(--brick)" stroke="{K}" stroke-width="4" vector-effect="non-scaling-stroke" d="{"".join(b)}"/></svg>')
open(S+'/tg_flute.svg','w').write(f'<svg viewBox="-22 -77 44 154"><g stroke="{K}"><rect x="-9" y="-72" width="18" height="144" rx="4" fill="#e9a13b" stroke-width="5"/><path d="M-8 -54H8M-8 54H8" stroke-width="4"/></g><g fill="{K}"><ellipse cy="-38" rx="4" ry="5.5"/>'+''.join(f'<circle cy="{y}" r="3.6"/>' for y in (-12,1,14,27,40))+'</g></svg>')
# alpana border tile
al='<svg xmlns="http://www.w3.org/2000/svg" width="112" height="64" viewBox="0 0 112 64"><g fill="none" stroke="COL" stroke-width="3.6" stroke-linecap="round"><path d="M0 57Q28 -4 56 57Q84 -4 112 57"/><path d="M12 57Q28 18 44 57M68 57Q84 18 100 57"/><path d="M28 57C21 49 22 41 28 35C34 41 35 49 28 57ZM84 57C77 49 78 41 84 35C90 41 91 49 84 57Z"/><path d="M56 36C49 28 50 16 56 8C62 16 63 28 56 36ZM0 36C-7 28 -6 16 0 8C6 16 7 28 0 36ZM112 36C105 28 106 16 112 8C118 16 119 28 112 36Z"/><path d="M0 62H112"/></g><g fill="COL"><circle cx="28" cy="13" r="3"/><circle cx="84" cy="13" r="3"/><circle cx="40" cy="17" r="2.2"/><circle cx="16" cy="17" r="2.2"/><circle cx="72" cy="17" r="2.2"/><circle cx="96" cy="17" r="2.2"/></g></svg>'
uri=lambda s:"url(\"data:image/svg+xml,"+urllib.parse.quote(s,safe="=/ :'")+"\")"
open(S+'/tiles.py','w').write('SEA_INK=%r\nSEA_PAPER=%r\nALPANA=%r\n'%(sea('#12100f'),sea('#d8d6cf'),uri(al.replace('COL','#f7efe0'))))
