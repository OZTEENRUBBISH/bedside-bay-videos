"""Broke to Rich variant 45 — "Watch this tree. Don't blink." One continuous shot, no cuts, in the style of
"Watch this room. Don't blink." and the balcony, with a new setting for 25 December: the corner of Dr John Smith's
living room. On every promotion the things in it are swapped one at a time with a pop (a twig in a mug -> a small
tree in a pot -> a tree with lights -> a big tree with a star -> a gold tree that reaches the headline; one
brown-paper parcel -> a growing pile of gifts; bare bulb -> paper chain -> string lights -> gold lanterns; cracked
wall -> a window with snow -> a tall arched window; bare boards -> timber -> marble with a rug), his outfit changes
and the career card climbs. The room and the bank amounts after the $2,000 start are illustrative. No real brands.
Music: bright.
Video: python3 b2r_45_tree.py <out.mp4>     Preview: python3 b2r_45_tree.py preview <sheet.jpg>
One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
from fullgame_02 import BANK

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
PT = [2.7, 5.6, 8.5, 11.4]                 # the four promotions
DR, DC = 14.7, 3.3                         # room shot, end card
FL = 1150                                  # floor line
SUB = ["Don't blink.", 'A real tree. A small one.', 'Lights. Actual gifts.', 'Now it has a star.', 'It needed a taller ceiling.']
VOICE = [(.15, "Watch this tree. Don't blink.", 2.4), (PT[0] + .25, 'Resident. A real tree.', 2.5), (PT[1] + .25, 'Registrar. Lights. And gifts.', 2.5),
         (PT[2] + .25, 'Consultant. Now with a star.', 2.5), (PT[3] + .25, 'E.D. Director. Taller ceiling.', 3.0),
         (DR + .15, 'Start broke. Bedside Bay. Play free.', DC - .3)]
GREEN, GREEN_D, RED = '#1f9d63', '#167a4c', '#e5484d'


def stage(t): return sum(1 for p in PT if t >= p)
def since(t, st, delay=0.0): return t - PT[st - 1] - delay if st > 0 else 99.0


def swap(c, t, versions, cx, cy, delay=0.0):
    """versions: {stage: draw(c)}; draws the newest version at or below the current stage, popping in around (cx, cy)."""
    s = stage(t); keys = sorted(versions); cur = max([k for k in keys if k <= s and since(t, k, delay) >= 0] or [keys[0]])
    dt = since(t, cur, delay)
    c.save()
    if dt < .3:
        k = pop(max(dt, 0) / .3); c.translate(cx, cy); c.scale(.5 + .5 * k, .5 + .5 * k); c.translate(-cx, -cy)
    versions[cur](c); c.restore()
    if 0 <= dt < .45:
        k = dt / .45; c.drawCircle(cx, cy, 60 + 260 * k, P('#ffffff', 170 * (1 - k), blur=24))
        for i in range(6):
            a = i * math.pi / 3 + cx; sparkle(c, cx + math.cos(a) * (90 + 190 * k), cy + math.sin(a) * (90 + 190 * k), 22, 255 * (1 - k), GOLD)


# ---------------------------------------------------------------- walls and floors (cross-faded)
WALL = [['#3a3f47', '#2a2e35'], ['#6b5a4a', '#4a3d33'], ['#7a3f3a', '#4d2630'], ['#1f4f4a', '#12302f'], ['#1a2350', '#0c1230']]
FLOOR = ['#4a3a2c', '#6b4f38', '#8a6444', '#a87a50', '#e3e0ea']


def shell(c, t, s, a=255):
    c.drawRect(skia.Rect.MakeWH(W, FL), grad(0, 0, 0, FL, WALL[s], a))
    if s == 0:
        cr = skia.Path(); cr.moveTo(640, 560); cr.lineTo(600, 680); cr.lineTo(660, 760); cr.lineTo(620, 900); c.drawPath(cr, P('#15181d', a, stroke=6))
        rr(c, 40, 700, 150, 190, 8, P('#565d68', a)); c.drawLine(40, 700, 190, 890, P('#3a3f47', a, stroke=5))          # damp patch
    elif s < 3:
        for x in range(0, W, 120): c.drawLine(x, 560, x, FL, P('#000000', 22 * a / 255, stroke=4, cap=False))            # wallpaper stripes
    else:
        for x in (60, 1020): rr(c, x - 16, 560, 32, FL - 560, 6, P('#ffffff', 26 * a / 255))                             # panelling
    rr(c, 0, FL - 26, W, 26, 0, P('#000000', 60 * a / 255))
    c.drawRect(skia.Rect.MakeXYWH(0, FL, W, H - FL), P(FLOOR[s], a))
    if s < 4:
        for i in range(8): c.drawLine(0, FL + 50 + i * 110, W, FL + 50 + i * 110, P('#000000', 50 * a / 255, stroke=4))
        for i in range(-2, 9): c.drawLine(i * 170 + (s * 40), FL, i * 170 - 120 + (s * 40), H, P('#000000', 30 * a / 255, stroke=4))
    else:
        for i in range(-3, 9): c.drawLine(i * 180, FL, i * 180 - 260, H, P('#bdb9cc', a, stroke=3))
        c.drawOval(skia.Rect.MakeXYWH(60, FL + 10, 700, 110), P('#b3261e', a)); c.drawOval(skia.Rect.MakeXYWH(90, FL + 22, 640, 86), P(GOLD, a, stroke=6))


# ---------------------------------------------------------------- the window
def snow(c, t, x, y, w, h):
    for i in range(22):
        sx = x + (i * 97) % w; sy = y + ((i * 53) + t * (60 + i % 5 * 14)) % h; c.drawCircle(sx + math.sin(t * 2 + i) * 8, sy, 4 + i % 3, P('#ffffff', 230))
def win1(c, t):
    rr(c, 640, 640, 300, 330, 10, P('#e9edf1')); c.save(); c.clipRect(skia.Rect.MakeXYWH(656, 656, 268, 298)); c.drawRect(skia.Rect.MakeXYWH(656, 656, 268, 298), grad(0, 656, 0, 954, ['#16204a', '#3a4a86']))
    snow(c, t, 656, 656, 268, 298); c.restore(); c.drawLine(790, 656, 790, 954, P('#e9edf1', stroke=10, cap=False)); c.drawLine(656, 805, 924, 805, P('#e9edf1', stroke=10, cap=False))
def win2(c, t, frame='#f4f1ea', wreath=True):
    rr(c, 560, 600, 440, 430, 14, P(frame)); c.save(); c.clipRect(skia.Rect.MakeXYWH(580, 620, 400, 390)); c.drawRect(skia.Rect.MakeXYWH(580, 620, 400, 390), grad(0, 620, 0, 1010, ['#101a44', '#3a4a86']))
    for i in range(6): rr(c, 580 + i * 70, 930 - (i * 37) % 80, 64, 120, 4, P('#0b1030'))
    snow(c, t, 580, 620, 400, 390); c.restore(); c.drawLine(780, 620, 780, 1010, P(frame, stroke=12, cap=False))
    if wreath:
        c.drawCircle(780, 720, 58, P(GREEN_D, stroke=30)); rr(c, 758, 762, 44, 30, 8, P(RED))
        for i in range(6): c.drawCircle(780 + math.cos(i) * 58, 720 + math.sin(i) * 58, 8, P(RED))
def win3(c, t):
    p = skia.Path(); p.moveTo(520, 1060); p.lineTo(520, 760); p.quadTo(770, 500, 1020, 760); p.lineTo(1020, 1060); p.close()
    c.drawPath(p, P(GOLD, stroke=22)); c.save(); c.clipPath(p, doAntiAlias=True); c.drawRect(skia.Rect.MakeXYWH(500, 560, 540, 520), grad(0, 600, 0, 1060, ['#070b24', '#2a2a6e']))
    for i in range(9):
        bh = 90 + (i * 53) % 150; rr(c, 520 + i * 58, 1060 - bh, 52, bh, 3, P('#0b1030'))
        for j in range(int(bh / 40)): rr(c, 532 + i * 58, 1060 - bh + 14 + j * 40, 12, 16, 2, P('#ffd98a', 255 if (i + j) % 3 else 90))
    snow(c, t, 520, 600, 500, 460); c.restore()
    c.drawLine(770, 640, 770, 1060, P(GOLD, stroke=12, cap=False)); c.drawLine(520, 860, 1020, 860, P(GOLD, stroke=12, cap=False))


# ---------------------------------------------------------------- along the ceiling
def bulb(c, t):
    sw = math.sin(t * 1.6) * 5; c.save(); c.rotate(sw, 460, 540); c.drawLine(460, 540, 460, 650, P('#15181d', stroke=5)); c.drawCircle(460, 676, 60, P('#ffe7a0', 70, blur=26)); c.drawCircle(460, 674, 24, P('#ffe7a0')); c.restore()
def chain(c, t):
    for i in range(18):
        u = (i + .5) / 18; x = u * W; y = 566 + 80 * (1 - (2 * u - 1) ** 2)
        c.drawOval(skia.Rect.MakeXYWH(x - 34, y - 20, 68, 40), P([RED, GREEN, GOLD][i % 3], stroke=14))
def lights(c, t, big=False):
    w = skia.Path(); w.moveTo(0, 548); w.quadTo(540, 700 if not big else 640, W, 548); c.drawPath(w, P('#11161c', stroke=4))
    for i in range(11):
        u = (i + .5) / 11; x = u * W; y = 548 + (76 if not big else 46) * (1 - (2 * u - 1) ** 2); g = .65 + .35 * math.sin(t * 5 + i * 1.7)
        col = GOLD if big else [RED, '#ffe7a0', GREEN, '#5fb8ff'][i % 4]
        if big: c.drawLine(x, y, x, y + 24, P('#11161c', stroke=4)); c.drawCircle(x, y + 60, 64, P(col, 80 * g, blur=28)); rr(c, x - 22, y + 24, 44, 64, 14, P(GOLD)); rr(c, x - 13, y + 34, 26, 44, 7, P('#fff3cf'))
        else: c.drawCircle(x, y + 14, 44, P(col, 110 * g, blur=20)); c.drawCircle(x, y + 14, 14, P(col))


# ---------------------------------------------------------------- the tree
TX = 300
def tree0(c, t):
    rr(c, TX - 150, 1090, 260, 110, 8, P('#8a6444')); rr(c, TX - 150, 1090, 260, 20, 6, P('#a87a50'))                     # a cardboard box for a table
    rr(c, TX - 46, 1000, 92, 92, 12, P('#f4f1ea')); c.drawArc(skia.Rect.MakeXYWH(TX + 30, 1016, 50, 54), -90, 180, False, P('#f4f1ea', stroke=12))
    tw_ = skia.Path(); tw_.moveTo(TX, 1004); tw_.lineTo(TX - 6, 860); tw_.moveTo(TX - 4, 950); tw_.lineTo(TX - 60, 900); tw_.moveTo(TX - 5, 910); tw_.lineTo(TX + 54, 866); c.drawPath(tw_, P('#6b4a2e', stroke=9))
    sw = math.sin(t * 2.2) * 6; c.drawLine(TX + 54, 866, TX + 54 + sw, 900, P('#c9ced6', stroke=3)); c.drawCircle(TX + 54 + sw, 920, 22, P(RED)); c.drawCircle(TX + 47 + sw, 913, 6, P('#ffffff', 170))
def fir(c, t, base, h, w, tiers, col=GREEN, col_d=GREEN_D, lit=False, baubles=0, star=0, pot='#c8643c', gold=False):
    rr(c, TX - 20, base - 70, 40, 74, 6, P('#6b4a2e')); p = skia.Path(); p.moveTo(TX - 70, base - 60); p.lineTo(TX + 70, base - 60); p.lineTo(TX + 54, base + 44); p.lineTo(TX - 54, base + 44); p.close(); c.drawPath(p, P(pot)); rr(c, TX - 80, base - 72, 160, 24, 10, P(pot)); rr(c, TX - 80, base - 72, 160, 8, 4, P('#ffffff', 60))
    top = base - 60 - h; th = h / tiers
    for i in range(tiers - 1, -1, -1):
        y0 = top + i * th * .82; y1 = y0 + th * 1.5; ww = w * (.38 + .62 * (i + 1) / tiers)
        tr = skia.Path(); tr.moveTo(TX, y0); tr.lineTo(TX + ww / 2, y1); tr.quadTo(TX, y1 + 26, TX - ww / 2, y1); tr.close(); c.drawPath(tr, P(col if i % 2 else col_d))
    if gold:
        for i in range(tiers):
            y1 = top + i * th * .82 + th * 1.5; ww = w * (.38 + .62 * (i + 1) / tiers); g = skia.Path(); g.moveTo(TX - ww / 2 + 14, y1 - 26); g.quadTo(TX, y1 + 6, TX + ww / 2 - 14, y1 - 60); c.drawPath(g, P(GOLD, stroke=10))
    n = baubles
    for i in range(n):
        u = (i + .7) / (n + .4); y = top + h * (.2 + .78 * u); ww = w * (.3 + .6 * u) * .8; x = TX + math.sin(i * 2.4) * ww / 2
        col_b = GOLD if gold and i % 2 else [RED, GOLD, '#5fb8ff', '#ffffff'][i % 4]; c.drawCircle(x, y, 17 if h > 400 else 13, P(col_b)); c.drawCircle(x - 5, y - 5, 5, P('#ffffff', 170))
    if lit:
        for i in range(int(h / 34)):
            u = (i + .5) / (h / 34); y = top + h * (.12 + .86 * u); ww = w * (.3 + .6 * u) * .86; x = TX + math.sin(i * 1.9 + 1) * ww / 2; g = .5 + .5 * math.sin(t * 6 + i * 2.1)
            c.drawCircle(x, y, 22, P('#ffe7a0', 120 * g, blur=10)); c.drawCircle(x, y, 7, P('#fff3cf', 120 + 135 * g))
    if star:
        k = 1 + .08 * math.sin(t * 5); c.drawCircle(TX, top - 6, star * 2.4, P('#ffe7a0', 110, blur=star * .9)); sparkle(c, TX, top - 6, star * 1.5 * k, 255, GOLD); c.drawCircle(TX, top - 6, star * .36, P('#fff3cf'))


# ---------------------------------------------------------------- the gifts
def box(c, x, y, w, h, col, rib=None, bow=True):
    rr(c, x, y - h, w, h, 8, P(col)); rr(c, x, y - h, w, 12, 6, P('#ffffff', 50))
    if rib:
        c.drawRect(skia.Rect.MakeXYWH(x + w / 2 - 9, y - h, 18, h), P(rib)); c.drawRect(skia.Rect.MakeXYWH(x, y - h / 2 - 8, w, 16), P(rib))
        if bow: c.drawOval(skia.Rect.MakeXYWH(x + w / 2 - 34, y - h - 26, 34, 28), P(rib)); c.drawOval(skia.Rect.MakeXYWH(x + w / 2, y - h - 26, 34, 28), P(rib))
def gifts0(c):
    box(c, 560, 1196, 110, 64, '#b98a5a'); c.drawLine(560, 1164, 670, 1164, P('#8a6444', stroke=4)); c.drawLine(615, 1132, 615, 1196, P('#8a6444', stroke=4))            # one brown-paper parcel, string
def gifts1(c):
    box(c, 540, 1200, 130, 90, RED, '#ffffff'); box(c, 660, 1204, 90, 60, GREEN, GOLD)
def gifts2(c):
    box(c, 500, 1200, 150, 120, RED, '#ffffff'); box(c, 640, 1204, 120, 86, '#3a8fd6', GOLD); box(c, 560, 1084, 96, 70, GOLD, RED); box(c, 470, 1216, 90, 56, GREEN, '#ffffff', False)
def gifts3(c):
    gifts2(c); box(c, 680, 1122, 84, 64, '#8a63d2', GOLD); box(c, 420, 1150, 86, 96, '#ffffff', RED)
def gifts4(c):
    for i, (x, y, w, h) in enumerate(((430, 1206, 170, 150), (590, 1210, 190, 120), (500, 1060, 130, 100), (640, 1092, 120, 92), (560, 964, 100, 80), (400, 1060, 96, 84), (690, 1004, 84, 70))):
        box(c, x, y, w, h, GOLD if i % 2 == 0 else '#ffffff', RED if i % 2 == 0 else GOLD)
    for i in range(5): sparkle(c, 450 + i * 80, 940 + (i * 67) % 200, 16, 200, '#ffffff')


def scene(c, t):
    s = stage(t)
    shell(c, t, max(s - 1, 0))
    if s > 0: shell(c, t, s, 255 * ease(since(t, s) / .35))
    swap(c, t, {0: lambda c: None, 1: lambda c: win1(c, t), 2: lambda c: win2(c, t, wreath=False), 3: lambda c: win2(c, t, '#ffffff'), 4: lambda c: win3(c, t)}, 780, 820, .45)
    swap(c, t, {0: lambda c: bulb(c, t), 1: lambda c: chain(c, t), 2: lambda c: lights(c, t), 4: lambda c: lights(c, t, True)}, 540, 620, .3)
    swap(c, t, {0: lambda c: tree0(c, t), 1: lambda c: fir(c, t, 1150, 210, 220, 3), 2: lambda c: fir(c, t, 1150, 340, 320, 4, lit=True, baubles=5),
                3: lambda c: fir(c, t, 1150, 440, 400, 5, lit=True, baubles=9, star=26, pot='#f4f1ea'),
                4: lambda c: fir(c, t, 1150, 520, 470, 6, lit=True, baubles=14, star=40, pot=GOLD, gold=True)}, TX, 980, 0)
    swap(c, t, {0: gifts0, 1: gifts1, 2: gifts2, 3: gifts3, 4: gifts4}, 600, 1120, .6)
    dt = since(t, s) if s else 99
    doctor(c, 900, 1226, .8, OUT[s], t, la=8, ra=-150 + math.sin(t * 7) * 12 if (dt < 1.2 or s == 4) else -10, mood='tired' if s == 0 else 'happy')
    if dt < .5:
        k = dt / .5; c.drawCircle(900, 960, 100 + 300 * k, P('#ffffff', 180 * (1 - k), blur=30)); c.drawRect(skia.Rect.MakeWH(W, H), P('#ffffff', 120 * (1 - clamp(dt / .18))))
    sh = skia.Paint(AntiAlias=True); sh.setShader(skia.GradientShader.MakeLinear(points=[skia.Point(0, 0), skia.Point(0, 560)], colors=[skia.Color(6, 10, 20, 235), skia.Color(6, 10, 20, 230), skia.Color(6, 10, 20, 210), skia.Color(6, 10, 20, 0)]))
    c.drawRect(skia.Rect.MakeWH(W, 560), sh)
    brand_bar(c)
    k = pop(clamp(dt / .3)) if s else 1
    c.save(); c.translate(540, 380); c.scale(.7 + .3 * k, .7 + .3 * k); c.translate(-540, -380)
    title2(c, 'Watch this tree.' if s == 0 else RANKS[s] + '.', SUB[s], 356, size=118, sub_size=70, shadow=.5); c.restore()
    if s == 0:
        for j in range(4):
            on = t > .5 + j * .5; c.drawCircle(480 + j * 40, 506, 12, P(GOLD if on else '#ffffff', 255 if on else 80))
    up = clamp(dt / .6) if s else 0
    bank = lerp(BANK[s - 1], BANK[s], eio(dt / 1.2)) if s else 2000
    hud(c, s, bank, s + (up if s else 1) if s else 1, bump=math.sin(up * math.pi) if s else 0)


SC = [(scene, DR), (cta2('Start with a twig in a mug.', 'Climb to ED Director.'), DC)]


def soundtrack(wav):
    import sound
    cues = [(.05, 'whoosh')] + [(.5 + j * .5, 'tick') for j in range(4)] + [(p - .5, 'riser') for p in PT]
    for i, p in enumerate(PT):
        cues += [(p, 'impact'), (p + .02, 'ding'), (p + .3, 'pop'), (p + .45, 'pop'), (p + .6, 'pop'), (p + .5, f'step:{i + 1}'), (p + 1.1, 'cash')]
    cues += [(DR - .7, 'riser'), (DR, 'ding')]
    return sound.build(wav, DR + DC, 'bright', drop=PT[0], lift=PT[2], cta=DR, cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.8), (0, PT[0] + .2), (0, PT[0] + 2.4), (0, PT[1] + .5), (0, PT[1] + 2.4), (0, PT[2] + 2.4), (0, PT[3] + .4), (0, PT[3] + 3.0), (1, 2.5)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 5)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        import sound; print('ENGINE', sound.LAST_ENGINE, 'OVERRUNS', sound.OVERRUNS)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
