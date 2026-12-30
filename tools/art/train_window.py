"""Draw the pictures of Tagore's amar-hiyar-majhe: tg4_art, tg4_side, tg4_lamp.

He wrote the song in the train to Calcutta on 8 April 1914. A man sits at the carriage window, which is the
arch, and looks out at the sun over the fields. Behind him, inside the carriage, a light spreads that he does
not turn round to see. The side picture is the railway line, running from daylight down into the dark of the
carriage. A small clay lamp travels down beside the reader.
python3 tools/art/train_window.py <output folder>
"""
import math, random, sys
S = sys.argv[1]; R = random.Random(1914); K = '#1b1310'
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def rough(i, s, freq, seed): return f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'
OCHRE, SUN, YELLOW, GREEN, LEAF, EARTH, ORANGE, INDIGO, WHITE = '#dba531', '#c4392a', '#f4d35e', '#5e7a3c', '#7d9b4e', '#8f3617', '#d2611b', '#4d4f7c', '#f7efe0'
arch = 'M32 545L32 268C32 218 60 203 90 199C84 152 118 119 160 117C174 76 208 62 230 24C252 62 286 76 300 117C342 119 376 152 370 199C400 203 428 218 428 268L428 545Z'
SILL = 392  # top of the window sill: the world outside above it, the carriage below

def palm(x, y, s):
    """A palm tree of Birbhum: a thin leaning trunk and a crown of stiff fronds."""
    fronds = ''.join(f'<path d="M0 0C{f(14*math.cos(a-.4))} {f(14*math.sin(a-.4))} {f(30*math.cos(a))} {f(30*math.sin(a))} {f(44*math.cos(a+.25))} {f(44*math.sin(a+.25)+8)}" />' for a in [math.radians(d) for d in range(-200, 30, 26)])
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0C-3 40 -8 80 -6 128" fill="none" stroke-width="7"/><g fill="none" stroke-width="6">{fronds}</g><circle r="6" fill="{K}"/></g>'

birds = ''.join(f'<path d="M{x-11} {y-4}Q{x-5} {y-9} {x} {y}Q{x+5} {y-9} {x+11} {y-4}" fill="none" stroke-width="4"/>' for x, y in ((128, 196), (158, 176), (186, 204), (106, 232)))
fields = (f'<path d="M0 {SILL-96}C60 {SILL-112} 110 {SILL-100} 160 {SILL-108}C230 {SILL-120} 300 {SILL-98} 360 {SILL-110}C400 {SILL-116} 440 {SILL-104} 460 {SILL-106}V{SILL}H0Z" fill="{GREEN}" stroke-width="6"/>'
          f'<path d="M0 {SILL-58}C120 {SILL-70} 300 {SILL-50} 460 {SILL-64}V{SILL}H0Z" fill="{LEAF}" stroke-width="5"/>'
          f'<path d="M150 {SILL}C200 {SILL-30} 250 {SILL-46} 300 {SILL-56}C306 {SILL-40} 300 {SILL-20} 290 {SILL}Z" fill="{EARTH}" stroke-width="5"/>')
poles = ''.join(f'<path d="M{x} {SILL-40-h}V{SILL-40}M{x-9} {SILL-34-h}H{x+9}" fill="none" stroke-width="4"/>' for x, h in ((392, 112), (424, 132)))
wire = f'<path d="M376 {SILL-148}C392 {SILL-140} 404 {SILL-142} 416 {SILL-166}" fill="none" stroke-width="2.5"/>'
rays = ''.join(f'<path d="M230 470L{f(230+520*math.cos(math.radians(a-5)))} {f(470+520*math.sin(math.radians(a-5)))}L{f(230+520*math.cos(math.radians(a+5)))} {f(470+520*math.sin(math.radians(a+5)))}Z"/>' for a in range(0, 360, 20))
# the man seen from behind, his head turned a little towards the sun
man = (f'<path d="M84 570C88 488 112 440 168 422C192 414 212 410 230 410C250 410 272 414 294 424C346 444 372 492 376 570Z" fill="{WHITE}" stroke-width="9"/>'
       f'<path d="M100 570C106 500 128 458 176 438" fill="none" stroke="{EARTH}" stroke-width="13"/><path d="M360 570C354 504 334 462 288 440" fill="none" stroke="{EARTH}" stroke-width="13"/>'
       f'<path d="M150 470C190 446 236 440 270 452" fill="none" stroke-width="4"/>'
       f'<path d="M270 346C292 350 306 370 304 394C302 410 290 420 270 424Z" fill="#3a2e2a" stroke-width="6"/>'
       f'<path d="M186 426C178 404 172 380 174 352C171 304 196 270 236 270C276 270 302 304 298 348C300 380 294 406 286 426C266 434 206 434 186 426Z" fill="#3a2e2a" stroke-width="8"/>'
       f'<path d="M294 318C308 318 312 338 308 352C304 364 294 366 290 360" fill="#dda035" stroke-width="6"/>')
strands = ''.join(f'<path d="M{x} {y0}C{x+d} {y0+40} {x-d} {y0+90} {x+d} {y0+136}" fill="none" stroke="#8b7d78" stroke-width="3"/>' for x, y0, d in ((208, 292, 5), (238, 284, -6), (266, 298, 4)))
open(S + '/tg4_art.svg', 'w').write(f'''<svg viewBox="0 0 460 570"><defs>{rough('tg4-brush', 8, .022, 14)}<clipPath id="tg4-arch"><path d="{arch}"/></clipPath><clipPath id="tg4-inside"><path d="M0 {SILL+26}H460V570H0Z"/></clipPath></defs>
<g clip-path="url(#tg4-arch)"><rect width="460" height="570" fill="{OCHRE}"/><g filter="url(#tg4-brush)" stroke="{K}" stroke-linejoin="round" stroke-linecap="round">
<circle cx="306" cy="186" r="38" fill="{SUN}" stroke-width="8"/>{birds}{fields}{poles}{wire}{palm(78, SILL-150, 1)}{palm(122, SILL-128, .8)}
<path d="M0 {SILL}H460V{SILL+26}H0Z" fill="{ORANGE}" stroke-width="8"/><path d="M0 {SILL+26}H460V570H0Z" fill="{INDIGO}" stroke-width="6"/>
<g clip-path="url(#tg4-inside)" fill="{YELLOW}" stroke="none">{rays}</g>
{man}{strands}</g></g>
<path d="{arch}" fill="none" stroke="{K}" stroke-width="15" stroke-linejoin="round" filter="url(#tg4-brush)"/></svg>''')

# side picture: the railway line runs down from the daylight into the dark inside the carriage
ns = 'vector-effect="non-scaling-stroke"'
bands = f'<rect width="100" height="1000" style="fill:var(--light)"/><path d="M0 420H100V1000H0Z" fill="{EARTH}"/><path d="M0 720H100V1000H0Z" fill="{INDIGO}"/>'
edges = f'<g fill="none" stroke="{K}" stroke-width="4"><path {ns} d="M0 420H100"/><path {ns} d="M0 720H100"/></g>'
sleepers = []
for y in range(8, 1000, 24):
    col = '#8f5a2c' if y < 420 else ('#dba531' if y < 720 else WHITE)
    sleepers.append(f'<path {ns} stroke="{col}" d="M16 {y}H84"/>')
rails = f'<g fill="none" stroke="{K}" stroke-width="5"><path {ns} d="M32 0V1000"/><path {ns} d="M68 0V1000"/></g>'
poles = ''.join(f'<path {ns} d="M{x} {y}V{y+56}"/><path {ns} d="M{x-5} {y+6}H{x+5}"/>' for y in range(30, 400, 90) for x in (8, 92))
open(S + '/tg4_side.svg', 'w').write(f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none">{bands}<g fill="none" stroke-width="9" stroke-linecap="round">{"".join(sleepers)}</g><g stroke="{K}" stroke-width="3" stroke-linecap="round" fill="none">{poles}</g>{rails}{edges}</svg>')

# the travelling piece: a clay lamp with its flame
open(S + '/tg4_lamp.svg', 'w').write(f'''<svg viewBox="-40 -62 80 100"><defs>{rough('tg4-line', 3, .05, 4)}</defs><g filter="url(#tg4-line)" stroke="{K}" stroke-width="4.5" stroke-linejoin="round">
<path d="M0 -58C-15 -36 -15 -16 0 -6C15 -16 15 -36 0 -58Z" fill="{YELLOW}"/><path d="M0 -40C-6 -30 -6 -20 0 -14C6 -20 6 -30 0 -40Z" fill="{ORANGE}" stroke-width="2.5"/>
<path d="M-36 2C-30 26 -14 34 0 34C14 34 30 26 36 2C20 -4 -20 -4 -36 2Z" fill="{EARTH}"/><path d="M-26 10C-10 16 10 16 26 10" fill="none" stroke="{WHITE}" stroke-width="3"/></g></svg>''')
