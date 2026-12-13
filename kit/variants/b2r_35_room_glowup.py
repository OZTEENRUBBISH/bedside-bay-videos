"""Broke to Rich variant 35 — "Watch this room. Don't blink." One continuous shot of one room, no cuts: Dr John Smith
stands in his broke Day 1 room and on every promotion the things around him are swapped one at a time with a pop
(mattress on the floor -> a real bed -> a king bed; bare bulb -> lampshade -> chandelier; brick-wall window -> city
view -> floor-to-ceiling sunset; rent notice -> RENT PAID -> art; noodle cup on a crate -> plants; bare boards -> rug
-> marble), the wall is repainted, his outfit changes and the career card climbs. A different treatment from the
"one thing at every rank" cuts: here everything stays on screen and upgrades in place.
The room and the bank amounts after the $2,000 start are illustrative. No real brands. Music: bright.
Video: python3 b2r_35_room_glowup.py <out.mp4>     Preview: python3 b2r_35_room_glowup.py preview <sheet.jpg>
One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
from fullgame_02 import BANK

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
PT = [2.6, 5.5, 8.4, 11.3]                 # the four promotions
DR, DC = 14.6, 3.3                         # room shot, end card
FL = 1150                                  # floor line
SUB = ["Don't blink.", 'A real bed. Rent paid.', 'Fresh paint. A rug. A view.', 'King bed. Real art.', 'Not the same room anymore.']
VOICE = [(.15, "Watch this room. Don't blink.", 2.3), (PT[0] + .25, 'Resident. A real bed.', 2.5), (PT[1] + .25, 'Registrar. Fresh paint. A view.', 2.5),
         (PT[2] + .25, 'Consultant. King bed. Real art.', 2.5), (PT[3] + .25, 'E.D. Director. Not the same room anymore.', 3.0),
         (DR + .15, 'Start broke. Bedside Bay. Play free.', DC - .3)]


def stage(t): return sum(1 for p in PT if t >= p)
def since(t, st, delay=0.0):
    """Seconds since the element's swap for stage st (negative before)."""
    return t - PT[st - 1] - delay if st > 0 else 99.0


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
WALL = [['#2a333f', '#1b212a'], ['#2f3a48', '#202834'], ['#2f5d7c', '#1f4560'], ['#efe6d6', '#dccfb8'], ['#232a52', '#12172f']]
FLOOR = ['#2e2620', '#3a2f26', '#8a6444', '#b98a5c', '#ecebf2']


def shell(c, t, s, a=255):
    c.drawRect(skia.Rect.MakeWH(W, FL), grad(0, 0, 0, FL, WALL[s], a))
    c.drawRect(skia.Rect.MakeXYWH(0, FL, W, H - FL), P(FLOOR[s], a))
    if s < 4:
        for i in range(6): c.drawLine(0, FL + 40 + i * 130, W, FL + 40 + i * 130, P('#000000', 40 * a / 255, stroke=4))
    else:
        for i in range(-3, 9): c.drawLine(i * 180, FL, i * 180 - 260, H, P('#c9c6d6', a, stroke=3));
        for i in range(5): c.drawLine(0, FL + 60 + i * 150, W, FL + 60 + i * 150, P('#c9c6d6', a, stroke=3))
    c.drawRect(skia.Rect.MakeXYWH(0, FL - 14, W, 16), P(['#39424e', '#444e5b', '#f1f5f8', '#ffffff', GOLD][s], a))
    if s < 2:                                                             # cracks + damp patch
        cr = skia.Path(); cr.moveTo(1010, 820); cr.lineTo(985, 890); cr.lineTo(1015, 950); cr.lineTo(992, 1030)
        c.drawPath(cr, P('#141a21', a, stroke=5)); c.drawOval(skia.Rect.MakeXYWH(420, 930, 220, 130), P('#1d242d', 150 * a / 255, blur=24))
    if s == 4:                                                            # gold wall panels
        for x in (40, 560): rr(c, x, 520, 480, 600, 10, P(GOLD, 60 * a / 255, stroke=5))


# ---------------------------------------------------------------- the things in the room
def win0(c):
    rr(c, 90, 570, 250, 290, 10, P('#414c59')); rr(c, 104, 584, 222, 262, 6, P('#5a2f27'))
    for r in range(7):
        for k in range(4): rr(c, 108 + k * 56 - (28 if r % 2 else 0), 588 + r * 37, 50, 31, 3, P('#7a4033'))
    c.drawRect(skia.Rect.MakeXYWH(326, 584, 14, 262), P('#414c59'))
    c.drawLine(215, 584, 215, 846, P('#414c59', stroke=10, cap=False)); c.drawLine(104, 715, 326, 715, P('#414c59', stroke=10, cap=False))
def win1(c):
    rr(c, 70, 540, 330, 340, 12, P('#ffffff')); c.save(); c.clipRect(skia.Rect.MakeXYWH(86, 556, 298, 308))
    c.drawRect(skia.Rect.MakeXYWH(86, 556, 298, 308), grad(0, 556, 0, 864, ['#3b4a8c', '#f08a6a']))
    for i, (bx, bh) in enumerate(((96, 150), (150, 220), (214, 120), (262, 190), (326, 140))):
        rr(c, bx, 864 - bh, 50, bh, 3, P('#1b2340'))
        for j in range(int(bh / 34)): rr(c, bx + 10, 864 - bh + 12 + j * 34, 10, 14, 2, P('#ffd98a')); rr(c, bx + 30, 864 - bh + 12 + j * 34, 10, 14, 2, P('#ffd98a', 150))
    c.restore(); c.drawLine(235, 556, 235, 864, P('#ffffff', stroke=10, cap=False))
def win2(c):
    rr(c, 40, 500, 470, 630, 10, P(GOLD)); c.save(); c.clipRect(skia.Rect.MakeXYWH(54, 514, 442, 602))
    c.drawRect(skia.Rect.MakeXYWH(54, 514, 442, 602), grad(0, 514, 0, 960, ['#272b73', '#8a4a94', '#f2707a', '#ffc37d']))
    c.drawCircle(300, 900, 150, P('#ffe2a6', 110, blur=50)); c.drawCircle(300, 900, 76, P('#fff0c4'))
    c.drawRect(skia.Rect.MakeXYWH(54, 930, 442, 190), grad(0, 930, 0, 1116, ['#3a6fb0', '#1b3a6e']))
    for i in range(5): rr(c, 250 - i * 14, 950 + i * 30, 100 + i * 28, 7, 3, P('#ffe2a6', 170 - i * 24))
    sail = skia.Path(); sail.moveTo(130, 1040); sail.lineTo(130, 960); sail.lineTo(180, 1040); sail.close(); c.drawPath(sail, P('#ffffff')); rr(c, 104, 1040, 96, 16, 8, P('#ffffff'))
    c.restore()
    for x in (201, 348): c.drawLine(x, 514, x, 1116, P(GOLD, stroke=8, cap=False))


def bed0(c):
    rr(c, 50, 1096, 430, 78, 26, P('#b6ae9f'))
    for i in range(7): c.drawLine(96 + i * 54, 1104, 96 + i * 54, 1166, P('#9c9484', stroke=4))
    rr(c, 66, 1056, 150, 58, 24, P('#dcd6ca')); rr(c, 240, 1078, 240, 74, 30, P('#5f6f82'))
def bed1(c):
    rr(c, 40, 960, 30, 230, 10, P('#8a5a36')); rr(c, 470, 1040, 26, 150, 10, P('#8a5a36')); rr(c, 40, 1100, 456, 46, 12, P('#a26c42'))
    rr(c, 56, 1040, 430, 76, 26, P('#f4f1ea')); rr(c, 70, 1004, 140, 60, 24, P('#ffffff')); rr(c, 220, 1034, 270, 84, 30, P('#17a394')); rr(c, 220, 1034, 270, 24, 12, P('#5fd0c4'))
def bed2(c, head='#6b7f95', duvet='#ffffff', trim='#dfe7ee'):
    rr(c, 24, 800, 500, 380, 40, P(head))
    for i in range(3):
        for j in range(2): c.drawCircle(120 + i * 150, 870 + j * 90, 9, P('#000000', 50))
    rr(c, 14, 1080, 540, 110, 24, P('#4a3424')); rr(c, 20, 1010, 528, 120, 40, P(duvet)); rr(c, 20, 1090, 528, 40, 16, P(trim))
    rr(c, 50, 964, 190, 76, 30, P('#ffffff')); rr(c, 260, 964, 190, 76, 30, P('#ffffff')); rr(c, 150, 990, 170, 62, 26, P(trim))
def bed3(c): bed2(c, '#6a3fa8', '#f6f0ff', GOLD); rr(c, 24, 800, 500, 380, 40, P(GOLD, stroke=8))


def light0(c, t):
    ang = math.sin(t * 1.7) * 7; c.save(); c.translate(640, 530); c.rotate(ang)
    c.drawLine(0, 0, 0, 150, P('#11161c', stroke=6)); rr(c, -14, 146, 28, 26, 5, P('#555f6b'))
    c.drawCircle(0, 196, 150, P('#ffe7a0', 46 + 10 * math.sin(t * 9), blur=60)); c.drawCircle(0, 196, 30, P('#fff0b8')); c.restore()
def light1(c, t):
    c.drawLine(640, 530, 640, 600, P('#11161c', stroke=6)); c.drawCircle(640, 700, 190, P('#ffe7a0', 60, blur=70))
    sh = skia.Path(); sh.moveTo(590, 600); sh.lineTo(690, 600); sh.lineTo(730, 700); sh.lineTo(550, 700); sh.close(); c.drawPath(sh, P('#f08c2e')); rr(c, 550, 694, 180, 14, 7, P('#fff0b8'))
def light2(c, t):
    c.drawLine(640, 530, 640, 560, P(GOLD, stroke=8)); c.drawCircle(640, 640, 260, P('#ffe7a0', 60 + 14 * math.sin(t * 5), blur=80))
    for i, dx in enumerate((-150, -75, 0, 75, 150)):
        y = 640 - abs(dx) * .22; arm = skia.Path(); arm.moveTo(640, 570); arm.quadTo(640 + dx, 560, 640 + dx, y); c.drawPath(arm, P(GOLD, stroke=7))
        rr(c, 640 + dx - 9, y, 18, 34, 5, P('#fff8e0')); c.drawCircle(640 + dx, y - 8, 12, P('#fff0b8')); sparkle(c, 640 + dx, y - 8, 20 * abs(math.sin(t * 3 + i)), 255)
        c.drawCircle(640 + dx, y + 58, 9, P('#dff6ff', 220))
    c.drawCircle(640, 572, 22, P(GOLD))


def note(c, top, bot, col):
    c.save(); c.rotate(5, 900, 560); rr(c, 806, 500, 196, 136, 6, P('#f1ece2'))
    text(c, top, 904, 558, 44, col, 900, 'c'); text(c, bot, 904, 606, 34, col, 900, 'c'); rr(c, 880, 488, 50, 22, 4, P('#c9b98f', 220)); c.restore()
def art(c, frame, big=False):
    x, y, w, h = (770, 500, 250, 180) if not big else (590, 760, 180, 230)
    rr(c, x, y, w, h, 6, P(frame)); rr(c, x + 14, y + 14, w - 28, h - 28, 3, P('#fdf8ee'))
    c.drawCircle(x + w * .36, y + h * .45, h * .2, P('#f2707a')); rr(c, x + w * .5, y + h * .32, w * .3, h * .42, 4, P('#2f7fc4')); c.drawLine(x + 26, y + h - 34, x + w - 26, y + h - 50, P(GOLD, stroke=8))


def side0(c, t):
    rr(c, 548, 1090, 130, 90, 6, P('#7a5a3a')); c.drawLine(548, 1120, 678, 1120, P('#5c4129', stroke=4)); c.drawLine(548, 1150, 678, 1150, P('#5c4129', stroke=4))
    cup = skia.Path(); cup.moveTo(574, 1008); cup.lineTo(654, 1008); cup.lineTo(642, 1090); cup.lineTo(586, 1090); cup.close(); c.drawPath(cup, P('#f4f1ea')); rr(c, 568, 1000, 92, 16, 8, P('#e3ded3')); rr(c, 580, 1034, 68, 30, 4, P('#d64545'))
    for i in range(2):
        k = (t * .5 + i / 2) % 1; sx = 600 + i * 28; s = skia.Path(); s.moveTo(sx, 992 - k * 60); s.quadTo(sx + 12, 976 - k * 60, sx, 960 - k * 60); c.drawPath(s, P('#ffffff', 120 * (1 - k), stroke=5))
def plant(c, t, n, pot='#c8643c', h=150):
    rr(c, 570, 1110, 100, 76, 14, P(pot)); rr(c, 560, 1100, 120, 26, 10, P(pot)); c.drawRect(skia.Rect.MakeXYWH(560, 1120, 120, 6), P('#000000', 40))
    for i in range(n):
        a = math.radians(-90 + (i - (n - 1) / 2) * (120 / max(n - 1, 1)) + math.sin(t * 1.6 + i) * 3)
        lf = skia.Path(); lf.moveTo(620, 1104); lf.quadTo(620 + math.cos(a) * h * .5 + 20, 1104 + math.sin(a) * h * .5, 620 + math.cos(a) * h, 1104 + math.sin(a) * h); c.drawPath(lf, P('#1f8f57' if i % 2 else '#27a567', stroke=26))


def rug(c, col, rim): c.drawOval(skia.Rect.MakeXYWH(470, 1176, 560, 76), P(rim)); c.drawOval(skia.Rect.MakeXYWH(490, 1184, 520, 60), P(col))


def room(c, t):
    s = stage(t)
    shell(c, t, max(s - 1, 0))
    if s > 0: shell(c, t, s, 255 * ease(since(t, s) / .35))
    if s >= 2: swap(c, t, {2: lambda c: rug(c, '#17a394', '#0f766e'), 4: lambda c: rug(c, '#7a2d4a', GOLD)}, 750, 1214, .45)
    swap(c, t, {0: win0, 2: win1, 4: win2}, 240, 760, .15)
    swap(c, t, {0: lambda c: light0(c, t), 1: lambda c: light1(c, t), 4: lambda c: light2(c, t)}, 640, 640, .3)
    swap(c, t, {0: lambda c: note(c, 'RENT', 'OVERDUE', '#d64545'), 1: lambda c: note(c, 'RENT', 'PAID', '#1f9d63'), 3: lambda c: art(c, '#3a2a20'), 4: lambda c: art(c, GOLD)}, 900, 580, .45)
    swap(c, t, {0: bed0, 1: bed1, 3: bed2, 4: bed3}, 270, 1080, 0)
    swap(c, t, {0: lambda c: side0(c, t), 2: lambda c: plant(c, t, 3), 3: lambda c: plant(c, t, 5, '#ffffff', 190), 4: lambda c: plant(c, t, 7, GOLD, 230)}, 620, 1080, .6)
    dt = since(t, s) if s else 99
    doctor(c, 850, 1226, .8, OUT[s], t, la=8, ra=-150 + math.sin(t * 7) * 12 if (dt < 1.2 or s == 4) else -10, mood='tired' if s == 0 else 'happy')
    if dt < .5:
        k = dt / .5; c.drawCircle(850, 960, 100 + 300 * k, P('#ffffff', 180 * (1 - k), blur=30)); c.drawRect(skia.Rect.MakeWH(W, H), P('#ffffff', 120 * (1 - clamp(dt / .18))))
    # headline on a dark band so it reads on every wall
    sh = skia.Paint(AntiAlias=True); sh.setShader(skia.GradientShader.MakeLinear(points=[skia.Point(0, 0), skia.Point(0, 620)], colors=[skia.Color(6, 10, 20, 230), skia.Color(6, 10, 20, 225), skia.Color(6, 10, 20, 205), skia.Color(6, 10, 20, 0)]))
    c.drawRect(skia.Rect.MakeWH(W, 620), sh)
    brand_bar(c)
    k = pop(clamp(dt / .3)) if s else 1
    c.save(); c.translate(540, 380); c.scale(.7 + .3 * k, .7 + .3 * k); c.translate(-540, -380)
    title2(c, 'Watch this room.' if s == 0 else RANKS[s] + '.', SUB[s], 356, size=118, sub_size=70, shadow=.5); c.restore()
    if s == 0:
        for j in range(4):                                                # countdown pips to the first promotion
            on = t > .5 + j * .5; c.drawCircle(480 + j * 40, 506, 12, P(GOLD if on else '#ffffff', 255 if on else 80))
    up = clamp(dt / .6) if s else 0
    bank = lerp(BANK[s - 1], BANK[s], eio(dt / 1.2)) if s else 2000
    hud(c, s, bank, s + (up if s else 1) if s else 1, bump=math.sin(up * math.pi) if s else 0)


SC = [(room, DR), (cta2('Start in the broke room.', 'Climb to ED Director.'), DC)]


def soundtrack(wav):
    import sound
    cues = [(.05, 'whoosh')] + [(.5 + j * .5, 'tick') for j in range(4)] + [(p - .5, 'riser') for p in PT]
    for i, p in enumerate(PT):
        cues += [(p, 'impact'), (p + .15, 'pop'), (p + .3, 'pop'), (p + .45, 'pop'), (p + .6, 'pop'), (p + .5, f'step:{i + 1}'), (p + 1.1, 'cash')]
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
