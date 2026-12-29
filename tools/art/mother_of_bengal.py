"""Draw the pictures of Tagore's aji-bangladesher-hridoy-hote: tg3_art, tg3_side, tg3_feet.

python3 tools/art/mother_of_bengal.py <output folder>
"""
import sys,math,random
S=sys.argv[1]; K='#1b1310'; f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def rough(i,s,freq,seed): return f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
arch='M32 545L32 268C32 218 60 203 90 199C84 152 118 119 160 117C174 76 208 62 230 24C252 62 286 76 300 117C342 119 376 152 370 199C400 203 428 218 428 268L428 545Z'
rays=''.join(f'<path d="M230 300L{f(230+560*math.cos(math.radians(a-4.5)))} {f(300+560*math.sin(math.radians(a-4.5)))}L{f(230+560*math.cos(math.radians(a+4.5)))} {f(300+560*math.sin(math.radians(a+4.5)))}Z"/>' for a in range(0,360,18))
eye=lambda m:f'<g transform="translate({230+m*47} 312) scale({m} 1)"><path d="M-30 6C-14 -20 14 -20 44 -10C26 14 -8 20 -30 6Z" fill="#fffaf0" stroke-width="6"/><circle cx="4" cy="-2" r="10.5" fill="{K}" stroke="none"/><circle cx="7" cy="-6" r="3" fill="#fffaf0" stroke="none"/><path d="M-30 -20C-10 -44 22 -44 50 -27" fill="none" stroke-width="7"/></g>'
hair=lambda m:f'<g transform="translate(230 0) scale({m} 1)"><path d="M0 190C52 176 98 206 104 262C108 306 122 318 146 330C178 346 170 382 148 392C176 410 164 446 138 452C156 474 140 506 108 500C84 520 58 500 66 472C40 440 84 400 74 340C70 290 48 236 0 226Z" fill="{K}"/><path d="M92 282C98 316 112 336 134 348M88 340C96 372 112 384 134 398M84 396C92 424 104 436 122 444" fill="none" stroke="#8b7d78" stroke-width="4"/></g>'
bolt=lambda x,y,s,r:f'<path d="M0 0L-13 28H1L-10 58L20 20H5L15 0Z" transform="translate({x} {y}) rotate({r}) scale({s})" fill="#f7efe0" stroke="{K}" stroke-width="3"/>'
sword=f'<g transform="translate(84 408) rotate(-14)"><path d="M-9 20L-13 -112C-18 -146 -2 -176 32 -190C24 -160 28 -136 20 -112L11 20Z" fill="#f7efe0" stroke-width="7"/><path d="M3 -104C-2 -60 0 -30 1 8" fill="none" stroke-width="3.5"/><path d="M-3 -138C6 -150 16 -150 20 -140C12 -130 2 -130 -3 -138Z" fill="#c4392a" stroke-width="3.5"/><path d="M-26 20H28V32H-26Z" fill="#d2611b" stroke-width="6"/><path d="M-7 32H9V78H-7Z" fill="#d2611b" stroke-width="6"/></g><path d="M56 446C60 430 104 424 112 440C118 454 112 472 104 478C92 486 66 482 60 472C54 464 54 454 56 446Z" fill="#dda035" stroke-width="7"/><path d="M60 456H86M62 467H86" fill="none" stroke-width="4"/>'
palm=f'<g transform="translate(374 436)"><path d="M-27 48C-34 20 -34 4 -30 -10L-29 -60C-29 -70 -16 -70 -15 -60L-14 -24L-12 -80C-11 -91 3 -91 3 -80L3 -24L8 -74C9 -84 22 -83 21 -73L19 -20L25 -54C27 -63 38 -60 37 -51L32 0C31 22 26 38 20 48Z" fill="#dda035" stroke-width="7"/><path d="M-30 0C-44 -14 -52 -22 -56 -32C-60 -42 -48 -48 -41 -40L-26 -20" fill="#dda035" stroke-width="7"/><circle cx="0" cy="8" r="11" fill="#c4392a" stroke="none"/></g>'
open(S+'/tg3_art.svg','w').write(f'''<svg viewBox="0 0 460 570"><defs>{rough('tg3-brush',8,.022,8)}<clipPath id="tg3-arch"><path d="{arch}"/></clipPath></defs>
<g clip-path="url(#tg3-arch)"><rect width="460" height="570" fill="#dba531"/><g fill="#f4d35e">{rays}</g><g filter="url(#tg3-brush)" stroke="{K}" stroke-linejoin="round" stroke-linecap="round">
{hair(1)}{hair(-1)}{bolt(124,326,1,-8)}
<path d="M196 404C190 436 150 452 112 470L96 580H364L348 470C310 452 270 436 264 404Z" fill="#c4392a" stroke-width="8"/><path d="M196 420C206 462 254 462 264 420L282 446C266 498 194 498 178 446Z" fill="#f4d35e" stroke-width="6"/><path d="M178 498C206 520 254 520 282 498" fill="none" stroke="#f4d35e" stroke-width="7"/>
<path d="M230 432C184 414 146 362 146 304C146 250 178 222 230 224C282 222 314 250 314 304C314 362 276 414 230 432Z" fill="#dda035" stroke-width="9"/>
<path d="M146 296C140 240 176 200 230 200C284 200 320 240 314 296C296 252 264 240 230 238C196 240 164 252 146 296Z" fill="{K}" stroke-width="4"/>
<path d="M156 214L142 168L176 188L190 138L216 176L230 116L244 176L270 138L284 188L318 168L304 214C260 192 200 192 156 214Z" fill="#f4d35e" stroke-width="7"/><g fill="#c4392a" stroke-width="3.5"><circle cx="230" cy="172" r="9"/><circle cx="190" cy="180" r="6"/><circle cx="270" cy="180" r="6"/></g>
{eye(1)}{eye(-1)}
<path d="M230 238C246 254 246 276 230 292C214 276 214 254 230 238Z" fill="#fffaf0" stroke-width="5.5"/><ellipse cx="230" cy="265" rx="7" ry="11" fill="#d2611b" stroke="none"/><circle cx="230" cy="265" r="4" fill="{K}" stroke="none"/>
<path d="M230 306C226 330 220 346 216 356C222 364 238 364 244 356" fill="none" stroke-width="5"/><path d="M200 376C212 380 222 379 230 382C238 379 248 380 260 376C250 400 210 400 200 376Z" fill="#c4392a" stroke-width="4.5"/><path d="M193 371L200 377M267 371L260 377" fill="none" stroke-width="4.5"/>
<circle cx="150" cy="352" r="11" fill="#f4d35e" stroke-width="5"/><circle cx="310" cy="352" r="11" fill="#f4d35e" stroke-width="5"/>
{sword}{palm}</g></g>
<path d="{arch}" fill="none" stroke="{K}" stroke-width="15" stroke-linejoin="round" filter="url(#tg3-brush)"/></svg>''')
# side picture: loosened hair and lightning above, a sari of sunlight below
W=[]; R=random.Random(1905)
def edge(y,side): return 50+side*(43+4*math.sin(y/47+side)) 
ys=list(range(300,1001,10)); L=[(edge(y,-1),y) for y in ys]; Rr=[(edge(y,1),y) for y in ys]
cloth='M'+'L'.join(f'{f(x)} {y}' for x,y in L+Rr[::-1])+'Z'
bord=lambda o,side:'M'+'L'.join(f'{f(edge(y,side)-side*o)} {y}' for y in ys)
folds=''.join('<path d="M'+'L'.join(f'{f(50+k*13+4*math.sin(y/47+k*.5))} {y}' for y in range(330+abs(k)*22,1001,10))+'"/>' for k in (-2,-1,0,1,2))
motif=''.join(f'<path d="M50 {y-9}L56 {y}L50 {y+9}L44 {y}ZM31 {y+16}L35 {y+22}L31 {y+28}L27 {y+22}ZM69 {y+16}L73 {y+22}L69 {y+28}L65 {y+22}Z"/>' for y in range(420,1000,46))
low=lambda x:318+16*math.sin(x/9)+7*math.sin(x/3.7)
hairbox='M0 0H100V'+f(low(100))+'L'+'L'.join(f'{x} {f(low(x))}' for x in range(98,-1,-2))+'Z'
strands=[]
for k in range(8):
    x0=8+k*12; n=[f'{f(min(97,max(3,x0+7*math.sin(y/30+k*1.1))))} {y}' for y in range(0,285+R.randint(-40,15),8)]; strands.append(f'<path stroke-width="{[2.5,4,2,3][k%4]}" d="M{"L".join(n)}"/>')
b2=''.join(f'<path transform="translate({x} {y}) scale(.95 .62)" d="M0 0L-13 28H1L-10 58L20 20H5L15 0Z"/>' for x,y in ((30,70),(68,170),(38,262)))
open(S+'/tg3_side.svg','w').write(f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><path style="fill:var(--light)" stroke="{K}" stroke-width="4" vector-effect="non-scaling-stroke" d="{cloth}"/><g fill="none" stroke="#a8701a" stroke-width="2.5">{folds.replace("<path ","<path vector-effect=%snon-scaling-stroke%s "%(chr(34),chr(34)))}</g><g fill="#c4392a">{motif}</g><g fill="none" stroke="#b5301f"><path vector-effect="non-scaling-stroke" stroke-width="9" d="{bord(5,-1)}"/><path vector-effect="non-scaling-stroke" stroke-width="9" d="{bord(5,1)}"/></g><path fill="{K}" d="{hairbox}"/><g fill="none" stroke="#8b7d78" stroke-linecap="round">{"".join(strands).replace("<path ","<path vector-effect=%snon-scaling-stroke%s "%(chr(34),chr(34)))}</g><g fill="#f7efe0">{b2}</g></svg>')
foot=lambda x,m:f'<g transform="translate({x} 0) scale({m} 1)"><path d="M-3 42C-15 38 -14 18 -8 6C-14 -8 -14 -24 -2 -26C10 -28 14 -12 9 4C6 18 10 38 -3 42Z"/><circle cx="-10" cy="-35" r="5.5"/><circle cx="-1" cy="-38" r="4.4"/><circle cx="7" cy="-36" r="3.8"/><circle cx="13" cy="-31" r="3.3"/></g>'
open(S+'/tg3_feet.svg','w').write(f'<svg viewBox="-36 -50 72 100"><g fill="#b5301f" stroke="#f7efe0" stroke-width="3" paint-order="stroke">{foot(15,1)}{foot(-15,-1)}</g></svg>')
