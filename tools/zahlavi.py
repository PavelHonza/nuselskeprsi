"""Generates web/zahlavi.svg: Nusle valley as a screen-print / linocut poster.

Original composition: Vysehrad, Nusle bridge, Pankrac, tenements, a red tram
and playing cards raining from the sky ("prsi" = it rains). Every plane is
printed as fills, then a red misregistered copy of its key lines, then black ink.
"""
import math
import random
import sys

R = random.Random(11)
INK = '#151313'
GHOST = '#ff2e63'
RED = '#e5173f'
RED_D = '#a8102c'
TEAL = '#14a595'
TEAL_D = '#0b6f66'
TEAL_L = '#63d6c3'
CYAN = '#45d0da'
CYAN_L = '#b3f0ef'
CREAM = '#fbf5e2'
SILVER = '#e8eeee'
SUN = '#ffd86b'
PINK = '#ff8fab'
W, H = 1600, 300


def n(x):
    s = '%.1f' % x
    return s[:-2] if s.endswith('.0') else s


class Plane:
    def __init__(self, name):
        self.name = name
        self.fills, self.lines, self.ghost_extra, self.lines_extra, self.top = [], [], [], [], []


planes = []
defs = []


def plane(name):
    p = Plane(name)
    planes.append(p)
    return p


def poly(pts):
    return 'M' + ' L'.join(n(x) + ',' + n(y) for x, y in pts) + 'Z'


# ---------- suits (unit ~22 px tall, centred) ----------
SUIT = {
    'H': 'M0,8C-13,-1 -11,-12 -4.5,-12C-1.5,-12 0,-9.5 0,-7.5C0,-9.5 1.5,-12 4.5,-12C11,-12 13,-1 0,8Z',
    'D': 'M0,-11L8.5,0L0,11L-8.5,0Z',
    'S': 'M0,-11C6,-5 11,-1.5 11,3C11,7 7,9 3,7C3,9 4,11 6,12H-6C-4,11 -3,9 -3,7C-7,9 -11,7 -11,3C-11,-1.5 -6,-5 0,-11Z',
    'C': 'M0,-11.5A4.8,4.8 0 1 1 0,-1.9A4.8,4.8 0 1 1 0,-1.9ZM-5.6,1.6A4.8,4.8 0 1 1 -5.6,1.61ZM5.6,1.6A4.8,4.8 0 1 1 5.6,1.61ZM-1.6,2L-3.6,12H3.6L1.6,2Z',
    'J': 'M0,-11L3,-3.5L11,-3.4L4.7,1.6L7,9.5L0,5L-7,9.5L-4.7,1.6L-11,-3.4L-3,-3.5Z',
}
CLUB = ('<circle cx="0" cy="-6.2" r="4.8"/><circle cx="-5.6" cy="1.6" r="4.8"/>'
        '<circle cx="5.6" cy="1.6" r="4.8"/><path d="M-1.6,2L-3.6,12H3.6L1.6,2Z"/>')


def suit_shape(s, fill):
    if s == 'C':
        return '<g fill="%s" stroke="none">%s</g>' % (fill, CLUB)
    return '<path d="%s" fill="%s" stroke="none"/>' % (SUIT[s], fill)


# ---------- 1. sky ----------
p = plane('sky')
p.fills.append('<rect x="-30" y="-30" width="%d" height="%d" fill="%s"/>' % (W + 60, H + 60, CYAN))
for y, w in zip([4, 10, 17, 25, 34, 44, 55, 67, 80, 94, 109], [2.8, 2.6, 2.4, 2.2, 2, 1.8, 1.6, 1.4, 1.2, 1, .9]):
    x = -20
    segs = []
    while x < W:
        L = R.uniform(50, 260)
        segs.append('M%s,%sH%s' % (n(x), n(y + R.uniform(-1, 1)), n(x + L)))
        x += L + R.uniform(10, 60)
    p.fills.append('<path d="%s" stroke="%s" stroke-width="%s" stroke-linecap="round" fill="none"/>' % (''.join(segs), TEAL_D, n(w)))
SX, SY = 1236, 98
p.fills.append('<circle cx="%d" cy="%d" r="50" fill="%s"/>' % (SX, SY, SUN))
p.lines.append('<circle cx="%d" cy="%d" r="50" stroke-width="2.6"/>' % (SX, SY))
p.lines.append('<circle cx="%d" cy="%d" r="38" stroke-width="1.4" stroke-dasharray="3 6"/>' % (SX, SY))
rays = []
for k in range(30):
    a = math.radians(k * 12 + 4)
    r1, r2 = 60, 60 + (42 if k % 2 else 24)
    rays.append('M%s,%sL%s,%s' % (n(SX + r1 * math.cos(a)), n(SY + r1 * math.sin(a)), n(SX + r2 * math.cos(a)), n(SY + r2 * math.sin(a))))
p.lines.append('<path d="%s" stroke-width="2.4"/>' % ''.join(rays))

# ---------- 2. clouds ----------
p = plane('clouds')


def cloud(cid, circles, plane_, fill=SILVER):
    defs.append('<g id="%s">%s</g>' % (cid, ''.join('<circle cx="%s" cy="%s" r="%s"/>' % (n(x), n(y), n(r)) for x, y, r in circles)))
    plane_.fills.append('<use href="#%s" fill="%s"/>' % (cid, fill))
    plane_.ghost_extra.append('<use href="#%s" filter="url(#ringG)"/>' % cid)
    plane_.lines_extra.append('<use href="#%s" filter="url(#ringK)"/>' % cid)
    curls = []
    for x, y, r in circles:
        if r >= 17:
            curls.append('M%s,%sA%s,%s 0 0 1 %s,%s' % (n(x - .55 * r), n(y + .05 * r), n(.5 * r), n(.5 * r), n(x - .05 * r), n(y - .5 * r)))
        if r >= 26:
            curls.append('M%s,%sa%s,%s 0 1 1 %s,%s' % (n(x - .12 * r), n(y - .18 * r), n(.1 * r), n(.1 * r), n(.16 * r), n(.08 * r)))
    plane_.lines.append('<path d="%s" stroke-width="2"/>' % ''.join(curls))


cloud('cA', [(404, 96, 26), (444, 78, 34), (496, 62, 40), (552, 50, 46), (608, 60, 40), (656, 74, 34), (698, 90, 28),
             (730, 102, 20), (470, 104, 26), (530, 104, 30), (590, 106, 28), (648, 104, 26)], p)
cloud('cB', [(1334, 54, 22), (1372, 40, 30), (1418, 28, 34), (1466, 36, 30), (1508, 46, 24), (1546, 54, 18),
             (1394, 62, 22), (1444, 64, 24), (1494, 66, 20), (1578, 60, 16)], p)
cloud('cC', [(912, 54, 16), (938, 42, 22), (968, 40, 20), (996, 48, 16), (952, 58, 16)], p)

# ---------- 3. Pankrac towers (behind the hill) ----------
p = plane('towers')
for x0, x1, y0, col, mull in [(1372, 1420, 40, CYAN_L, 0), (1428, 1464, 16, TEAL_L, 0), (1474, 1540, 62, CREAM, 11)]:
    p.fills.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x0, y0, x1 - x0, 160 - y0, col))
    p.fills.append('<rect x="%s" y="%d" width="%s" height="%d" fill="url(#hatchV)" opacity=".5"/>' % (n(x1 - (x1 - x0) * .35), y0, n((x1 - x0) * .35), 160 - y0))
    d = ''.join('M%d,%dH%d' % (x0, y, x1) for y in range(y0 + 8, 160, 6))
    d += ''.join('M%d,%dV160' % (x, y0) for x in range(x0 + mull, x1, mull)) if mull else ''
    p.lines.append('<path d="%s" stroke-width="1.1"/>' % d)
    p.lines.append('<rect x="%d" y="%d" width="%d" height="%d" stroke-width="2.4"/>' % (x0, y0, x1 - x0, 160 - y0))
p.lines.append('<path d="M1446,16V-2M1440,6H1452" stroke-width="2"/>')

# ---------- 4. hills ----------
p = plane('hills')
LH = 'M-10,118C40,110 120,103 200,111C260,117 300,140 334,172L334,300L-10,300Z'
RH = 'M1236,300L1236,192C1290,160 1370,134 1450,126C1520,120 1570,120 1610,122L1610,300Z'
for d in (LH, RH):
    p.fills.append('<path d="%s" fill="%s"/>' % (d, TEAL))
    p.fills.append('<path d="%s" fill="url(#hatchD)" opacity=".45"/>' % d)
p.lines.append('<path d="M-10,118C40,110 120,103 200,111C260,117 300,140 334,172" stroke-width="2.8"/>')
p.lines.append('<path d="M1236,192C1290,160 1370,134 1450,126C1520,120 1570,120 1610,122" stroke-width="2.8"/>')
# rocky strata of the Vysehrad cliff
strata = ''.join('M%d,%dq%d,-%d %d,%d' % (x, y, R.randint(14, 26), R.randint(2, 6), R.randint(30, 50), R.randint(-2, 6))
                 for x, y in [(20, 140), (70, 152), (150, 138), (210, 150), (40, 176), (120, 170), (230, 182), (80, 200), (170, 206)])
p.lines.append('<path d="%s" stroke-width="1.6"/>' % strata)

# ---------- 5. Vysehrad: walls and the twin spires ----------
p = plane('vysehrad')
wall = [(14, 116), (14, 102), (56, 98), (64, 90), (86, 90), (92, 98), (196, 102), (204, 94), (226, 94), (232, 106), (268, 122), (262, 128), (14, 124)]
p.fills.append('<path d="%s" fill="%s"/>' % (poly(wall), TEAL_D))
p.lines.append('<path d="%s" stroke-width="2.2"/>' % poly(wall))
church = ('M98,104V40L106,6L114,40V104ZM120,104V40L128,6L136,40V104Z'
          'M136,104V80L166,64L196,80V104Z')
p.lines.append('<path d="%s" fill="currentColor" stroke="none"/>' % church)
p.lines_extra.append('<g fill="%s">%s</g>' % (CREAM, ''.join(
    '<rect x="%s" y="%s" width="5" height="12" rx="2.5"/>' % (x, y) for x, y in [(103.5, 50), (125.5, 50), (103.5, 72), (125.5, 72)]) +
    ''.join('<rect x="%d" y="86" width="5" height="11" rx="2.5"/>' % x for x in (150, 163, 176))))

# ---------- 6. Nusle bridge ----------
p = plane('bridge')
X0, X1, T, B = 236, 1364, 124, 160
for x, w, col in [(520, 30, RED), (566, 28, CREAM), (930, 30, SUN), (1200, 28, PINK)]:
    p.fills.append('<path d="M%d,123V113H%d L%d,106H%d L%d,113H%dV123Z" fill="%s"/>' % (x, x + w * .18, x + w * .3, x + w * .72, x + w * .84, x + w, col))
    p.lines.append('<path d="M%d,123V113H%s L%s,106H%s L%s,113H%dV123Z" stroke-width="1.8"/>' % (x, n(x + w * .18), n(x + w * .3), n(x + w * .72), n(x + w * .84), x + w, ))
    p.lines.append('<path d="M%s,108.5H%s" stroke-width="1.2"/>' % (n(x + w * .34), n(x + w * .68)))
p.fills.append('<rect x="978" y="100" width="56" height="23" rx="3" fill="%s"/>' % CYAN_L)
p.lines.append('<rect x="978" y="100" width="56" height="23" rx="3" stroke-width="1.8"/>')
p.lines.append('<path d="M984,106h8M998,106h8M1012,106h8M1026,106h4" stroke-width="3"/>')
p.fills.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (X0, T, X1 - X0, B - T, SILVER))
p.fills.append('<rect x="%d" y="151" width="%d" height="9" fill="%s"/>' % (X0, X1 - X0, INK))
piers = [462, 687, 913, 1138]
for x in piers:
    for sgn in (-1, 1):
        leg = [(x + sgn * 3, B), (x + sgn * 18, B), (x + sgn * 28, 300), (x + sgn * 6, 300)]
        p.fills.append('<path d="%s" fill="%s"/>' % (poly(leg), SILVER))
        if sgn > 0:
            p.fills.append('<path d="%s" fill="url(#hatchV)" opacity=".7"/>' % poly(leg))
        p.lines.append('<path d="%s" stroke-width="2.6"/>' % poly(leg))
    p.lines.append('<path d="M%d,%dH%d" stroke-width="2"/>' % (x - 22, B + 34, x + 22))
p.lines.append('<rect x="%d" y="%d" width="%d" height="%d" stroke-width="2.8"/>' % (X0, T, X1 - X0, B - T))
p.lines.append('<path d="%s" stroke-width="1"/>' % ''.join('M%d,%sH%d' % (X0, n(y), X1) for y in (133, 137, 141, 144.5, 148)))
p.lines.append('<path d="%s" stroke-width="1.3"/>' % ''.join('M%d,%dV%d' % (x, T, B) for x in range(X0 + 56, X1, 75)))
p.lines.append('<path d="M%d,117H%d%s" stroke-width="1.5"/>' % (X0, X1, ''.join('M%d,117V124' % x for x in range(X0 + 4, X1, 10))))

# ---------- 7. tenements of the Nusle valley ----------
p = plane('houses')
cols = [TEAL, '#1fb7a5', TEAL_L, CYAN_L, CREAM, TEAL, PINK, '#1fb7a5', CREAM]
x = -24
GROUND = 264
while x < W + 10:
    w = R.randint(58, 104)
    h = R.randint(48, 92)
    col = R.choice(cols)
    ang = R.uniform(-2.4, 2.4)
    tr = 'rotate(%s %s %d)' % (n(ang), n(x + w / 2), GROUND)
    top = GROUND - h
    roof = R.choice(['flat', 'gable', 'mansard', 'flat'])
    f, l = [], []
    f.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x, top, w, h, col))
    f.append('<rect x="%s" y="%d" width="%s" height="%d" fill="url(#hatchD)" opacity=".5"/>' % (n(x + w * .66), top, n(w * .34), h))
    if roof == 'gable':
        rp = poly([(x - 3, top), (x + w / 2, top - 20), (x + w + 3, top)])
    elif roof == 'mansard':
        rp = poly([(x - 3, top), (x + 8, top - 14), (x + w - 8, top - 14), (x + w + 3, top)])
    else:
        rp = poly([(x - 4, top), (x - 4, top - 6), (x + w + 4, top - 6), (x + w + 4, top)])
    rcol = RED if roof != 'flat' else TEAL_D
    for cx in R.sample([x + 12, x + w * .5, x + w - 20], R.randint(0, 2)):
        ch = '<rect x="%s" y="%d" width="7" height="14"/>' % (n(cx), top - (26 if roof == 'gable' else 18))
        f.append(ch.replace('/>', ' fill="%s"/>' % TEAL_D))
        l.append(ch.replace('/>', ' stroke-width="1.8"/>'))
    f.append('<path d="%s" fill="%s"/>' % (rp, rcol))
    l.append('<path d="%s" stroke-width="2.2"/>' % rp)
    lit, dark = [], []
    for wy in range(top + 10, GROUND - 26, 17):
        for wx in range(x + 9, x + w - 14, 15):
            r = '<rect x="%d" y="%d" width="7" height="10"/>' % (wx, wy)
            (lit if R.random() < .16 else dark).append(r)
    if lit:
        f.append('<g fill="%s">%s</g>' % (SUN, ''.join(lit)))
        l.append('<g stroke-width="1.2">%s</g>' % ''.join(lit))
    if dark:
        l.append('<g fill="currentColor" stroke="none">%s</g>' % ''.join(dark))
    f.append('<rect x="%d" y="%d" width="%d" height="14" fill="%s"/>' % (x, GROUND - 14, w, TEAL_D if col != TEAL_D else TEAL))
    l.append('<rect x="%d" y="%d" width="10" height="14" fill="currentColor" stroke="none"/>' % (x + w // 2 - 5, GROUND - 14))
    l.append('<path d="M%d,%dH%d" stroke-width="1.6"/>' % (x, GROUND - 14, x + w))
    l.append('<rect x="%d" y="%d" width="%d" height="%d" stroke-width="2.6"/>' % (x, top, w, h))
    p.fills.append('<g transform="%s">%s</g>' % (tr, ''.join(f)))
    p.lines.append('<g transform="%s">%s</g>' % (tr, ''.join(l)))
    x += w + R.randint(-2, 3)

# ---------- 8. street, wires and the red tram ----------
p = plane('tram')
p.fills.append('<rect x="-30" y="%d" width="%d" height="%d" fill="%s"/>' % (GROUND, W + 60, H - GROUND + 30, INK))
cob = ''.join('M%s,%sh%s' % (n(R.uniform(0, W)), n(R.uniform(GROUND + 4, H - 2)), n(R.uniform(5, 12))) for _ in range(260))
p.fills.append('<path d="%s" stroke="#3d3735" stroke-width="2.2" stroke-linecap="round"/>' % cob)
p.fills.append('<path d="M0,279H%dM0,291H%d" stroke="%s" stroke-width="1.8" opacity=".75"/>' % (W, W, CREAM))
p.fills.append('<path d="M0,%dH%d" stroke="%s" stroke-width="2.6"/>' % (GROUND + 1, W, TEAL_L))
p.lines.append('<path d="M0,186H%dM0,190.5H%d" stroke-width="1.3"/>' % (W, W))
p.lines.append('<path d="M612,186V264M1404,186V264M604,186H620M1396,186H1412" stroke-width="2.4"/>')
# headlight beam (tram runs to the left)
p.fills.append('<path d="M832,244L700,230V266L832,252Z" fill="%s" opacity=".45"/>' % SUN)
f, l = [], []
body = 'M846,206H1080Q1094,206 1094,220V258H828V230Q828,206 846,206Z'
f.append('<path d="%s" fill="%s"/>' % (body, RED))
f.append('<rect x="834" y="221" width="256" height="19" fill="%s"/>' % CREAM)
f.append('<path d="M834,221H858V241H832Z" fill="%s"/>' % CYAN_L)
wins = ''.join('<rect x="%d" y="223.5" width="19" height="14" rx="2"/>' % wx for wx in range(866, 1084, 26))
f.append('<g fill="%s">%s</g>' % (CYAN_L, wins))
doors = ''.join('<rect x="%d" y="221" width="16" height="37"/>' % dx for dx in (892, 970, 1048))
f.append('<g fill="%s">%s</g>' % (RED_D, doors))
f.append('<g fill="%s">%s</g>' % (CYAN_L, ''.join('<rect x="%d" y="223.5" width="12" height="15"/>' % (dx + 2) for dx in (892, 970, 1048))))
f.append('<rect x="838" y="209.5" width="44" height="9" fill="%s"/>' % CREAM)
f.append('<rect x="944" y="199" width="50" height="7" fill="%s"/>' % SILVER)
f.append('<circle cx="834" cy="248" r="3.6" fill="%s"/>' % SUN)
l.append('<path d="%s" stroke-width="2.8"/>' % body)
l.append('<rect x="834" y="221" width="256" height="19" stroke-width="1.6"/>')
l.append('<g stroke-width="1.4">%s</g>' % wins)
l.append('<g stroke-width="1.8">%s</g>' % doors)
l.append('<path d="M836,245H1092M836,249.5H1092M836,254H1092" stroke-width="1.1"/>')
l.append('<rect x="838" y="209.5" width="44" height="9" stroke-width="1.4"/>')
l.append('<text x="860" y="217" text-anchor="middle" font-family="Arial Narrow,Arial,sans-serif" font-weight="700" font-size="8" '
         'letter-spacing=".4" fill="currentColor" stroke="none">NUSLE</text>')
l.append('<rect x="944" y="199" width="50" height="7" stroke-width="1.6"/>')
l.append('<path d="M956,199L946,193L968,186.5L990,193L980,199M958,186.5H978" stroke-width="2"/>')
l.append('<path d="M826,258H1096V262H826Z" fill="currentColor" stroke="none"/>')
l.append('<g fill="currentColor" stroke="none">%s</g>' % ''.join('<circle cx="%d" cy="263" r="6"/>' % cx for cx in (858, 880, 1040, 1062)))
tr = 'rotate(-1.6 960 262)'
p.fills.append('<g transform="%s">%s</g>' % (tr, ''.join(f)))
p.lines.append('<g transform="%s">%s</g>' % (tr, ''.join(l)))
p.fills.append('<circle cx="968" cy="185" r="4" fill="%s"/>' % SUN)
p.lines.append('<path d="M968,177V172M968,193V198M960,185H955M976,185H981M962,179L958,175M974,191L978,195M974,179L978,175M962,191L958,195" stroke-width="1.6"/>')
speed = ''.join('M%d,%dH%d' % (1104 + R.randint(0, 30), y, 1104 + R.randint(60, 150)) for y in (210, 218, 226, 234, 242, 250))
p.lines.append('<path d="%s" stroke-width="2.2"/>' % speed)
cloud('cD', [(1110, 252, 14), (1134, 243, 18), (1162, 249, 16), (1188, 255, 13), (1212, 258, 10), (1146, 262, 12), (1176, 264, 10)], p)
for cx in (858, 880):
    p.lines.append('<path d="M%d,268l-10,4M%d,268l-6,8M%d,268l-12,-1" stroke-width="1.6"/>' % (cx - 4, cx - 4, cx - 4))

# ---------- 9. raining cards ----------
p = plane('cards')
dx, dy = -.32, 1
norm = math.hypot(dx, dy)
dx, dy = dx / norm, dy / norm
ink_rain, cream_rain = [], []
for _ in range(64):
    x, y, L = R.uniform(0, W), R.uniform(-10, 240), R.uniform(10, 22)
    seg = 'M%s,%sl%s,%s' % (n(x), n(y), n(dx * L), n(dy * L))
    (ink_rain if R.random() < .62 else cream_rain).append(seg)
p.lines.append('<path d="%s" stroke-width="1.7"/>' % ''.join(ink_rain))
p.fills.append('<path d="%s" stroke="%s" stroke-width="1.5" stroke-linecap="round"/>' % (''.join(cream_rain), CREAM))
CARDS = [(52, 70, 16, '9', 'H', .85), (330, 48, -20, '7', 'H', 1), (430, 170, 12, 'A', 'S', 1), (712, 74, -12, 'K', 'D', 1.35),
         (800, 168, 24, '2', 'C', .95), (905, 52, 18, 'Q', 'H', 1.05), (1060, 128, -26, 'Ž', 'J', 1), (1170, 34, 8, '5', 'D', .85),
         (1330, 168, 22, '8', 'S', 1), (1565, 96, -14, 'J', 'C', .9)]
for cx, cy, ang, rank, s, k in CARDS:
    col = RED if s in 'HD' else (TEAL_D if s == 'J' else None)
    tr = 'translate(%d %d) rotate(%d) scale(%s)' % (cx, cy, ang, n(k))
    f = ['<rect x="-15" y="-21" width="30" height="42" rx="3.5" fill="%s"/>' % CREAM]
    l = ['<rect x="-15" y="-21" width="30" height="42" rx="3.5" stroke-width="2.2"/>']
    txt = ('<text x="-11.5" y="-9" font-family="Arial Narrow,Arial,sans-serif" font-weight="700" font-size="11" stroke="none" fill="%s">%s</text>'
           % ('%s', rank))
    if col:
        f.append(txt % col)
        f.append('<g transform="translate(2 6) scale(.78)">%s</g>' % suit_shape(s, col))
    else:
        l.append(txt % 'currentColor')
        l.append('<g transform="translate(2 6) scale(.78)">%s</g>' % suit_shape(s, 'currentColor'))
    if rank == 'K':
        f.append('<path d="M-8,-1L-6,-9L-2,-4L2,-11L6,-4L10,-9L12,-1Z" fill="%s" transform="translate(-2 -6) scale(.7)"/>' % SUN)
    p.fills.append('<g transform="%s">%s</g>' % (tr, ''.join(f)))
    p.lines.append('<g transform="%s">%s</g>' % (tr, ''.join(l)))
    trail = ''.join('M%s,%sl%s,%s' % (n(cx + ox * k), n(cy - 30 * k), n(-dx * 14 * k), n(-dy * 14 * k)) for ox in (-6, 2, 10))
    p.lines.append('<path d="%s" stroke-width="1.8"/>' % trail)

# ---------- assemble ----------
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" '
       'aria-label="Nuselské údolí jako sítotiskový plakát: Vyšehrad, Nuselský most, Pankrác, červená tramvaj a karty padající z nebe">'
       % (W, H, W, H)]
out.append('<defs>')
out.append('<pattern id="hatchD" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">'
           '<path d="M0,0V6" stroke="%s" stroke-width="1.5"/></pattern>' % INK)
out.append('<pattern id="hatchV" width="4.5" height="10" patternUnits="userSpaceOnUse"><path d="M1,0V10" stroke="%s" stroke-width="1.1"/></pattern>' % INK)
out.append('<filter id="rough" x="-3%" y="-6%" width="106%" height="112%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="5" result="t"/>'
           '<feDisplacementMap in="SourceGraphic" in2="t" scale="3.2" xChannelSelector="R" yChannelSelector="G"/></filter>')
for fid, col in (('ringK', INK), ('ringG', GHOST)):
    out.append('<filter id="%s" x="-15%%" y="-25%%" width="130%%" height="150%%"><feMorphology in="SourceAlpha" operator="dilate" radius="2.4" result="d"/>'
               '<feComposite in="d" in2="SourceAlpha" operator="out" result="r"/><feFlood flood-color="%s"/><feComposite in2="r" operator="in"/></filter>' % (fid, col))
out.append('<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="9" stitchTiles="stitch"/>'
           '<feColorMatrix values="0 0 0 0 .08  0 0 0 0 .07  0 0 0 0 .07  3 0 0 0 -1.75"/></filter>')
out.extend(defs)
out.append('</defs>')
for p in planes:
    out.append('<g filter="url(#rough)">')
    out.append('<g>%s</g>' % ''.join(p.fills))
    out.append('<g transform="translate(4 3)" opacity=".9"><use href="#L-%s" color="%s"/>%s</g>' % (p.name, GHOST, ''.join(p.ghost_extra)))
    out.append('<g color="%s"><g id="L-%s" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">%s</g></g>'
               % (INK, p.name, ''.join(p.lines)))
    out.append(''.join(p.lines_extra))
    out.append('</g>')
out.append('<rect width="%d" height="%d" filter="url(#grain)" opacity=".5"/>' % (W, H))
out.append('</svg>')
svg = '\n'.join(out)
open(sys.argv[1], 'w', encoding='utf-8', newline='\n').write(svg)
print(len(svg), 'bytes')
