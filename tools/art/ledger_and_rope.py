"""Draw the pictures of Ramprasad's kali-kali-bol-rosona: rp1_art, rp1_side, rp1_flower.

A leaf of a clerk's ledger. Across the accounts, in ink: a man stands at the edge of a river that has no far bank,
with his provisions in a red bundle on his shoulder. His family stays on the bank behind him. Yama's rope comes
down from the top of the page. In the head margin, red tally strokes count the names his tongue has said.
python3 tools/art/ledger_and_rope.py <output folder>
"""
import random, sys
S = sys.argv[1]; R = random.Random(1794); f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
PAPER, INK, RED, BOARD, GRAIN, STRING = '#e4d7b9', '#1e1916', '#d4421e', '#4a3123', '#5c3f2d', '#efe6cf'
rough = lambda i, s, q=.035, d=3: f'<filter id="{i}" x="-4%" y="-4%" width="108%" height="108%"><feTurbulence type="fractalNoise" baseFrequency="{q}" numOctaves="2" seed="{d}"/><feDisplacementMap in="SourceGraphic" scale="{s}" xChannelSelector="R" yChannelSelector="G"/></filter>'


def writing(x, y, w, size=1.0, ink=INK, alpha=.55):
    """A line of handwriting: Bengali letters hang from a headline, so draw the headline and hooks under it."""
    out, cx = [], x
    while cx < x + w:
        word = R.uniform(40, 95) * size
        word = min(word, x + w - cx)
        if word < 14 * size: break
        out.append(f'M{f(cx)} {f(y)}h{f(word)}')
        k = cx + R.uniform(3, 8) * size
        while k < cx + word - 6 * size:
            h = R.uniform(7, 13) * size
            kind = R.random()
            if kind < .4: out.append(f'M{f(k)} {f(y)}v{f(h)}')
            elif kind < .75: out.append(f'M{f(k)} {f(y)}c{f(-5*size)} {f(h*.5)} {f(5*size)} {f(h)} {f(6*size)} {f(h*.3)}')
            else: out.append(f'M{f(k)} {f(y + h*.3)}a{f(4*size)} {f(4*size)} 0 1 0 {f(.1)} 0')
            k += R.uniform(6, 11) * size
        cx += word + R.uniform(9, 16) * size
    return f'<path d="{"".join(out)}" fill="none" stroke="{ink}" stroke-opacity="{alpha}" stroke-width="{f(2.2*size)}" stroke-linecap="round"/>'


def person(x, y, h, face, kind, solid):
    """A standing figure, feet at (x, y), h tall, facing right if face is 1. Solid ink, or ink outline on paper."""
    s = h / 150
    fill, line = (INK, INK) if solid else (PAPER, INK)
    parts = []
    if kind == 'woman':  # the end of the sari covers the head
        parts.append('M-2 -150C-20 -150 -24 -128 -22 -110C-26 -80 -30 -40 -30 0H26C24 -40 20 -86 16 -112C18 -132 12 -150 -2 -150Z')
        parts.append('M-1 -142a11 11 0 1 0 .1 0Z')
        parts.append('M-20 -116C-10 -108 12 -108 18 -114')
    else:
        parts.append('M3 -150a13 13 0 1 0 .1 0Z')                       # head
        parts.append('M-15 -121C-18 -98 -19 -80 -17 -62H16C19 -82 17 -104 12 -121Q0 -126 -15 -121Z')  # chest and shawl
        parts.append('M-18 -64H18L21 -22L9 -20L8 0H-3L-7 -20L-21 -22Z')   # dhoti and legs
    d = ''.join(parts)
    width = 3.5 / s
    g = f'<path d="{d}" fill="{fill}" stroke="{line}" stroke-width="{f(width)}" stroke-linejoin="round"/>'
    if kind == 'old':  # a stick to lean on
        g += f'<path d="M22 -96L36 0" fill="none" stroke="{INK}" stroke-width="{f(5/s)}" stroke-linecap="round"/>'
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s*face)} {f(s)})">{g}</g>'


def traveller(x, y, h):
    """The man at the water: solid ink, facing the river, a red bundle hanging from a stick on his shoulder."""
    s = h / 150
    stick = f'<path d="M30 -92L-70 -150" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    arm = f'<path d="M10 -117L28 -96" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    bundle = (f'<path d="M-62 -146C-86 -136 -92 -100 -72 -88C-58 -80 -38 -86 -36 -104C-34 -122 -44 -138 -62 -146Z" fill="{RED}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
              f'<path d="M-62 -146C-72 -156 -60 -162 -58 -152C-52 -160 -46 -150 -56 -144" fill="{RED}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{stick}{person(0, 0, 150, 1, "man", True)}{arm}{bundle}</g>'


def flower(x, y, r, turn=0):
    """A red hibiscus, the flower offered to Kali, seen from above."""
    petals = ''.join(f'<path transform="rotate({a})" d="M0 0C{f(-r*.55)} {f(-r*.25)} {f(-r*.7)} {f(-r*.95)} {f(-r*.15)} {f(-r)}C0 {f(-r*.86)} {f(r*.1)} {f(-r*1.02)} {f(r*.2)} {f(-r)}C{f(r*.72)} {f(-r*.92)} {f(r*.55)} {f(-r*.25)} 0 0Z"/>' for a in range(0, 360, 72))
    veins = ''.join(f'<path transform="rotate({a})" d="M0 {f(-r*.2)}V{f(-r*.75)}"/>' for a in range(0, 360, 72))
    stamen = f'<path d="M0 0L{f(r*.55)} {f(-r*.9)}" stroke-width="{f(r*.09)}"/>' + ''.join(f'<circle cx="{f(r*(.48 + .05*i))}" cy="{f(-r*(.82 + .06*i))}" r="{f(r*.06)}" fill="{INK}"/>' for i in range(3))
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({turn})"><g fill="{RED}" stroke="{INK}" stroke-width="{f(r*.06)}" stroke-linejoin="round">{petals}</g>'
            f'<g fill="none" stroke="{INK}" stroke-opacity=".45" stroke-width="{f(r*.03)}">{veins}</g><g stroke="{INK}" fill="none" stroke-linecap="round">{stamen}</g></g>')


# Header picture: 1600 x 560, cropped from the sides on a phone, so everything that matters sits in x 360 to 1240.
W, H = 1600, 560
L, T, RT, B = 70, 40, 1530, 520          # the leaf
o = [f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice"><defs>{rough("rp1-cut", 5)}{rough("rp1-edge", 14, .018, 8)}</defs>',
     f'<rect width="{W}" height="{H}" style="fill:var(--head, {BOARD})"/>']  # the board follows dark mode
grain = ''.join(f'<path d="M{f(R.uniform(-60, W))} {f(y)}h{f(R.uniform(120, 520))}" stroke-width="{f(R.uniform(2, 5))}"/>' for y in [R.uniform(0, H) for _ in range(46)])
o.append(f'<g stroke="{GRAIN}" stroke-linecap="round">{grain}</g>')
# a second leaf under the first, then the leaf itself with a torn edge
o.append(f'<g filter="url(#rp1-edge)"><path d="M{L+14} {T+12}H{RT+10}V{B+14}H{L+14}Z" fill="#c9b994"/><path d="M{L} {T}H{RT}V{B}H{L}Z" fill="{PAPER}"/></g>')
# ledger rules: rows, three columns, a double red margin left and right and under the head margin
rows = ''.join(f'M{L+90} {y}H{RT-80}' for y in range(136, B - 10, 30))
cols = ''.join(f'M{x} 104V{B-12}' for x in (330, 1236, 1342))
o.append(f'<path d="{rows}{cols}" fill="none" stroke="{INK}" stroke-opacity=".2" stroke-width="1.6"/>')
o.append(f'<path d="M{L+76} {T+6}V{B-6}M{L+86} {T+6}V{B-6}M{RT-80} {T+6}V{B-6}M{RT-70} {T+6}V{B-6}M{L+76} 96H{RT-70}M{L+76} 104H{RT-70}" fill="none" stroke="{RED}" stroke-width="3"/>')
# accounts already written in the columns at the edges, and a heading at the top left
acc = [writing(176, 128 + 30*i, R.uniform(90, 140), .8) for i in range(12) if R.random() < .8]
acc += [writing(1246, 128 + 30*i, R.uniform(50, 86), .8) for i in range(12) if R.random() < .7]
acc += [writing(1352, 128 + 30*i, R.uniform(40, 70), .8) for i in range(12) if R.random() < .85]
acc += [writing(184, 66, 250, 1.05, INK, .7), writing(1110, 66, 290, 1.05, INK, .7)]
o.append(f'<g filter="url(#rp1-cut)">{"".join(acc)}</g>')
# the string through the hole in the leaf
o.append(f'<g filter="url(#rp1-cut)"><circle cx="{L+40}" cy="280" r="11" style="fill:var(--head, {BOARD})"/><path d="M{L+40} 280C{L} 300 {L-20} 250 {L-40} 290S{L-56} 360 {L-70} 340" fill="none" stroke="{STRING}" stroke-width="7" stroke-linecap="round"/></g>')
# the tally in the head margin: the names said so far. Each stroke is drawn in turn when the page opens.
ticks = []
x, n = 560, 0
while n < 16:
    lean = R.uniform(-4, 4)
    if n % 4 == 3:   # every fourth stroke crosses the three before it, as a clerk counts
        ticks.append(f'<path class="tick" style="--i:{n}" d="M{f(x-58)} {f(84)}L{f(x+6)} {f(56)}" stroke-width="6"/>')
        x += 54
    else:
        ticks.append(f'<path class="tick" style="--i:{n}" d="M{f(x)} {f(86)}L{f(x+lean)} {f(54)}" stroke-width="7"/>')
        x += 22
    n += 1
o.append(f'<g filter="url(#rp1-cut)" fill="none" stroke="{RED}" stroke-linecap="round">{"".join(ticks)}</g>')
# the bank, the family who stay on it, and the river that has no far side
SHORE, LEVEL = 820, 414
bank = ''.join(f'<path d="M{f(R.uniform(340, SHORE-30))} {f(R.uniform(LEVEL+14, B-14))}h{f(R.uniform(18, 70))}" stroke-width="{f(R.uniform(2, 4))}"/>' for _ in range(34))
water = f'M{SHORE-6} {LEVEL}C{SHORE+10} {LEVEL+40} {SHORE-40} {LEVEL+80} {SHORE-70} {B}H{RT}V{LEVEL}Z'
waves = []
for y in range(LEVEL + 22, B - 6, 24):
    xx = SHORE + 20 - (y - LEVEL) * .7
    while xx < RT - 20:
        w = R.uniform(30, 90)
        waves.append(f'M{f(xx)} {y}q{f(w/4)} -7 {f(w/2)} 0t{f(w/2)} 0')
        xx += w + R.uniform(20, 70)
o.append(f'<g filter="url(#rp1-cut)"><path d="M340 {LEVEL}H{SHORE}" stroke="{INK}" stroke-width="4"/><g stroke="{INK}" stroke-opacity=".7" stroke-linecap="round">{bank}</g>'
         f'<path d="{water}" fill="{INK}"/><path d="{"".join(waves)}" fill="none" stroke="{PAPER}" stroke-width="3.5" stroke-linecap="round"/>{flower(1120, LEVEL+50, 26, 18)}</g>')
family = [(452, 'woman', 178), (522, 'man', 190), (578, 'child', 116), (650, 'old', 176)]
o.append(f'<g filter="url(#rp1-cut)">{"".join(person(x, LEVEL+2, h, -1, k if k != "child" else "man", False) for x, k, h in family)}{traveller(SHORE-34, LEVEL+2, 198)}</g>')
# Yama's rope comes down from the head of the page and ends in an open loop, like a lasso. No knot or coils,
# so that nobody reads it as a hangman's noose.
rope = 'M1200 104C1196 150 1130 170 1060 184C1018 192 994 196 982 200'
noose = 'M982 200C918 196 866 222 876 248C886 274 962 278 1002 258C1032 242 1020 208 982 200'
o.append(f'<g filter="url(#rp1-cut)" fill="none" stroke="{INK}" stroke-linecap="round"><path d="{rope}{noose}" stroke-width="9"/></g>')
o.append('</svg>')
open(S + '/rp1_art.svg', 'w').write(''.join(o))

# Side picture, 100 x 1000, stretched to the lyrics: the count of names at the top thins out as the time runs,
# the rope comes down through the middle, and the river with no far bank fills the bottom.
NS = 'vector-effect="non-scaling-stroke"'
o = [f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><rect width="100" height="1000" fill="{PAPER}"/>',
     f'<path d="{"".join(f"M24 {y}H100" for y in range(20, 1000, 25))}" stroke="{INK}" stroke-opacity=".18" stroke-width="1.2" {NS}/>',
     f'<path d="M12 0V1000M18 0V1000" stroke="{RED}" stroke-width="2.5" {NS}/>']
side = []
y = 14
gap = 9
while y < 560:
    x = R.uniform(30, 88)
    side.append(f'M{f(x)} {f(y)}l{f(R.uniform(-1.5, 1.5))} {f(10)}')
    y += gap
    gap *= 1.09     # the strokes come further and further apart: the time is going
o.append(f'<path d="{"".join(side)}" stroke="{RED}" stroke-width="5" stroke-linecap="round" {NS}/>')
o.append(f'<path d="M70 380C68 470 40 520 36 600C32 660 52 700 60 740" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" {NS}/>'
         f'<path d="M60 740C40 742 30 770 44 786C58 800 82 786 78 764C76 750 70 742 60 740" fill="none" stroke="{INK}" stroke-width="5" {NS}/>')
o.append(f'<path d="M24 820C40 812 70 828 100 816V1000H24Z" fill="{INK}"/>'
         f'<path d="{"".join(f"M{f(R.uniform(26, 70))} {y}h{f(R.uniform(10, 24))}" for y in range(850, 1000, 22))}" stroke="{PAPER}" stroke-width="3" stroke-linecap="round" {NS}/>')
o.append('</svg>')
open(S + '/rp1_side.svg', 'w').write(''.join(o))

# The small piece that floats down the side: a hibiscus, the flower that goes into the river with the image.
open(S + '/rp1_flower.svg', 'w').write(f'<svg viewBox="-34 -34 68 68">{flower(0, 4, 28, 10)}</svg>')
