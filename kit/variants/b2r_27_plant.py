"""Broke to Rich variant 27 — "Dr John Smith's plant at every rank." The climb told through the one living thing he
owns, growing out of its pot on every cut. Intern: a dead cactus in a noodle cup on a crate. Resident: the staff room's
plastic plant with a DO NOT WATER note. Registrar: his own fern, still alive, on a wooden stand. Consultant: a fig tree
in a brass pot. ED Director: a palm tree, indoors, in a gold pot. Dr John Smith stands beside it in that rank's outfit
and the career card climbs with every cut. The plants and the bank amounts after the $2,000 start are illustrative.
Music: upbeat.
Video: python3 b2r_27_plant.py <out.mp4>     Preview: python3 b2r_27_plant.py preview <sheet.jpg>
One frame: python3 b2r_27_plant.py frame <scene> <t> <out.jpg>"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 868, 1218
FLOORY = 1150
WALL = [['#27303b', '#181d25'], ['#eaf4f1', '#cfe6e0'], ['#fbe9c9', '#f3c89b'], ['#1d4a52', '#0d2a30'], ['#231a52', '#6a2f73', '#f27a6f', '#ffc98a']]
FLOOR = ['#2b241f', '#b7d2cd', '#c99a66', '#4a2a15', '#f7f2e8']
NAME = ['A dead cactus.', 'Plastic. Shared.', 'His own fern. Still alive.', 'A fig tree. Brass pot.', 'A palm tree. Indoors.']
LIGHT = (1, 2)


def leaf(c, x, y, ang, ln, wd, col, vein=True):
    """A leaf growing from (x, y); ang 0 = straight up."""
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.moveTo(0, 0); p.quadTo(wd, -ln * .5, 0, -ln); p.quadTo(-wd, -ln * .5, 0, 0); c.drawPath(p, P(col))
    if vein: c.drawLine(0, -6, 0, -ln * .86, P('#000000', 36, stroke=4))
    c.restore()


def pot(c, cx, base, w, h, col, rim, taper=.78):
    p = skia.Path(); p.moveTo(cx - w / 2, base - h); p.lineTo(cx + w / 2, base - h); p.lineTo(cx + w / 2 * taper, base); p.lineTo(cx - w / 2 * taper, base); p.close()
    c.drawPath(p, col if not isinstance(col, str) else P(col)); rr(c, cx - w / 2 - 10, base - h - 14, w + 20, 34, 10, rim if not isinstance(rim, str) else P(rim))


def grow(c, x, y, k):
    """Scale the plant up out of its pot."""
    c.translate(x, y); c.scale(.25 + .75 * k, k); c.translate(-x, -y)


def p_cactus(c, t, k):
    x = 330
    rr(c, 150, 990, 360, 190, 8, P('#8a6a44')); c.drawRect(skia.Rect.MakeXYWH(150, 990, 360, 190), P('#6f5334', stroke=6))        # upturned crate
    for j in range(3): rr(c, 166, 1012 + j * 56, 328, 30, 4, P('#a07c52'))
    cup = skia.Path(); cup.moveTo(x - 84, 800); cup.lineTo(x + 84, 800); cup.lineTo(x + 62, 990); cup.lineTo(x - 62, 990); cup.close()
    c.save(); grow(c, x, 800, k)
    c.save(); c.rotate(24, x, 800)                                                                                          # the cactus has given up
    rr(c, x - 44, 590, 88, 220, 44, P('#8f8a55')); rr(c, x - 44, 590, 88, 220, 44, P('#6f6a40', stroke=5))
    for j in range(5): c.drawLine(x - 16 + (j % 2) * 30, 624 + j * 36, x - 16 + (j % 2) * 30, 646 + j * 36, P('#6f6a40', stroke=5))
    arm = skia.Path(); arm.moveTo(x - 44, 720); arm.quadTo(x - 110, 720, x - 104, 780); c.drawPath(arm, P('#8f8a55', stroke=40))
    for sx, sy in ((x + 48, 640), (x + 50, 700), (x - 48, 660)): c.drawLine(sx, sy, sx + (16 if sx > x else -16), sy - 8, P('#d9d2b0', stroke=4))
    c.drawCircle(x + 6, 588, 20, P('#b98a9a')); c.drawCircle(x + 6, 588, 9, P('#8a6470'))                                    # one wilted flower
    c.restore(); c.restore()
    c.drawPath(cup, P('#f4f1ea')); rr(c, x - 94, 786, 188, 26, 10, P('#e3ded3'))
    band = skia.Path(); band.moveTo(x - 78, 850); band.lineTo(x + 78, 850); band.lineTo(x + 70, 920); band.lineTo(x - 70, 920); band.close(); c.drawPath(band, P('#d64545'))
    text(c, 'NOODLES', x, 898, 30, '#ffffff', 900, 'c')
    for j, (fx, fy) in enumerate(((210, 984), (470, 980), (440, 1176))):                                                    # fallen spines / crumbs
        c.drawLine(fx, fy, fx + 22, fy - 4, P('#8f8a55', stroke=6))


def p_plastic(c, t, k):
    x = 330
    rr(c, 60, 1010, 600, 26, 8, P('#9fb2c2'))                                                                               # staff room shelf
    for bx in (130, 590): b = skia.Path(); b.moveTo(bx, 1036); b.lineTo(bx, 1130); b.lineTo(bx + 60, 1036); b.close(); c.drawPath(b, P('#7f93a3'))
    c.save(); grow(c, x, 850, k)
    for j, a in enumerate((-66, -44, -22, 0, 22, 44, 66)):                                                                  # identical, too-green leaves
        leaf(c, x, 856, a, 250 if j % 2 == 0 else 220, 46, '#35d06f', vein=False)
        c.save(); c.translate(x, 856); c.rotate(a); c.drawLine(10, -60, 10, -150, P('#ffffff', 150, stroke=7)); c.restore()   # plastic shine
    c.restore()
    pot(c, x, 1010, 200, 150, '#ffffff', '#e4eaf0')
    c.save(); c.rotate(-5, x, 930); rr(c, x - 78, 880, 156, 104, 4, P('#ffe36e'))                                            # sticky note
    text(c, 'DO NOT', x, 922, 30, INK, 900, 'c'); text(c, 'WATER', x, 956, 30, INK, 900, 'c'); c.restore()
    rr(c, 500, 938, 120, 72, 10, P('#f2707a')); c.drawArc(skia.Rect.MakeXYWH(596, 950, 44, 44), -90, 180, False, P('#f2707a', stroke=10))   # somebody's mug
    text(c, 'STAFF', 560, 986, 24, '#ffffff', 900, 'c')
    text(c, 'It’s plastic.', 64, 592, 44, '#5b7083', 900, a=255 * clamp((t - .9) / .3))
    c.drawLine(210, 612, 236, 672, P('#5b7083', 255 * clamp((t - .9) / .3), stroke=6))


def p_fern(c, t, k):
    x = 330
    rr(c, 190, 980, 280, 26, 8, P('#a06a36'))                                                                               # wooden plant stand
    for lx, tilt in ((214, -8), (446, 8)): c.drawLine(lx, 1006, lx + tilt, 1196, P('#8a5a2c', stroke=18))
    c.drawLine(214, 1100, 446, 1100, P('#8a5a2c', stroke=10))
    c.save(); grow(c, x, 820, k)
    sway = math.sin(t * 2.2) * 2.5
    for j, a in enumerate((-82, -62, -44, -28, -12, 4, 20, 36, 54, 72, 88)):
        leaf(c, x, 826, a + sway * (1 + abs(a) / 60), 270 - abs(a) * 1.1 + (j % 3) * 20, 36, ['#2e9f6b', '#1f8f57', '#47b97e'][j % 3])
    c.restore()
    pot(c, x, 980, 220, 160, '#c0563a', '#d0694c')
    rr(c, x - 64, 890, 128, 46, 8, P('#fdf9ee')); text(c, 'JOHN’S', x, 924, 28, INK, 900, 'c')
    wx = 560                                                                                                                # his watering can
    rr(c, wx - 60, 1090, 120, 106, 14, P(TEAL)); sp = skia.Path(); sp.moveTo(wx - 56, 1150); sp.lineTo(wx - 130, 1084); c.drawPath(sp, P(TEAL, stroke=16))
    c.drawArc(skia.Rect.MakeXYWH(wx + 30, 1100, 70, 80), -90, 180, False, P(TEAL_D, stroke=12)); c.drawCircle(wx - 134, 1080, 16, P(TEAL_D))
    for j in range(3):
        d = (t * 1.1 + j / 3) % 1; c.drawCircle(wx - 150 - j * 8, 1100 + d * 70, 6, P('#7fd0f2', 255 * (1 - d)))


def p_fig(c, t, k):
    x = 330
    c.save(); grow(c, x, 990, k)
    tr = skia.Path(); tr.moveTo(x, 1000); tr.quadTo(x - 26, 820, x + 8, 640); c.drawPath(tr, P('#6a4a2c', stroke=22))
    sway = math.sin(t * 2) * 2
    for j, (ly, a, side) in enumerate(((930, 62, 1), (900, -64, -1), (850, 54, 1), (810, -58, -1), (760, 48, 1), (730, -50, -1), (690, 36, 1), (670, -34, -1), (640, 4, 1))):
        leaf(c, x - 12 + side * 4, ly, a + sway, 190, 86, ['#1f8f57', '#2a7a4b', '#2e9f6b'][j % 3])
    c.restore()
    pot(c, x, 1196, 280, 210, grad(x - 140, 0, x + 140, 0, ['#e3b04a', '#b9841f', '#e3b04a']), '#c98f1f')
    for j in range(3): c.drawLine(x - 110 + j * 12, 1030 + j * 50, x + 110 - j * 12, 1030 + j * 50, P('#8a6412', 120, stroke=4))
    c.drawCircle(x - 170, 760, 150, P('#ffe7a0', 26, blur=60))


def p_palm(c, t, k):
    x = 350
    c.save(); grow(c, x, 990, k)
    tr = skia.Path(); tr.moveTo(x, 1000); tr.quadTo(x - 50, 860, x + 6, 700); c.drawPath(tr, P('#8a6436', stroke=40))
    for j in range(6): c.drawLine(x - 30 + j * 5, 968 - j * 46, x + 14 + j * 2, 960 - j * 46, P('#6f4f28', stroke=6))
    for j, ang in enumerate((-172, -140, -112, -86, -58, -30, 0)):
        a = math.radians(ang + math.sin(t * 1.6 + j) * 3); f = skia.Path(); f.moveTo(x + 6, 700)
        ex, ey = x + 6 + math.cos(a) * 310, 700 + math.sin(a) * 150 + 90
        f.quadTo(x + 6 + math.cos(a) * 170, 700 + math.sin(a) * 190 - 40, ex, ey)
        c.drawPath(f, P(['#1f8f57', '#2e9f6b'][j % 2], stroke=34)); c.drawPath(f, P('#157045', 120, stroke=6))
    c.drawCircle(x - 14, 716, 22, P('#7a5636')); c.drawCircle(x + 26, 722, 20, P('#6f4f28'))
    c.restore()
    pot(c, x, 1200, 320, 210, grad(x - 160, 0, x + 160, 0, ['#ffe9a8', '#f5b83d', '#c98f1f', '#ffe9a8']), GOLD)
    text(c, 'J. S.', x, 1126, 54, '#8a6412', 900, 'c')
    for j in range(6):
        a = j * math.pi / 3 + t * 1.2; sparkle(c, x + math.cos(a) * 300, 900 + math.sin(a) * 280, 30 * abs(math.sin(t * 3 + j)), 255, '#fff6d8')


PLANT = [p_cactus, p_plastic, p_fern, p_fig, p_palm]


def room(c, i, t, k=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, 1160, WALL[i]))
    if i == 0:      # bare room: one cold window, damp patch
        rr(c, 700, 560, 0, 0, 0, P('#000000', 0))
        c.drawOval(skia.Rect.MakeXYWH(30, 620, 300, 170), P('#141a21', 150, blur=30))
        fl = 210 if (t * 7) % 5 > .5 else 90
        c.drawLine(640, 0, 640, 560, P('#39424e', stroke=6)); c.drawCircle(640, 590, 32, P('#fff3c4', fl)); c.drawCircle(640, 600, 210, P('#fff3c4', fl * .2, blur=90))
    elif i == 1:    # staff room: notice strip and a sign
        c.drawRect(skia.Rect.MakeXYWH(0, 760, W, 12), P('#9fd4cf'))
        rr(c, 470, 560, 230, 70, 10, P('#33475b')); text(c, 'STAFF ROOM', 585, 606, 30, '#ffffff', 900, 'c')
    elif i == 2:    # his own place: a sunny window
        rr(c, 60, 540, 0, 0, 0, P('#000000', 0))
        c.drawCircle(160, 600, 260, P('#fff3c4', 70, blur=90))
        rr(c, 520, 540, 170, 250, 10, P('#ffffff')); rr(c, 532, 552, 146, 226, 6, grad(0, 552, 0, 778, ['#8fd3f4', '#dff4fb'])); c.drawCircle(640, 600, 26, P('#ffe36e'))
        c.drawLine(605, 552, 605, 778, P('#ffffff', stroke=8, cap=False)); c.drawLine(532, 665, 678, 665, P('#ffffff', stroke=8, cap=False))
    elif i == 3:    # consultant's office: panelled wall
        for px in range(5): c.drawRect(skia.Rect.MakeXYWH(30 + px * 212, 850, 180, 270), P('#2a626c', 140, stroke=5))
        c.drawRect(skia.Rect.MakeXYWH(0, 820, W, 10), P('#2a626c'))
    else:           # top floor: sunset through the glass
        c.drawCircle(760, 1040, 250, P('#ffe2a6', 90, blur=70)); c.drawCircle(760, 1040, 110, P('#fff0c4'))
        for j, (bx, bw, bh) in enumerate(((0, 110, 260), (120, 80, 380), (700, 90, 300), (800, 130, 420), (940, 140, 280))):
            rr(c, bx, 1150 - bh, bw, bh, 4, P('#2a1f55', 210))
            for q in range(int(bh / 62)):
                for r_ in range(int(bw / 36)):
                    if (j + q * 2 + r_) % 3: c.drawRect(skia.Rect.MakeXYWH(bx + 14 + r_ * 32, 1150 - bh + 18 + q * 56, 14, 22), P('#ffd98a', 200))
        for wx in (0, 540, 1080): c.drawRect(skia.Rect.MakeXYWH(wx - 6, 500, 12, 660), P('#14181d'))
    c.drawRect(skia.Rect.MakeXYWH(0, FLOORY, W, H - FLOORY), P(FLOOR[i]))
    if i == 0:
        for q in range(6): c.drawLine(0, 1190 + q * 130, W, 1190 + q * 130, P('#241d18', stroke=4))
    c.drawRect(skia.Rect.MakeXYWH(0, FLOORY, W, 10), P(GOLD if i == 4 else '#000000', 255 if i == 4 else 50))
    if i == 4: c.drawCircle(DX, 1000, 260, P(GOLD, 60, blur=80))
    doctor(c, DX, FOOT, 1.0, OUT[i], t, la=10 if i else 7, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else (58 + math.sin(t * 4) * 5 if i in (2, 3) else -12),
           mood='tired' if i < 2 else ('happy' if i == 3 else 'ok'))
    c.drawOval(skia.Rect.MakeXYWH(140, 1180, 400, 40), P('#000000', 60, blur=14))
    PLANT[i](c, t, k)


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    room(c, 0, t, 1 + .04 * math.sin(t * 5) * clamp(1 - t / 1.2))
    title2(c, 'Dr John Smith’s plant', 'at every rank.', 356, size=92, sub_size=92)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .6: pill(c, 300, 512, 'Intern: a dead cactus', GOLD, INK, 38, pop((t - .6) / .3))
    if t > 1.5: badge(c, 0, pop((t - 1.5) / .35))


def _rank(i):
    def f(c, t):
        room(c, i, t, pop((t - .1) / .55) if t > .1 else 0)
        k = ease(t / .3); dark = i in LIGHT
        title2(c, RANKS[i], NAME[i], 356, INK if dark else '#ffffff', TEAL_D if dark else GOLD, dy=(1 - k) * -30, a=255 * k, shadow=0 if dark else .35, size=108, sub_size=74)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .25: badge(c, i, pop((t - .25) / .35))
    return f


SC = [(e_hook, 3.0)] + [(_rank(i), 2.7 if i < 4 else 3.3) for i in range(1, 5)] + [(cta2('Start with a dead cactus.', 'Climb to ED Director.'), 3.4)]

VOICE = [(0.15, "Doctor John Smith's plant, at every rank.", 2.7), (3.2, "Resident. It's plastic.", 2.3), (5.9, 'Registrar. His own fern.', 2.3),
         (8.6, 'Consultant. A fig tree.', 2.3), (11.3, 'E.D. Director. A palm tree. Indoors.', 2.9), (14.55, 'Start with a dead cactus. Bedside Bay. Play free.', 3.1)]


def soundtrack(wav):
    import sound
    st = [3.0, 5.7, 8.4, 11.1]
    cues = [(.05, 'pop'), (.6, 'pop'), (1.5, 'ding')] + [(s - .2, 'whoosh') for s in st] + [(s + .15, 'riser') for s in st[3:]] + [(s + .3, 'pop') for s in st]
    cues += [(s + .5, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .8, 'cash') for s in st]
    cues += [(12.3, 'ding'), (13.3, 'riser'), (14.4, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=3.0, lift=8.4, cta=14.4, cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 2.4), (1, 0.3), (1, 2.3), (2, 2.3), (3, 2.3), (4, 0.6), (4, 3.0), (5, 2.5)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 5)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
