"""Broke to Rich variant 44 — "Watch this balcony. Don't blink." One continuous shot, no cuts, in the style of
"Watch this room. Don't blink." with a new setting (outdoors, at night): Dr John Smith stands on the fire escape
outside his broke Day 1 room and on every promotion the things around him are swapped one at a time with a pop
(milk crate -> folding chair -> sun lounger -> hot tub; washing line -> string lights -> gold lanterns; brick wall
-> rooftops -> skyline -> the whole city below; rusty bars -> glass rail; noodle cup on a bucket -> bistro table ->
fire pit; metal grate -> timber deck -> stone), his outfit changes and the career card climbs.
The balcony and the bank amounts after the $2,000 start are illustrative. No real brands. Music: upbeat.
Video: python3 b2r_44_balcony.py <out.mp4>     Preview: python3 b2r_44_balcony.py preview <sheet.jpg>
One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
from fullgame_02 import BANK

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
PT = [2.6, 5.5, 8.4, 11.3]                 # the four promotions
DR, DC = 14.6, 3.3                         # balcony shot, end card
FL = 1150                                  # floor line
SUB = ["Don't blink.", 'A real chair. Some lights.', 'New deck. An actual view.', 'Higher floor. Sun lounger.', 'That is a rooftop now.']
VOICE = [(.15, "Watch this balcony. Don't blink.", 2.3), (PT[0] + .25, 'Resident. A real chair.', 2.5), (PT[1] + .25, 'Registrar. New deck. A view.', 2.5),
         (PT[2] + .25, 'Consultant. Higher floor.', 2.5), (PT[3] + .25, 'E.D. Director. That is a rooftop.', 3.0),
         (DR + .15, 'Start broke. Bedside Bay. Play free.', DC - .3)]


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


# ---------------------------------------------------------------- the view and the floor (cross-faded)
SKY = [['#1a1f29', '#232a36'], ['#1c2340', '#3a3358'], ['#1b2550', '#7a4a86', '#e8826e'], ['#151c4a', '#5a3f8f', '#f0906e'], ['#070b24', '#141a4a', '#2a2a6e']]
FLOOR = ['#2a2f36', '#343a42', '#8a6444', '#a87a50', '#d9d6e0']
TOPS = [0, 700, 820, 940, 1040]            # how high the skyline reaches (lower on screen = you are higher up)


def skyline(c, t, top, a, lit):
    for i in range(12):
        bw = 96; x = i * 92 - 10; bh = (FL - top) * (.45 + .55 * ((i * 37) % 10) / 10)
        rr(c, x, FL - bh, bw, bh + 20, 4, P('#0d1226', a))
        for j in range(int(bh / 46)):
            for k in range(2):
                on = (i * 7 + j * 3 + k * 5) % 4 < lit
                if on: rr(c, x + 20 + k * 36, FL - bh + 16 + j * 46, 18, 22, 3, P('#ffd98a', a * (.6 + .4 * math.sin(t * 2 + i + j * k)) if (i + j) % 5 == 0 else a))


def shell(c, t, s, a=255):
    c.drawRect(skia.Rect.MakeWH(W, FL), grad(0, 0, 0, FL, SKY[s], a))
    if s == 0:                                                            # a brick wall a metre away
        for r in range(24):
            for k in range(9): rr(c, k * 132 - (66 if r % 2 else 0), 480 + r * 30, 126, 25, 3, P('#5a2f27' if (r + k) % 3 else '#6b382e', a))
        rr(c, 700, 640, 200, 250, 6, P('#11161c', a)); rr(c, 714, 654, 172, 222, 4, P('#ffd98a', a * .35))          # a neighbour's window
    else:
        if s == 4:
            for i in range(26): sparkle(c, (i * 211) % 1060 + 10, 500 + (i * 97) % 420, 8 + 6 * abs(math.sin(t * 2 + i)), a * .9)
            c.drawCircle(400, 800, 54, P('#fff3cf', a)); c.drawCircle(424, 786, 48, P('#11163f', a))                 # crescent moon
        if s in (2, 3): c.drawCircle(300, FL - 60, 220, P('#ffd0a0', a * .35, blur=70))
        skyline(c, t, TOPS[s], a, 1 if s == 1 else 2 if s < 4 else 3)
    c.drawRect(skia.Rect.MakeXYWH(0, FL, W, H - FL), P(FLOOR[s], a))
    if s < 2:                                                             # metal grate
        for i in range(-4, 16): c.drawLine(i * 90, FL, i * 90 - 200, H, P('#11151a', a, stroke=5))
        for i in range(8): c.drawLine(0, FL + 30 + i * 100, W, FL + 30 + i * 100, P('#11151a', a, stroke=5))
    elif s < 4:                                                           # timber deck
        for i in range(8): c.drawLine(0, FL + 50 + i * 110, W, FL + 50 + i * 110, P('#000000', 50 * a / 255, stroke=4))
    else:                                                                 # stone
        for i in range(-3, 9): c.drawLine(i * 180, FL, i * 180 - 260, H, P('#b9b6c8', a, stroke=3))
        for i in range(5): c.drawLine(0, FL + 60 + i * 150, W, FL + 60 + i * 150, P('#b9b6c8', a, stroke=3))


# ---------------------------------------------------------------- the things on the balcony
def rail0(c):
    for x in range(20, W, 74): c.drawLine(x, 930, x, FL, P('#5b3a2a', stroke=10, cap=False))
    rr(c, 0, 918, W, 20, 6, P('#6e4632')); rr(c, 0, FL - 16, W, 18, 4, P('#4a2f22'))
    for x in (150, 520, 890): c.drawCircle(x, 928, 9, P('#a35a2c'))       # rust
def rail1(c, top='#dfe7ee'):
    c.drawRect(skia.Rect.MakeXYWH(0, 930, W, FL - 930), P('#bfe9ff', 46))
    for x in (0, 360, 720, 1068): c.drawRect(skia.Rect.MakeXYWH(x, 930, 12, FL - 930), P(top))
    c.drawLine(120, 960, 240, 1110, P('#ffffff', 60, stroke=10)); c.drawLine(800, 960, 920, 1110, P('#ffffff', 60, stroke=10))
    rr(c, 0, 914, W, 20, 8, P(top))


def line0(c, t):
    w = skia.Path(); w.moveTo(0, 560); w.quadTo(540, 640, W, 560); c.drawPath(w, P('#c9ced6', stroke=4))
    for i, (x, col) in enumerate(((150, '#17a394'), (330, '#f4f1ea'), (470, '#f4f1ea'), (910, '#5f6f82'))):
        y = 560 + 80 * (1 - ((x - 540) / 540) ** 2) * .5 + 6; sw = math.sin(t * 2 + i) * 4
        c.save(); c.rotate(sw, x, y)
        if i == 0 or i == 3: rr(c, x - 60, y, 120, 130, 12, P(col)); rr(c, x - 86, y, 40, 70, 10, P(col)); rr(c, x + 46, y, 40, 70, 10, P(col))        # scrub top / shirt
        else: rr(c, x - 16, y, 32, 90, 12, P(col)); rr(c, x - 16, y + 70, 56, 28, 12, P(col))                                                         # a sock
        rr(c, x - 6, y - 10, 12, 26, 3, P('#c8a063')); c.restore()
def lights(c, t, col, big=False):
    w = skia.Path(); w.moveTo(0, 540); w.quadTo(540, 640 if not big else 600, W, 540); c.drawPath(w, P('#11161c', stroke=4))
    for i in range(10):
        u = (i + .5) / 10; x = u * W; y = 540 + (100 if not big else 60) * (1 - (2 * u - 1) ** 2); g = .7 + .3 * math.sin(t * 4 + i * 1.7)
        if big:
            c.drawLine(x, y, x, y + 30, P('#11161c', stroke=4)); c.drawCircle(x, y + 70, 70, P(col, 80 * g, blur=30)); rr(c, x - 26, y + 30, 52, 76, 16, P(GOLD)); rr(c, x - 16, y + 42, 32, 52, 8, P('#fff3cf'))
        else:
            c.drawCircle(x, y + 16, 46, P(col, 90 * g, blur=22)); c.drawCircle(x, y + 16, 15, P(col))


def seat0(c):
    rr(c, 80, 1060, 190, 130, 10, P('#2f6fb5'))
    for i in range(3):
        for j in range(2): rr(c, 100 + i * 56, 1080 + j * 52, 40, 36, 5, P('#1d4a80'))
def seat1(c):
    c.drawLine(90, 1190, 250, 1010, P('#8a96a3', stroke=10)); c.drawLine(250, 1190, 90, 1010, P('#8a96a3', stroke=10))
    rr(c, 70, 1080, 210, 26, 8, P('#e5484d')); rr(c, 62, 920, 30, 180, 8, P('#8a96a3')); rr(c, 62, 930, 44, 120, 10, P('#e5484d'))
def seat2(c, col='#f4f1ea', frame='#8a5a36'):
    lg = skia.Path(); lg.moveTo(40, 1010); lg.lineTo(150, 1110); lg.lineTo(430, 1110); c.drawPath(lg, P(frame, stroke=18))
    c.drawLine(110, 1118, 110, 1190, P(frame, stroke=14)); c.drawLine(400, 1118, 400, 1190, P(frame, stroke=14))
    cu = skia.Path(); cu.moveTo(52, 990); cu.lineTo(160, 1088); cu.lineTo(430, 1088); c.drawPath(cu, P(col, stroke=30))
    rr(c, 40, 960, 80, 46, 20, P(TEAL))
def seat3(c, t):
    rr(c, 30, 1040, 440, 160, 40, P('#3a2a20')); rr(c, 30, 1040, 440, 40, 20, P(GOLD)); c.drawOval(skia.Rect.MakeXYWH(52, 1036, 396, 60), P('#5fd0e8')); c.drawOval(skia.Rect.MakeXYWH(90, 1048, 200, 24), P('#bff2ff', 150))
    for i in range(5):
        k = (t * .5 + i / 5) % 1; sx = 100 + i * 78; s = skia.Path(); s.moveTo(sx, 1030 - k * 150); s.quadTo(sx + 22, 1000 - k * 150, sx, 970 - k * 150); c.drawPath(s, P('#ffffff', 130 * (1 - k), stroke=7))


def table0(c, t):
    b = skia.Path(); b.moveTo(540, 1080); b.lineTo(680, 1080); b.lineTo(660, 1190); b.lineTo(560, 1190); b.close(); c.drawPath(b, P('#6b7482')); rr(c, 532, 1070, 156, 18, 8, P('#8a96a3'))
    cup = skia.Path(); cup.moveTo(574, 990); cup.lineTo(650, 990); cup.lineTo(640, 1070); cup.lineTo(584, 1070); cup.close(); c.drawPath(cup, P('#f4f1ea')); rr(c, 568, 982, 88, 16, 8, P('#e3ded3')); rr(c, 582, 1014, 60, 28, 4, P('#d64545'))
    for i in range(2):
        k = (t * .5 + i / 2) % 1; sx = 598 + i * 28; s = skia.Path(); s.moveTo(sx, 974 - k * 60); s.quadTo(sx + 12, 958 - k * 60, sx, 942 - k * 60); c.drawPath(s, P('#ffffff', 120 * (1 - k), stroke=5))
def table1(c, t, top='#ffffff', pot='#c8643c', n=3):
    c.drawLine(610, 1070, 610, 1180, P('#39424e', stroke=12)); rr(c, 560, 1176, 100, 14, 6, P('#39424e')); rr(c, 520, 1054, 180, 22, 10, P(top))
    rr(c, 580, 990, 60, 64, 10, P(pot))
    for i in range(n):
        a = math.radians(-90 + (i - (n - 1) / 2) * (110 / max(n - 1, 1)) + math.sin(t * 1.6 + i) * 3)
        lf = skia.Path(); lf.moveTo(610, 994); lf.quadTo(610 + math.cos(a) * 60 + 14, 994 + math.sin(a) * 60, 610 + math.cos(a) * 120, 994 + math.sin(a) * 120); c.drawPath(lf, P('#1f8f57' if i % 2 else '#27a567', stroke=20))
def table2(c, t):
    c.drawCircle(610, 1040, 190, P('#ffb04a', 70 + 14 * math.sin(t * 9), blur=60))
    for i in range(5):
        h = 110 + 50 * abs(math.sin(t * 7 + i * 1.9)); x = 550 + i * 30
        fl = skia.Path(); fl.moveTo(x - 24, 1100); fl.quadTo(x - 10, 1100 - h * .6, x, 1100 - h); fl.quadTo(x + 14, 1100 - h * .6, x + 24, 1100); fl.close(); c.drawPath(fl, P('#ff7a2e' if i % 2 else '#ffc23d'))
    rr(c, 500, 1090, 220, 100, 22, P('#4a4f5a')); rr(c, 490, 1080, 240, 26, 12, P(GOLD))


def scene(c, t):
    s = stage(t)
    shell(c, t, max(s - 1, 0))
    if s > 0: shell(c, t, s, 255 * ease(since(t, s) / .35))
    swap(c, t, {0: rail0, 2: rail1, 4: lambda c: rail1(c, GOLD)}, 540, 1040, .15)
    swap(c, t, {0: lambda c: line0(c, t), 1: lambda c: lights(c, t, '#ffe7a0'), 4: lambda c: lights(c, t, '#ffe7a0', True)}, 540, 620, .3)
    swap(c, t, {0: seat0, 1: seat1, 3: seat2, 4: lambda c: seat3(c, t)}, 230, 1090, 0)
    swap(c, t, {0: lambda c: table0(c, t), 2: lambda c: table1(c, t), 3: lambda c: table1(c, t, '#3a2a20', '#ffffff', 5), 4: lambda c: table2(c, t)}, 610, 1080, .6)
    dt = since(t, s) if s else 99
    doctor(c, 880, 1226, .8, OUT[s], t, la=8, ra=-150 + math.sin(t * 7) * 12 if (dt < 1.2 or s == 4) else -10, mood='tired' if s == 0 else 'happy')
    if dt < .5:
        k = dt / .5; c.drawCircle(880, 960, 100 + 300 * k, P('#ffffff', 180 * (1 - k), blur=30)); c.drawRect(skia.Rect.MakeWH(W, H), P('#ffffff', 120 * (1 - clamp(dt / .18))))
    sh = skia.Paint(AntiAlias=True); sh.setShader(skia.GradientShader.MakeLinear(points=[skia.Point(0, 0), skia.Point(0, 560)], colors=[skia.Color(6, 10, 20, 235), skia.Color(6, 10, 20, 230), skia.Color(6, 10, 20, 210), skia.Color(6, 10, 20, 0)]))
    c.drawRect(skia.Rect.MakeWH(W, 560), sh)
    brand_bar(c)
    k = pop(clamp(dt / .3)) if s else 1
    c.save(); c.translate(540, 380); c.scale(.7 + .3 * k, .7 + .3 * k); c.translate(-540, -380)
    title2(c, 'Watch this balcony.' if s == 0 else RANKS[s] + '.', SUB[s], 356, size=118, sub_size=70, shadow=.5); c.restore()
    if s == 0:
        for j in range(4):
            on = t > .5 + j * .5; c.drawCircle(480 + j * 40, 506, 12, P(GOLD if on else '#ffffff', 255 if on else 80))
    up = clamp(dt / .6) if s else 0
    bank = lerp(BANK[s - 1], BANK[s], eio(dt / 1.2)) if s else 2000
    hud(c, s, bank, s + (up if s else 1) if s else 1, bump=math.sin(up * math.pi) if s else 0)


SC = [(scene, DR), (cta2('Start on the fire escape.', 'Climb to ED Director.'), DC)]


def soundtrack(wav):
    import sound
    cues = [(.05, 'whoosh')] + [(.5 + j * .5, 'tick') for j in range(4)] + [(p - .5, 'riser') for p in PT]
    for i, p in enumerate(PT):
        cues += [(p, 'impact'), (p + .15, 'pop'), (p + .3, 'pop'), (p + .6, 'pop'), (p + .5, f'step:{i + 1}'), (p + 1.1, 'cash')]
    cues += [(DR - .7, 'riser'), (DR, 'ding')]
    return sound.build(wav, DR + DC, 'upbeat', drop=PT[0], lift=PT[2], cta=DR, cues=cues, voice=VOICE)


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
