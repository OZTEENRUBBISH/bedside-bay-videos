"""Broke to Rich variant 24 — "Dr John Smith's desk at every rank." One place seen at every rank (the style of the
window video): where he sits down to work. Intern: a cardboard box with a borrowed textbook and a noodle cup. Resident:
a shared desk buried in sticky notes and cold coffee. Registrar: his own desk, his own mug, a small name plate.
Consultant: a dark wood desk in his own office with a brass lamp and a framed diploma. ED Director: a marble desk with
a gold name plate in front of the skyline. Dr John Smith stands beside it in that rank's outfit and the career card
climbs with every cut. The desks and the bank amounts after the $2,000 start are illustrative. Music: bright.
Video: python3 b2r_24_desk.py <out.mp4>     Preview: python3 b2r_24_desk.py preview <sheet.jpg>
One frame: python3 b2r_24_desk.py frame <scene> <t> <out.jpg>"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 868, 1218            # the doctor
TOP = 968                       # desk-top line
FLOORY = 1150
WALL = [['#2a333f', '#1b212a'], ['#e3f2f5', '#c6e2e8'], ['#f9e2b8', '#f0bd8c'], ['#17463f', '#0b2622'], ['#1b1440', '#5a2a6a', '#f2707a', '#ffc37d']]
FLOOR = ['#2e2620', '#aecbd4', '#d9b68c', '#5a3319', '#fbf7ef']
NAME = ['A cardboard box.', 'A shared desk. Cold coffee.', 'His own desk. His own mug.', 'Dark wood. Brass lamp.', 'Marble. Gold name plate.']
LIGHT = (1, 2)


def _mug(c, x, y, col, w=64, h=74, steam=None):
    rr(c, x, y - h, w, h, 12, P(col)); c.drawArc(skia.Rect.MakeXYWH(x + w - 16, y - h + 14, 40, 40), -90, 180, False, P(col, stroke=10))
    if steam is not None:
        for j in range(2):
            k = (steam * .5 + j / 2) % 1; sx = x + 18 + j * 26
            s = skia.Path(); s.moveTo(sx, y - h - 8 - k * 50); s.quadTo(sx + 12, y - h - 24 - k * 50, sx, y - h - 40 - k * 50); c.drawPath(s, P('#ffffff', 140 * (1 - k), stroke=5))


def _plate(c, cx, y, label, bg, fg, w=None, size=30):
    w = w or tw(label, size, 900) + 44
    q = skia.Path(); q.moveTo(cx - w / 2, y); q.lineTo(cx + w / 2, y); q.lineTo(cx + w / 2 - 12, y - 56); q.lineTo(cx - w / 2 + 12, y - 56); q.close()
    c.drawPath(q, bg if not isinstance(bg, str) else P(bg)); text(c, label, cx, y - 16, size, fg, 900, 'c')


def d_box(c, t):            # intern: a cardboard box
    x, w = 150, 400
    rr(c, x, TOP, w, 232, 6, P('#b98a55')); c.drawRect(skia.Rect.MakeXYWH(x, TOP, w, 232), P('#a67845', stroke=5))
    for fx, sg in ((x, -1), (x + w, 1)):                                                         # open flaps
        f = skia.Path(); f.moveTo(fx, TOP); f.lineTo(fx + sg * 86, TOP + 60); f.lineTo(fx + sg * 86, TOP + 76); f.lineTo(fx, TOP + 18); f.close(); c.drawPath(f, P('#a67845'))
    rr(c, x + w / 2 - 34, TOP, 68, 232, 2, P('#d9c39a', 200))                                    # packing tape
    c.save(); c.rotate(-6, x + 300, TOP + 150); text(c, 'FRAGILE', x + 300, TOP + 164, 40, '#7a5631', 900, 'c'); c.restore()
    rr(c, x - 6, TOP - 10, w + 12, 16, 6, P('#c79a63'))                                          # the "desk top"
    c.save(); c.rotate(-3, x + 120, TOP - 30)                                                    # borrowed textbook
    rr(c, x + 30, TOP - 62, 210, 50, 6, P('#7b4bb0')); rr(c, x + 36, TOP - 54, 198, 10, 3, P('#f4f1ea')); text(c, 'BORROWED', x + 135, TOP - 22, 22, '#ffffff', 900, 'c'); c.restore()
    cup = skia.Path(); cx = x + 300; cup.moveTo(cx - 44, TOP - 104); cup.lineTo(cx + 44, TOP - 104); cup.lineTo(cx + 32, TOP - 12); cup.lineTo(cx - 32, TOP - 12); cup.close()
    c.drawPath(cup, P('#f4f1ea')); rr(c, cx - 50, TOP - 114, 100, 16, 7, P('#e3ded3')); rr(c, cx - 38, TOP - 80, 76, 30, 2, P('#d64545'))
    c.drawLine(cx + 10, TOP - 112, cx + 50, TOP - 190, P('#d9c39a', stroke=6)); c.drawLine(cx + 22, TOP - 112, cx + 66, TOP - 184, P('#d9c39a', stroke=6))   # chopsticks
    rr(c, x + 20, TOP + 236, 60, 16, 4, P('#39424e'))                                            # he sits on the floor: a flat cushion
    rr(c, 60, FLOORY + 20, 250, 44, 20, P('#5f6f82'))


def d_shared(c, t):         # resident: shared desk, sticky notes, cold coffee
    x, w = 50, 620
    rr(c, x, TOP, w, 28, 8, P('#c9d5dd')); rr(c, x + 20, TOP + 28, w - 40, 190, 6, P('#9fb2c2')); rr(c, x + 20, TOP + 28, w - 40, 16, 0, P('#8ea2b1'))
    for lx in (x + 40, x + w - 60): rr(c, lx, TOP + 218, 20, 40, 4, P('#7f93a3'))
    rr(c, x + 210, TOP - 250, 250, 180, 12, P('#33475b')); rr(c, x + 222, TOP - 238, 226, 156, 6, P('#dff1f4'))    # old shared computer
    rr(c, x + 318, TOP - 70, 34, 56, 4, P('#5b7083')); rr(c, x + 270, TOP - 18, 130, 18, 8, P('#5b7083'))
    cols = ['#ffe36e', '#ff9ec4', '#9be7c4', '#ffe36e', '#8ecbff', '#ff9ec4', '#ffe36e']
    for j, (sx, sy, rot) in enumerate(((228, -234, -6), (300, -240, 5), (372, -230, -4), (236, -160, 4), (318, -150, -7), (392, -162, 6), (160, -150, 8))):
        c.save(); c.rotate(rot, x + sx + 28, TOP + sy + 28); rr(c, x + sx, TOP + sy, 58, 58, 4, P(cols[j]))
        for q in range(2): c.drawLine(x + sx + 10, TOP + sy + 20 + q * 16, x + sx + 46, TOP + sy + 20 + q * 16, P('#000000', 70, stroke=4))
        c.restore()
    for j, mx in enumerate((x + 30, x + 104, x + 500)): _mug(c, mx, TOP, ['#ffffff', '#f2707a', '#ffffff'][j], 56, 64)
    for j in range(4): rr(c, x + 470 + j * 6, TOP - 100 - j * 16, 130, 14, 4, P(['#f4f6f8', '#d6e3ea'][j % 2]))    # stack of charts
    rr(c, x + 186, TOP - 26, 60, 22, 6, P('#1c2530')); c.drawCircle(x + 232, TOP - 15, 5, P('#e5484d', 255 if (t * 3) % 1 < .5 else 80))  # pager


def d_own(c, t):            # registrar: his own desk, his own mug
    x, w = 50, 620
    rr(c, x, TOP, w, 30, 8, P('#c98f52')); rr(c, x, TOP + 8, w, 8, 4, P('#b57d43'))
    for lx in (x + 30, x + w - 54): rr(c, lx, TOP + 30, 24, 226, 6, P('#a06a36'))
    rr(c, x + w - 230, TOP + 30, 176, 150, 6, P('#b57d43')); c.drawCircle(x + w - 142, TOP + 78, 9, P(GOLD)); c.drawCircle(x + w - 142, TOP + 140, 9, P(GOLD)); c.drawLine(x + w - 222, TOP + 106, x + w - 62, TOP + 106, P('#a06a36', stroke=4))
    rr(c, x + 170, TOP - 250, 290, 186, 14, P('#1c2530')); rr(c, x + 182, TOP - 238, 266, 162, 8, P('#eaf6f8'))     # monitor
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x + 182, TOP - 238, 266, 162)); scenes._ecg(c, x + 182, x + 448, TOP - 150, t, TEAL, amp=36, w=5, speed=160, period=150); c.restore()
    rr(c, x + 298, TOP - 64, 34, 50, 4, P('#33475b')); rr(c, x + 250, TOP - 16, 130, 16, 8, P('#33475b'))
    _mug(c, x + 60, TOP, TEAL, steam=t); text(c, 'JOHN', x + 92, TOP - 26, 20, '#ffffff', 900, 'c')
    pot = skia.Path(); px = x + 540; pot.moveTo(px - 36, TOP - 60); pot.lineTo(px + 36, TOP - 60); pot.lineTo(px + 26, TOP); pot.lineTo(px - 26, TOP); pot.close(); c.drawPath(pot, P('#c0563a'))
    for a in (-40, -10, 22, 50):
        f = skia.Path(); f.moveTo(px, TOP - 60); f.quadTo(px + a, TOP - 130, px + a * 1.7, TOP - 170 + abs(a) * .5); c.drawPath(f, P('#2e9f6b', stroke=16))
    _plate(c, x + 110, TOP + 130, 'J. SMITH', '#f4f6f8', INK, size=26)


def d_office(c, t):         # consultant: dark wood, brass lamp, diploma
    x, w = 40, 650
    back = skia.Path(); back.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 240, TOP - 300, 200, 300), 60, 60)); c.drawPath(back, P('#7a2f2f'))   # leather chair behind
    for j in range(3): c.drawCircle(x + 290 + j * 50, TOP - 220, 7, P('#5a1f1f'))
    rr(c, x - 8, TOP, w + 16, 30, 8, P('#6a3f22')); rr(c, x + 10, TOP + 30, w - 20, 232, 8, P('#4a2a15'))
    for px in (x + 30, x + 250, x + 440): rr(c, px, TOP + 54, 180, 180, 8, P('#5a3319')); c.drawRect(skia.Rect.MakeXYWH(px + 14, TOP + 68, 152, 152), P('#6a3f22', stroke=4))
    lx = x + 110                                                                                                   # brass banker's lamp
    rr(c, lx - 50, TOP - 16, 100, 16, 8, P('#c98f1f')); c.drawLine(lx, TOP - 16, lx, TOP - 150, P('#c98f1f', stroke=10))
    sh = skia.Path(); sh.moveTo(lx - 96, TOP - 150); sh.quadTo(lx, TOP - 230, lx + 96, TOP - 150); sh.close(); c.drawPath(sh, P('#1f8f57'))
    c.drawCircle(lx, TOP - 110, 120, P('#ffe7a0', 60 + 12 * math.sin(t * 5), blur=50))
    c.save(); c.rotate(-24, x + 520, TOP - 40); rr(c, x + 512, TOP - 110, 12, 100, 6, P('#14181d')); rr(c, x + 512, TOP - 110, 12, 22, 4, P(GOLD)); c.restore()   # fountain pen
    rr(c, x + 490, TOP - 14, 90, 14, 6, P('#14181d'))
    _plate(c, x + 325, TOP - 2, 'DR J. SMITH', GOLD, INK, size=28)


def d_marble(c, t):         # ED Director: marble desk, gold name plate
    x, w = 30, 680
    rr(c, x - 10, TOP - 4, w + 20, 36, 10, P('#ffffff')); rr(c, x - 10, TOP + 24, w + 20, 10, 4, P(GOLD))
    rr(c, x + 14, TOP + 34, w - 28, 230, 8, grad(x, TOP, x + w, TOP + 260, ['#fbf7ef', '#e9e2d2']))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x + 14, TOP + 34, w - 28, 230))
    for j, (a, b, d) in enumerate(((60, 300, 40), (260, 520, -30), (420, 700, 60), (10, 160, 150))):               # marble veins
        v = skia.Path(); v.moveTo(x + a, TOP + 40 + j * 30); v.quadTo(x + (a + b) / 2, TOP + 120 + d, x + b, TOP + 250); c.drawPath(v, P('#c9c0ad', 150, stroke=4))
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(x + 14, TOP + 34, w - 28, 230), P(GOLD, stroke=6))
    _plate(c, x + 340, TOP + 190, 'ED DIRECTOR', grad(x + 180, 0, x + 500, 0, ['#ffe9a8', '#f5b83d', '#c98f1f']), INK, w=380, size=40)
    text(c, 'DR JOHN SMITH', x + 340, TOP + 232, 26, '#8a7a55', 900, 'c')
    rr(c, x + 60, TOP - 20, 120, 16, 8, P(GOLD)); c.save(); c.rotate(28, x + 120, TOP - 20); rr(c, x + 114, TOP - 150, 12, 132, 6, grad(0, TOP - 150, 0, TOP - 20, ['#ffe9a8', '#c98f1f'])); c.restore()   # gold pen in a stand
    rr(c, x + 250, TOP - 150, 210, 136, 10, P('#14181d')); rr(c, x + 258, TOP - 142, 194, 120, 6, P('#25303d')); rr(c, x + 240, TOP - 14, 230, 12, 6, P('#c9d2da'))   # slim laptop
    c.save(); c.translate(x + 355, TOP - 82); logo(c, -30, -30, 60); c.restore()
    kx = x + 560; c.drawCircle(kx, TOP - 22, 18, P(GOLD, stroke=7)); rr(c, kx + 10, TOP - 34, 70, 30, 10, P('#c01f2e')); c.drawCircle(kx + 60, TOP - 19, 6, P('#ffffff'))    # supercar key
    for j in range(5):
        a = j * math.pi * .4 + t * 1.3; sparkle(c, x + 340 + math.cos(a) * 330, TOP + 110 + math.sin(a) * 130, 28 * abs(math.sin(t * 3 + j)), 255, '#fff6d8')


DESK = [d_box, d_shared, d_own, d_office, d_marble]


def room(c, i, t, slide=True):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, 1160, WALL[i]))
    if i == 0:      # bare room: flickering bulb, crack
        fl = 200 if (t * 7) % 5 > .5 else 90
        c.drawLine(360, 0, 360, 560, P('#39424e', stroke=6)); c.drawCircle(360, 590, 34, P('#fff3c4', fl)); c.drawCircle(360, 600, 220, P('#fff3c4', fl * .2, blur=90))
        cr = skia.Path(); cr.moveTo(1000, 560); cr.lineTo(970, 640); cr.lineTo(1005, 710); cr.lineTo(980, 800); c.drawPath(cr, P('#141a21', stroke=5))
    elif i == 1:    # staff base: whiteboard strip, wall clock
        c.drawRect(skia.Rect.MakeXYWH(0, 900, W, 14), P('#9fd4cf'))
        c.drawCircle(120, 620, 58, P('#ffffff')); c.drawCircle(120, 620, 58, P('#5b7083', stroke=9)); c.drawLine(120, 620, 120, 582, P(INK, stroke=7)); c.drawLine(120, 620, 96, 632, P(INK, stroke=7))
        text(c, '3:40 AM', 120, 716, 28, '#5b7083', 900, 'c')
    elif i == 2:    # small office: corkboard
        rr(c, 60, 540, 230, 150, 8, P('#a06a36')); rr(c, 70, 550, 210, 130, 4, P('#d9b68c'))
        for j, (px, py, col) in enumerate(((90, 566, '#ffffff'), (166, 572, '#ffe36e'), (120, 622, '#9be7c4'), (206, 618, '#ffffff'))): rr(c, px, py, 56, 46, 3, P(col)); c.drawCircle(px + 28, py + 6, 5, P('#e5484d'))
    elif i == 3:    # his own office: framed diploma, bookshelf
        rr(c, 70, 530, 220, 160, 8, P(GOLD)); rr(c, 84, 544, 192, 132, 4, P('#fdf9ee'))
        text(c, 'DIPLOMA', 180, 584, 26, INK, 900, 'c')
        for k, wd in enumerate((130, 96)): c.drawLine(180 - wd / 2, 612 + k * 24, 180 + wd / 2, 612 + k * 24, P('#9aa7b2', stroke=5))
        c.drawCircle(244, 656, 11, P('#e5484d'))
        rr(c, 490, 720, 200, 16, 4, P('#6a3f22'))
        for j, (bw, bh, col) in enumerate(((26, 110, '#c0563a'), (30, 130, '#2f7fd6'), (24, 100, '#f5b83d'), (32, 124, '#1f8f57'), (26, 112, '#7b4bb0'), (30, 96, '#f4f1ea'))):
            bx = 498 + sum((26, 30, 24, 32, 26, 30)[:j]) + j * 2; rr(c, bx, 720 - bh, bw, bh, 3, P(col))
    else:           # top-floor office: skyline through the glass
        c.drawCircle(300, 1010, 240, P('#ffe2a6', 90, blur=70)); c.drawCircle(300, 1010, 110, P('#fff0c4'))
        for j, (bx, bw, bh) in enumerate(((0, 90, 300), (100, 70, 420), (180, 110, 250), (300, 80, 360), (390, 120, 290), (520, 70, 440), (600, 100, 330), (710, 80, 260), (800, 120, 380), (930, 150, 300))):
            rr(c, bx, 1150 - bh, bw, bh, 4, P('#2a1f55', 215))
            for q in range(int(bh / 60)):
                for r_ in range(int(bw / 34)):
                    if (j + q * 3 + r_) % 3: c.drawRect(skia.Rect.MakeXYWH(bx + 12 + r_ * 30, 1150 - bh + 18 + q * 54, 14, 22), P('#ffd98a', 200))
        for wx in (0, 356, 712, 1068): c.drawRect(skia.Rect.MakeXYWH(wx - 6, 500, 12, 660), P('#14181d'))
    c.drawRect(skia.Rect.MakeXYWH(0, FLOORY, W, H - FLOORY), P(FLOOR[i]))
    if i == 0:
        for k in range(6): c.drawLine(0, 1190 + k * 130, W, 1190 + k * 130, P('#241d18', stroke=4))
    c.drawRect(skia.Rect.MakeXYWH(0, FLOORY, W, 10), P(GOLD if i == 4 else '#000000', 255 if i == 4 else 50))
    if i == 4: c.drawCircle(DX, 1000, 260, P(GOLD, 60, blur=80))
    doctor(c, DX, FOOT, 1.0, OUT[i], t, la=10 if i else 7, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else (58 + math.sin(t * 4) * 5 if i in (2, 3) else -12),
           mood='tired' if i < 2 else ('happy' if i == 3 else 'ok'))
    dx = (1 - ease(t / .42)) * -760 if slide else 0
    c.save(); c.translate(dx, 0)
    c.drawOval(skia.Rect.MakeXYWH(40, 1206, 660, 40), P('#000000', 60, blur=14))
    DESK[i](c, t); c.restore()


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    room(c, 0, t, slide=False)
    title2(c, 'Dr John Smith’s desk', 'at every rank.', 356, size=92, sub_size=92)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .5: pill(c, 350, 760, 'Intern: a cardboard box', GOLD, INK, 38, pop((t - .5) / .3))
    if t > 1.5: badge(c, 0, pop((t - 1.5) / .35))


def _rank(i):
    def f(c, t):
        room(c, i, t)
        k = ease(t / .3); dark = i in LIGHT
        title2(c, RANKS[i], NAME[i], 356, INK if dark else '#ffffff', TEAL_D if dark else GOLD, dy=(1 - k) * -30, a=255 * k, shadow=0 if dark else .35, size=108, sub_size=74)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .25: badge(c, i, pop((t - .25) / .35))
    return f


SC = [(e_hook, 3.0)] + [(_rank(i), 2.7 if i < 4 else 3.3) for i in range(1, 5)] + [(cta2('Start at a cardboard box.', 'Climb to ED Director.'), 3.4)]

VOICE = [(0.15, "Doctor John Smith's desk, at every rank.", 2.7), (3.2, 'Resident. A shared desk.', 2.3), (5.9, 'Registrar. His own desk.', 2.3),
         (8.6, 'Consultant. Dark wood.', 2.3), (11.3, 'E.D. Director. Marble and gold.', 2.9), (14.55, 'Start at a cardboard box. Bedside Bay. Play free.', 3.1)]


def soundtrack(wav):
    import sound
    st = [3.0, 5.7, 8.4, 11.1]
    cues = [(.05, 'pop'), (.5, 'pop'), (1.5, 'ding')] + [(s - .2, 'whoosh') for s in st] + [(s + .38, 'impact') for s in st[:1]] + [(s + .3, 'pop') for s in st]
    cues += [(s + .5, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .8, 'cash') for s in st]
    cues += [(12.2, 'ding'), (13.3, 'riser'), (14.4, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'bright', drop=3.0, lift=11.1, cta=14.4, cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 2.4), (1, 0.15), (1, 2.3), (2, 2.3), (3, 2.3), (4, 0.6), (4, 3.0), (5, 2.5)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 5)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
