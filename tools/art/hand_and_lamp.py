"""Draw the pictures of amar-sadh-na-mitilo (Atulkrishna Mitra): kk1_art, kk1_side, kk1_tear.

A Kalighat pat: figures on bare paper, flat colour with a darker rim inside each form, one lamp-black outline
and tin silver for tears and bangles.
Header: the Mother's blue arm comes down from the top (the group with class "reach", which moves once when the page
opens); a small man sits curled below, head bowed on his knees, one hand raised. They do not touch yet.
python3 tools/art/hand_and_lamp.py <output folder>
"""
import math, random, sys

OUT = sys.argv[1]
R = random.Random(1857)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')

BLACK, PAPER = '#17130f', '#f2ead3'
BLUE, BLUE_RIM = '#23439a', '#16296b'
SINDUR, SINDUR_RIM = '#c23a2a', '#8f2219'
TIN, TIN_RIM = '#c9cdd2', '#9aa0a8'
TURMERIC, TURMERIC_RIM = '#e8b52c', '#c98a14'
SKIN, SKIN_RIM = '#efc48e', '#d99a5c'
CLOTH, CLOTH_RIM = '#fbf7ea', '#ded3b8'
TEAL = '#1f5e55'

def rough(i, s, q=.035, seed=5):
    return (f'<filter id="{i}" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" '
            f'baseFrequency="{q}" numOctaves="2" seed="{seed}"/><feDisplacementMap in="SourceGraphic" scale="{s}" '
            'xChannelSelector="R" yChannelSelector="G"/></filter>')

def erode(i, r):
    """Shrink a filled shape by r: laid over the rim colour, it leaves a flat rim band inside the outline."""
    return f'<filter id="{i}" x="-5%" y="-5%" width="110%" height="110%"><feMorphology operator="erode" radius="{r}"/></filter>'

def poly(pts):
    return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in pts) + 'Z'

def tube(p0, p1, p2, w0, w1, n=40):
    """A tapering limb along a quadratic curve: returns the outline as one closed path."""
    left, right = [], []
    for k in range(n + 1):
        t = k / n
        x = (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0]
        y = (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]
        dx = 2*(1-t)*(p1[0]-p0[0]) + 2*t*(p2[0]-p1[0])
        dy = 2*(1-t)*(p1[1]-p0[1]) + 2*t*(p2[1]-p1[1])
        d = math.hypot(dx, dy); nx, ny = -dy/d, dx/d
        w = (w0 + (w1-w0)*t) / 2
        left.append((x + nx*w, y + ny*w)); right.append((x - nx*w, y - ny*w))
    return poly(left + right[::-1])

def capsule(a, b, w):
    return tube(a, ((a[0]+b[0])/2, (a[1]+b[1])/2), b, w, w*.85, 8)

class Form:
    """A coloured form: drawn once in the outline layer, once in its rim colour, once shrunk in its main colour."""
    def __init__(self): self.items = []
    def add(self, shape, main, rim): self.items.append((shape, main, rim))
    def layers(self, line_w, rim_filter, union=True):
        """union: one outline round the whole form, drawn as the "sweep" group. Otherwise each part is outlined on its own, in order."""
        line = f'fill="none" stroke="{BLACK}" stroke-width="{line_w}" stroke-linejoin="round"'
        if not union:
            out = []
            for s, main, rim in self.items:
                out += [s.replace('/>', f' {line}/>', 1), s.replace('/>', f' fill="{rim}"/>', 1),
                        f'<g filter="url(#{rim_filter})">' + s.replace('/>', f' fill="{main}"/>', 1) + '</g>']
            return out
        out = [f'<g class="sweep" {line} stroke-dasharray="1">'] + [s.replace('/>', ' pathLength="1"/>', 1) for s, _, _ in self.items] + ['</g>']
        out += [s.replace('/>', f' fill="{rim}"/>', 1) for s, _, rim in self.items]
        out.append(f'<g filter="url(#{rim_filter})">' + ''.join(s.replace('/>', f' fill="{main}"/>', 1) for s, main, _ in self.items) + '</g>')
        return out

P = lambda d: f'<path d="{d}"/>'
E = lambda cx, cy, rx, ry, rot=0: f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" transform="rotate({f(rot)} {f(cx)} {f(cy)})"/>'
C = lambda cx, cy, r: f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"/>'

def marigold(x, y, r, rot, squash=1, ns=''):
    """A spent marigold head: a ring of turmeric petals, drooping."""
    petals = ''.join(f'<ellipse cx="{f(r*.62*math.cos(a))}" cy="{f(r*.62*math.sin(a))}" rx="{f(r*.42)}" ry="{f(r*.3)}" '
                     f'transform="rotate({f(math.degrees(a))} {f(r*.62*math.cos(a))} {f(r*.62*math.sin(a))})"/>'
                     for a in [k*2*math.pi/9 + R.uniform(-.12, .12) for k in range(9)])
    return (f'<g transform="translate({f(x)} {f(y)}) scale(1 {squash}) rotate({f(rot)})">'
            f'<g fill="{TURMERIC}" stroke="{BLACK}" stroke-width="2.2">{petals.replace("/>", f" {ns}/>")}</g>'
            f'<circle r="{f(r*.34)}" fill="{SINDUR}" stroke="{BLACK}" stroke-width="2.2" {ns}/></g>')

def tear(x, y, s, squash=1, ns=''):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)} {f(s*squash)})">'
            f'<path d="M0 -14C4 -6 9 0 9 6C9 12 5 16 0 16C-5 16 -9 12 -9 6C-9 0 -4 -6 0 -14Z" fill="{TIN}" stroke="{BLACK}" stroke-width="2" {ns}/>'
            f'<path d="M-4 4C-4 1 -2 -2 0 -5" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" {ns}/></g>')

# ---------------- header: 1600 x 600, everything that matters between x 430 and 1170
o = [f'<svg viewBox="0 0 1600 600" preserveAspectRatio="xMidYMid slice"><defs>{rough("kk1-cut", 5)}{erode("kk1-in", 9)}{erode("kk1-in2", 5)}</defs>',
     f'<rect width="1600" height="600" fill="{PAPER}"/><g filter="url(#kk1-cut)"><g transform="translate(40 0)">']   # shifted so the man survives a phone crop

# the burnt-down lamp at the left: a clay dish, a short flame, a thread of smoke
o.append(f'<path fill="none" stroke="{TIN_RIM}" stroke-width="3" stroke-linecap="round" d="M378 528C368 500 392 482 380 456C370 432 392 414 384 390"/>')
o.append(f'<path d="M330 580C330 560 352 552 376 552C400 552 422 560 422 580C410 596 342 596 330 580Z" fill="{SINDUR_RIM}" stroke="{BLACK}" stroke-width="4"/>')
o.append(f'<path d="M376 548C370 540 372 532 378 524C382 532 386 540 380 548Z" fill="{TURMERIC}" stroke="{BLACK}" stroke-width="2.5"/>')

# spent marigolds falling on the right, clear of her arm
for x, y, r, a in ((1110, 80, 22, 20), (1135, 230, 19, -30), (1185, 365, 21, 60), (1090, 455, 18, -10), (1205, 545, 20, 35)):
    o.append(marigold(x, y, r, a))
for x, y, a in ((1060, 300, 30), (1160, 300, 70), (1250, 460, -20), (1130, 560, 10), (1020, 400, -50)):
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" transform="rotate({a} {x} {y})" fill="{TURMERIC}" stroke="{BLACK}" stroke-width="2"/>')

# the Mother's arm and hand, coming down from the top edge
ARM = ((1040, -60), (980, 150), (810, 250))
arm = Form()
arm.add(P(tube(*ARM, 170, 78)), BLUE, BLUE_RIM)
arm.add(E(760, 282, 64, 44, -32), BLUE, BLUE_RIM)                        # palm, facing down
for a, b, w in (((720, 298), (680, 344), 21), ((738, 310), (706, 362), 21), ((760, 316), (738, 372), 20), ((782, 314), (772, 366), 18)):
    arm.add(P(capsule(a, b, w)), BLUE, BLUE_RIM)                          # four fingers, reaching down to him
arm.add(P(capsule((726, 264), (676, 262), 22)), BLUE, BLUE_RIM)          # thumb
# the man, curled on the ground with his head bowed; his raised hand stops short of her fingers
man = Form()
man.add(E(500, 470, 50, 72, -18), SKIN, SKIN_RIM)                        # body
man.add(P(capsule((530, 425), (608, 375), 22)), SKIN, SKIN_RIM)          # arm raised to her
man.add(C(616, 369, 15), SKIN, SKIN_RIM)                                 # his open hand
man.add(C(556, 440, 34), SKIN, SKIN_RIM)                                 # head, bowed onto his knees
man.add(P('M430 586C418 540 446 492 500 478C552 464 610 480 632 520C646 548 642 578 626 586Z'), CLOTH, CLOTH_RIM)  # dhoti over his knees
man.add(E(640, 582, 26, 10, 0), SKIN, SKIN_RIM)                          # foot

o.append('<g class="reach">')
o += arm.layers(14, 'kk1-in')
# details on top: tin bangles on her wrist, red alta on her palm and fingertips
for t in (.80, .87):
    x = (1-t)**2*ARM[0][0] + 2*(1-t)*t*ARM[1][0] + t*t*ARM[2][0]; y = (1-t)**2*ARM[0][1] + 2*(1-t)*t*ARM[1][1] + t*t*ARM[2][1]
    o.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="17" ry="46" transform="rotate(-58 {f(x)} {f(y)})" fill="none" stroke="{BLACK}" stroke-width="15"/>'
             f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="17" ry="46" transform="rotate(-58 {f(x)} {f(y)})" fill="none" stroke="{TIN}" stroke-width="9"/>')
o.append(f'<circle cx="756" cy="286" r="14" fill="{SINDUR}"/>')
for x, y in ((682, 342), (708, 360), (739, 370), (772, 364), (678, 262)):
    o.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{SINDUR}"/>')
o.append('</g>')
o += man.layers(5, 'kk1-in2', union=False)
# his hair over the bowed head, the blue border of his dhoti, and tears falling
o.append(f'<path d="M522 444A34 34 0 0 1 588 430C572 420 544 420 522 444Z" fill="{BLACK}"/>')
o.append(f'<path d="M444 572C480 552 590 548 630 570" fill="none" stroke="{BLUE}" stroke-width="7"/>')
o.append(tear(578, 486, .7) + tear(590, 524, .55))
o.append('</g></g></svg>')
open(OUT + '/kk1_art.svg', 'w').write(''.join(o))

# ---------------- side picture: 100 x 1000, stretched to the lyrics, so round things are drawn squashed to half height
NS = 'vector-effect="non-scaling-stroke"'
SQ = .5
o = [f'<svg viewBox="0 0 100 1000" preserveAspectRatio="none"><defs>{rough("kk1-sidecut", 3)}</defs>',
     f'<rect width="100" height="1000" fill="{BLUE}"/><g filter="url(#kk1-sidecut)">']
# a thread of tin tears from top to bottom
o.append(f'<path {NS} d="M50 0V930" stroke="{TIN}" stroke-width="2" stroke-dasharray="2 10" fill="none"/>')
# verse 1: the lamp burns down, everything runs out
o.append(f'<g transform="translate(50 70) scale(1 {SQ})"><path d="M-30 20C-30 6 -14 0 0 0C14 0 30 6 30 20C20 32 -20 32 -30 20Z" fill="{SINDUR_RIM}" stroke="{BLACK}" stroke-width="3" {NS}/>'
         f'<path d="M0 0C-6 -8 -4 -16 2 -24C6 -16 8 -8 2 0Z" fill="{TURMERIC}" stroke="{BLACK}" stroke-width="2" {NS}/></g>')
o.append(f'<path {NS} d="M52 52C46 40 58 34 52 22C48 14 54 8 52 0" fill="none" stroke="{TIN}" stroke-width="2"/>')
for x, y, r, a in ((30, 150, 13, 10), (70, 200, 12, 40), (40, 255, 11, -20), (66, 305, 10, 70)):
    o.append(marigold(x, y, r, a, SQ, NS))
# verse 2: where there is only loving each other: two lotus buds leaning together
def bud(x, lean, col):
    return (f'<g transform="translate({x} 450) scale(1 {SQ}) rotate({lean})"><path d="M0 60V0" stroke="{TEAL}" stroke-width="3" {NS}/>'
            f'<path d="M0 -40C14 -26 16 -8 0 4C-16 -8 -14 -26 0 -40Z" fill="{col}" stroke="{BLACK}" stroke-width="2.5" {NS}/></g>')
o.append(bud(38, 8, '#e48a8a') + bud(62, -8, '#e48a8a'))
# verse 3: burning: tongues of flame
for x, y, h, c in ((30, 640, 70, SINDUR), (52, 625, 95, TURMERIC), (72, 645, 65, SINDUR), (42, 700, 60, TURMERIC), (64, 705, 55, SINDUR)):
    o.append(f'<path {NS} d="M{x} {y}C{x-14} {y-h*.35} {x-4} {y-h*.6} {x+2} {y-h}C{x+6} {y-h*.6} {x+16} {y-h*.35} {x} {y}Z" fill="{c}" stroke="{BLACK}" stroke-width="2.5"/>')
# the last lines: her open palm, cupped upward at the bottom, takes the last tear: "take me up in your lap"
o.append(f'<path {NS} d="M28 1000C24 985 10 975 8 955C6 940 10 928 16 926C22 925 24 934 26 942C36 950 64 950 74 942C76 932 80 922 86 922C92 922 94 932 92 948C90 972 76 985 72 1000Z" fill="{BLUE_RIM}" stroke="{BLACK}" stroke-width="3"/>')
o.append(f'<path {NS} d="M80 926L82 944M88 928L88 946" stroke="{BLACK}" stroke-width="2" fill="none"/>')
o.append(f'<ellipse cx="50" cy="968" rx="9" ry="4.5" fill="{SINDUR}"/><ellipse cx="86" cy="924" rx="3.5" ry="1.8" fill="{SINDUR}"/><ellipse cx="17" cy="928" rx="3.5" ry="1.8" fill="{SINDUR}"/>')
for y in (360, 540, 780, 880):
    o.append(tear(50, y, .7, SQ, NS))
o.append(tear(50, 938, .8, SQ, NS))
o.append('</g></svg>')
open(OUT + '/kk1_side.svg', 'w').write(''.join(o))

# ---------------- small piece that travels down with the reader: one tin tear
open(OUT + '/kk1_tear.svg', 'w').write(
    f'<svg viewBox="-12 -17 24 35">'
    f'<path d="M0 -14C4 -6 9 0 9 6C9 12 5 16 0 16C-5 16 -9 12 -9 6C-9 0 -4 -6 0 -14Z" fill="{TIN}" stroke="{BLACK}" stroke-width="2"/>'
    f'<path d="M-4 4C-4 1 -2 -2 0 -5" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/></svg>')
