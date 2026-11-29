"""Broke to Rich variant 22 — "Dr John Smith's shoes at every rank." One everyday thing upgrading rank by rank, seen
through a big zoom lens on his feet: taped-up sneakers with the sole peeling, coffee-stained hospital clogs, fresh
running shoes, polished leather lace-ups, then handmade loafers with gold buckles on a marble floor. Dr John Smith stands
beside the lens in that rank's outfit; the room, the floor and the career card upgrade with every step.
The shoes and the bank amounts after the $2,000 start are illustrative. Music: upbeat.
Video: python3 b2r_22_shoes.py <out.mp4>     Preview: python3 b2r_22_shoes.py preview <sheet.jpg>
One frame: python3 b2r_22_shoes.py frame <scene> <t> <out.jpg>"""
from common import *
from fullgame_02 import BANK, OUT

LX, LY, LR = 330, 880, 284      # the zoom lens
DX, FOOT = 836, 1218            # the doctor
FLY = LY + 104                  # floor line inside the lens
LEGS = ['#7aa9a3', '#128778', '#277c89', '#33475b', '#1c2530']
FLOOR = ['#3a302a', '#b9c9d4', '#d9b68c', '#7a4a2a', '#fbf7ef']
WALL = [['#2a333f', '#1b212a'], ['#e3f2f5', '#c6e2e8'], ['#f9e2b8', '#f0bd8c'], ['#17463f', '#0b2622'], ['#5a2a6a', '#f2707a']]


def _upper(x, y, L):
    """Side-view shoe outline, heel at x, toe pointing right, sole line at y."""
    p = skia.Path(); p.moveTo(x, y); p.lineTo(x + L * .96, y)
    p.cubicTo(x + L * 1.04, y, x + L * 1.02, y - L * .2, x + L * .86, y - L * .24)
    p.cubicTo(x + L * .7, y - L * .28, x + L * .56, y - L * .34, x + L * .44, y - L * .5)
    p.lineTo(x + L * .08, y - L * .5); p.cubicTo(x + L * .0, y - L * .4, x - L * .02, y - L * .16, x, y); p.close()
    return p


def _leg(c, x, y, L, col, sock, cuff_y=.64):
    rr(c, x + L * .1, y - L * .66, L * .32, L * .22, 10, P(sock))
    c.drawRect(skia.Rect.MakeXYWH(x + L * .06, y - L * 2.2, L * .4, L * (2.2 - cuff_y)), P(col))


def _laces(c, x, y, L, col, n=4, w=7):
    for i in range(n):
        u = i / (n - 1); px = x + L * (.47 + u * .2); py = y - L * (.47 - u * .15)
        c.drawLine(px - L * .035, py + L * .06, px + L * .04, py - L * .02, P(col, stroke=w))


def s_sneaker(c, x, y, L, t, front):   # intern: taped up, sole peeling
    _leg(c, x, y, L, LEGS[0], '#e5484d' if front else '#3a8fd6')
    c.drawPath(_upper(x, y - L * .06, L), P('#cfc8ba' if front else '#b3ac9f'))
    c.drawPath(_upper(x, y - L * .06, L), P('#8d8678', stroke=5))
    rr(c, x - L * .02, y - L * .08, L * .62, L * .08, 8, P('#8d8678'))                         # sole, rear part
    c.save(); c.rotate(9 + math.sin(t * 5) * 3, x + L * .6, y - L * .04)                        # flapping toe sole
    rr(c, x + L * .58, y - L * .08, L * .44, L * .08, 8, P('#8d8678')); c.restore()
    for dx in (.62, .7):                                                                        # duct tape
        c.save(); c.rotate(-14, x + L * dx, y - L * .2)
        rr(c, x + L * dx, y - L * .36, L * .09, L * .34, 4, P('#aab4bd')); c.drawLine(x + L * dx + 4, y - L * .3, x + L * dx + L * .09 - 4, y - L * .3, P('#8a96a0', stroke=3)); c.restore()
    c.drawCircle(x + L * .9, y - L * .16, L * .05, P('#3a302a'))                                # hole at the toe
    _laces(c, x, y - L * .06, L, '#f4f1ea', 3)
    q = skia.Path(); q.moveTo(x + L * .46, y - L * .5); q.quadTo(x + L * .56, y - L * .7, x + L * .66, y - L * .52); c.drawPath(q, P('#f4f1ea', stroke=6))  # loose lace
    for sx, sy in ((.2, .3), (.34, .22), (.14, .16)): c.drawCircle(x + L * sx, y - L * sy, L * .025, P('#8d8678', 150))


def s_clog(c, x, y, L, t, front):      # resident: hospital clogs
    _leg(c, x, y, L, LEGS[1], '#ffffff')
    p = skia.Path(); p.moveTo(x, y - L * .1); p.lineTo(x + L * .96, y - L * .1)
    p.cubicTo(x + L * 1.06, y - L * .12, x + L * 1.04, y - L * .42, x + L * .8, y - L * .46)
    p.cubicTo(x + L * .64, y - L * .5, x + L * .52, y - L * .5, x + L * .44, y - L * .44)
    p.lineTo(x + L * .1, y - L * .3); p.cubicTo(x + L * .02, y - L * .28, x - L * .01, y - L * .2, x, y - L * .1); p.close()
    c.drawPath(p, P('#f7f9fb' if front else '#dfe6ec')); c.drawPath(p, P('#b9c9d4', stroke=5))
    rr(c, x - L * .03, y - L * .12, L * 1.04, L * .12, 12, P('#17a394'))
    for i in range(6): c.drawCircle(x + L * (.58 + (i % 3) * .1), y - L * (.34 - (i // 3) * .1), L * .026, P('#9fb2c2'))
    c.drawArc(skia.Rect.MakeXYWH(x + L * .04, y - L * .44, L * .44, L * .3), 200, 110, False, P('#b9c9d4', stroke=10))
    if front:
        c.drawOval(skia.Rect.MakeXYWH(x + L * .2, y - L * .28, L * .22, L * .12), P('#a8763e', 190)); c.drawCircle(x + L * .46, y - L * .2, L * .025, P('#a8763e', 190))


def s_runner(c, x, y, L, t, front):    # registrar: fresh running shoes
    _leg(c, x, y, L, LEGS[2], '#ffffff')
    c.drawPath(_upper(x, y - L * .1, L), P('#3a8fd6' if front else '#2f78b7'))
    tb = skia.Path(); tb.moveTo(x + L * .66, y - L * .1); tb.lineTo(x + L * .98, y - L * .1); tb.cubicTo(x + L * 1.03, y - L * .14, x + L * 1.0, y - L * .28, x + L * .86, y - L * .34); tb.close()
    c.drawPath(tb, P('#ffffff', 60))
    rr(c, x - L * .03, y - L * .13, L * 1.05, L * .13, 18, P('#ffffff')); rr(c, x - L * .03, y - L * .045, L * 1.05, L * .045, 8, P(GOLD))
    z = skia.Path(); z.moveTo(x + L * .16, y - L * .16); z.lineTo(x + L * .3, y - L * .34); z.lineTo(x + L * .36, y - L * .22); z.lineTo(x + L * .5, y - L * .4)
    c.drawPath(z, P(GOLD, stroke=11))
    rr(c, x + L * .02, y - L * .5, L * .09, L * .14, 6, P('#ffffff'))
    _laces(c, x, y - L * .1, L, '#ffffff', 4)
    if front:
        for j, (sx, sy) in enumerate(((1.02, .46), (.2, .62), (.82, .58))): sparkle(c, x + L * sx, y - L * sy, 22 + 12 * abs(math.sin(t * 4 + j)), 255, '#ffffff')


def s_oxford(c, x, y, L, t, front):    # consultant: polished leather lace-ups
    _leg(c, x, y, L, LEGS[3], '#1c2530')
    c.drawPath(_upper(x, y - L * .06, L), P('#7a4a2a' if front else '#643b20'))
    cap = skia.Path(); cap.moveTo(x + L * .74, y - L * .06); cap.lineTo(x + L * .97, y - L * .06); cap.cubicTo(x + L * 1.03, y - L * .08, x + L * 1.01, y - L * .25, x + L * .86, y - L * .3)
    cap.quadTo(x + L * .76, y - L * .2, x + L * .74, y - L * .06); cap.close(); c.drawPath(cap, P('#5a3319'))
    rr(c, x - L * .02, y - L * .06, L * 1.03, L * .06, 6, P('#1c130e')); rr(c, x - L * .02, y - L * .12, L * .26, L * .12, 6, P('#1c130e'))
    c.drawArc(skia.Rect.MakeXYWH(x + L * .1, y - L * .44, L * .5, L * .3), 205, 70, False, P('#ffffff', 150, stroke=9))
    c.drawArc(skia.Rect.MakeXYWH(x + L * .78, y - L * .28, L * .2, L * .16), 250, 70, False, P('#ffffff', 170, stroke=7))
    _laces(c, x, y - L * .06, L, '#1c130e', 4, 6)


def s_loafer(c, x, y, L, t, front):    # ED Director: handmade loafers, gold buckles
    _leg(c, x, y, L, LEGS[4], '#17b3a3', cuff_y=.6)
    p = skia.Path(); p.moveTo(x, y - L * .05); p.lineTo(x + L * .97, y - L * .05)
    p.cubicTo(x + L * 1.04, y - L * .07, x + L * 1.02, y - L * .2, x + L * .88, y - L * .23)
    p.cubicTo(x + L * .72, y - L * .26, x + L * .6, y - L * .3, x + L * .5, y - L * .38)
    p.lineTo(x + L * .1, y - L * .44); p.cubicTo(x + L * .0, y - L * .36, x - L * .02, y - L * .16, x, y - L * .05); p.close()
    c.drawPath(p, P('#14181d' if front else '#0b0e11'))
    rr(c, x - L * .02, y - L * .05, L * 1.02, L * .05, 6, P('#c98f1f')); rr(c, x - L * .02, y - L * .1, L * .24, L * .1, 6, P('#c98f1f'))
    c.save(); c.rotate(-16, x + L * .62, y - L * .26)
    rr(c, x + L * .5, y - L * .36, L * .26, L * .1, 8, P('#2a3038'))
    rr(c, x + L * .56, y - L * .385, L * .14, L * .15, 8, grad(x + L * .56, 0, x + L * .7, 0, ['#ffe9a8', '#f5b83d', '#c98f1f'])); rr(c, x + L * .59, y - L * .35, L * .08, L * .08, 4, P('#14181d')); c.restore()
    c.drawArc(skia.Rect.MakeXYWH(x + L * .08, y - L * .42, L * .5, L * .3), 205, 70, False, P('#ffffff', 170, stroke=9))
    c.drawArc(skia.Rect.MakeXYWH(x + L * .78, y - L * .22, L * .2, L * .14), 250, 70, False, P('#ffffff', 190, stroke=7))
    if front:
        for j in range(5):
            a = j * math.pi * .4 + t * 1.4; sparkle(c, x + L * .5 + math.cos(a) * L * .62, y - L * .34 + math.sin(a) * L * .36, 30 * abs(math.sin(t * 3 + j)), 255, '#fff6d8')


SHOES = [s_sneaker, s_clog, s_runner, s_oxford, s_loafer]
NAME = ['Taped-up sneakers.', 'Hospital clogs. Coffee-stained.', 'Fresh running shoes.', 'Polished leather. Real laces.', 'Handmade loafers. Gold buckles.']
LIGHT = (1, 2)


def lens(c, i, t, slide=True):
    """The zoom lens on his feet, with pointer lines to the doctor."""
    for ang in (-52, 40):
        a = math.radians(ang); c.drawLine(LX + math.cos(a) * LR, LY + math.sin(a) * LR, DX - 20, FOOT - 20, P('#ffffff', 150, stroke=6))
    c.drawCircle(DX, FOOT - 14, 96, P('#ffffff', 220, stroke=8))
    c.drawCircle(LX, LY + 14, LR + 10, P('#000000', 100, blur=30))
    clip = skia.Path(); clip.addCircle(LX, LY, LR); c.save(); c.clipPath(clip, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(LX - LR, LY - LR, 2 * LR, 2 * LR), grad(0, LY - LR, 0, FLY, WALL[i]))
    c.drawRect(skia.Rect.MakeXYWH(LX - LR, FLY - 40, 2 * LR, LR), P(FLOOR[i]))
    if i == 0:
        cr = skia.Path(); cr.moveTo(LX - 220, FLY + 30); cr.lineTo(LX - 120, FLY + 60); cr.lineTo(LX - 60, FLY + 40); cr.lineTo(LX + 40, FLY + 90); c.drawPath(cr, P('#241d18', stroke=6))
    elif i == 1:
        for k in range(-3, 4): c.drawLine(LX + k * 110, FLY - 40, LX + k * 150, FLY + 130, P('#9fb2c2', stroke=4))
    elif i == 2:
        for k in range(4): c.drawLine(LX - LR, FLY + k * 44, LX + LR, FLY + k * 44, P('#c79a63', stroke=4))
    elif i == 3:
        for k in range(4): c.drawLine(LX - LR, FLY + k * 44, LX + LR, FLY + k * 44, P('#5a3319', stroke=4))
    else:
        for k in range(-3, 4): c.drawLine(LX + k * 120 - 60, FLY - 40, LX + k * 120 + 60, FLY + 130, P('#e3dccb', stroke=5))
        c.drawRect(skia.Rect.MakeXYWH(LX - LR, FLY - 46, 2 * LR, 10), P(GOLD))
    dx = (1 - ease(t / .42)) * -620 if slide else 0
    c.save(); c.translate(dx, 0)
    L = 250
    c.drawOval(skia.Rect.MakeXYWH(LX - 230, FLY - 4, 470, 40), P('#000000', 70, blur=10))
    SHOES[i](c, LX - 62, FLY - 16, L, t, False)
    SHOES[i](c, LX - 212, FLY + 16, L, t, True)
    c.restore(); c.restore()
    c.drawCircle(LX, LY, LR, P('#ffffff', stroke=16)); c.drawCircle(LX, LY, LR + 12, P(GOLD if i == 4 else TEAL, stroke=8))
    c.drawArc(skia.Rect.MakeXYWH(LX - LR + 34, LY - LR + 34, 2 * LR - 68, 2 * LR - 68), 200, 50, False, P('#ffffff', 90, stroke=14))


def room(c, i, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, 1160, WALL[i] if i < 4 else ['#1b1440', '#5a2a6a', '#f2707a', '#ffc37d']))
    if i == 0:      # bare room
        fl = 200 if (t * 7) % 5 > .5 else 90
        c.drawLine(668, 0, 668, 540, P('#39424e', stroke=6)); c.drawCircle(668, 570, 34, P('#fff3c4', fl)); c.drawCircle(668, 580, 220, P('#fff3c4', fl * .2, blur=90))
        cr = skia.Path(); cr.moveTo(990, 640); cr.lineTo(960, 720); cr.lineTo(995, 790); cr.lineTo(970, 880); c.drawPath(cr, P('#141a21', stroke=5))
    elif i == 1:    # hospital corridor
        c.drawRect(skia.Rect.MakeXYWH(0, 980, W, 16), P('#9fd4cf'))
        c.drawCircle(668, 590, 62, P('#ffffff')); c.drawCircle(668, 590, 62, P('#5b7083', stroke=9)); c.drawLine(668, 590, 668, 548, P(INK, stroke=7)); c.drawLine(668, 590, 640, 590, P(INK, stroke=7))
    elif i == 2:    # hallway at home, shoe rack
        c.drawCircle(668, 640, 90, P('#fff3c4', 90, blur=40)); sh = skia.Path(); sh.moveTo(642, 560); sh.lineTo(694, 560); sh.lineTo(728, 630); sh.lineTo(608, 630); sh.close(); c.drawPath(sh, P('#c0563a')); c.drawLine(668, 500, 668, 560, P('#5a3b24', stroke=6))
    elif i == 3:    # his own office
        rr(c, 560, 530, 180, 136, 8, P(GOLD)); rr(c, 572, 542, 156, 112, 4, P('#fdf9ee'))
        for k, wd in enumerate((110, 80, 96)): c.drawLine(650 - wd / 2, 572 + k * 24, 650 + wd / 2, 572 + k * 24, P('#9aa7b2', stroke=5))
        c.drawCircle(706, 636, 10, P('#e5484d'))
    else:           # mansion
        c.drawCircle(540, 1000, 240, P('#ffe2a6', 90, blur=70)); c.drawCircle(540, 1000, 120, P('#fff0c4'))
        for x in (680, 1010):
            rr(c, x - 40, 540, 80, 620, 10, P('#f6efe2')); rr(c, x - 58, 520, 116, 44, 10, P(GOLD)); c.drawRect(skia.Rect.MakeXYWH(x - 12, 564, 8, 590), P('#e3dccb'))
    c.drawRect(skia.Rect.MakeXYWH(0, 1150, W, H - 1150), P(FLOOR[i]))
    c.drawRect(skia.Rect.MakeXYWH(0, 1150, W, 10), P(GOLD if i == 4 else '#000000', 255 if i == 4 else 50))
    if i == 4: c.drawCircle(DX, 1000, 260, P(GOLD, 60, blur=80))
    doctor(c, DX, FOOT, 1.0, OUT[i], t, la=10 if i else 7, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else -12,
           mood='tired' if i < 2 else ('happy' if i == 3 else 'ok'))


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    room(c, 0, t); lens(c, 0, t + 1, slide=False)
    title2(c, 'Dr John Smith’s shoes', 'at every rank.', 356, size=92, sub_size=92)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .5: pill(c, LX, LY + LR + 6, 'Intern: taped-up sneakers', GOLD, INK, 36, pop((t - .5) / .3))
    if t > 1.5: badge(c, 0, pop((t - 1.5) / .35))


def _rank(i):
    def f(c, t):
        room(c, i, t); lens(c, i, t)
        k = ease(t / .3); dark = i in LIGHT
        title2(c, RANKS[i], NAME[i], 356, INK if dark else '#ffffff', TEAL_D if dark else GOLD, dy=(1 - k) * -30, a=255 * k, shadow=0 if dark else .35, size=108, sub_size=74)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .25: badge(c, i, pop((t - .25) / .35))
    return f


SC = [(e_hook, 3.0)] + [(_rank(i), 2.7 if i < 4 else 3.3) for i in range(1, 5)] + [(cta2('Start in taped-up sneakers.', 'Climb to ED Director.'), 3.4)]

VOICE = [(0.15, "Doctor John Smith's shoes, at every rank.", 2.7), (3.2, 'Resident. Hospital clogs.', 2.3), (5.9, 'Registrar. Fresh running shoes.', 2.3),
         (8.6, 'Consultant. Polished leather.', 2.3), (11.3, 'E.D. Director. Gold buckles.', 2.9), (14.55, 'Start in taped sneakers. Bedside Bay. Play free.', 3.1)]


def soundtrack(wav):
    import sound
    st = [3.0, 5.7, 8.4, 11.1]
    cues = [(.05, 'pop'), (.5, 'pop'), (1.5, 'pop')] + [(s - .2, 'whoosh') for s in st] + [(s + .3, 'pop') for s in st]
    cues += [(s + .45, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .75, 'cash') for s in st]
    cues += [(12.1, 'ding'), (13.3, 'riser'), (14.4, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=3.0, lift=11.1, cta=14.4, cues=cues, voice=VOICE)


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
