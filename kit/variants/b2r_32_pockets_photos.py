"""Broke to Rich photo set 32 — "Guess his rank. Dr John Smith just emptied his pockets." A guessing game on a top-down
flat-lay: slide 1 shows one tray of pocket contents with the rank hidden and asks the viewer to comment a guess; slides
2 to 6 empty his pockets at every rank, each on its own tray with taped labels, and slide 4 owns up ("This was slide 1").
Intern: 2 coins, a free-noodles coupon, a borrowed pen, lint. Resident: a to-do sticky note, a pen torch, an oat bar,
three pens. Registrar: trauma shears, a full coffee card, a car key, a roll of tape. Consultant: a fountain pen, his own
business cards, reading glasses, mints. ED Director: an all-access card, a supercar key, a valet ticket, sunglasses.
The last slide carries the Play free button. Every prop and the bank amounts after the $2,000 start are illustrative.
No real brands.
Usage: python3 b2r_32_pockets_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from fullgame_02 import OUT, BANK
from case import chip
from b2r_20_bag_photos import put, sh, hand, tape, badge, surface, header, _poly, two_coins, pen_cheap, granola, car_key, fountain_pen, key_fob, sunglasses

TX, TY, TW_, TH = 50, 530, 980, 706           # the tray
CELLS = [(280, 716), (800, 716), (280, 1016), (800, 1016)]
MYST = 2                                      # the rank shown on slide 1 (Registrar)


# ---------------------------------------------------------------- new things (drawn around 0, 0)
def coupon(c):
    c.save(); c.rotate(-6); sh(c, -116, -70, 232, 140, 6)
    rr(c, -116, -70, 232, 140, 6, P('#ffe36e'))
    dp = P('#8a6a14', stroke=3); dp.setPathEffect(skia.DashPathEffect.Make([10, 8], 0)); rr(c, -104, -58, 208, 116, 4, dp)
    text(c, 'COUPON', 0, -24, 22, '#8a6a14', 900, 'c'); text(c, 'FREE', 0, 16, 44, '#d64545', 900, 'c'); text(c, 'NOODLES', 0, 46, 26, '#d64545', 900, 'c')
    c.drawLine(-116, 30, -70, 70, P('#e0c24a', stroke=3)); c.restore()


def lint(c):
    for x, y, r in ((-46, 4, 40), (-18, -20, 30), (-6, 18, 32), (-70, 22, 22), (-30, 30, 26)): c.drawCircle(x, y, r, P('#aab2bb', 215))
    for i in range(9):
        a = i * .7; c.drawLine(-32 + math.cos(a) * 34, 6 + math.sin(a) * 30, -32 + math.cos(a) * 60, 6 + math.sin(a) * 54, P('#c6ccd3', stroke=3))
    p = skia.Path(); p.moveTo(52, -50); p.lineTo(52, 28); p.quadTo(52, 50, 72, 50); p.quadTo(92, 50, 92, 28); p.lineTo(92, -36); p.quadTo(92, -52, 78, -52); p.quadTo(66, -52, 66, -36); p.lineTo(66, 22)
    c.save(); c.translate(3, 5); c.drawPath(p, P('#000000', 80, stroke=7, blur=4)); c.restore(); c.drawPath(p, P('#dfe5ea', stroke=7))
    c.drawCircle(20, 62, 22, P('#000000', 70, blur=5)); c.drawCircle(18, 58, 22, P('#f4f1ea')); c.drawCircle(18, 58, 22, P('#b9b2a2', stroke=3))
    for dx in (-7, 7): c.drawCircle(18 + dx, 58, 3.5, P('#8a8272'))


def sticky(c):
    c.save(); c.rotate(5); sh(c, -100, -100, 200, 200, 4)
    rr(c, -100, -100, 200, 200, 4, P('#ffe36e')); c.drawRect(skia.Rect.MakeXYWH(-100, -100, 200, 28), P('#f2cf3d'))
    for j, ln in enumerate(('Bed 4: bloods', 'Bed 9 !!', 'eat?', 'sleep??')):
        hand(c, ln, -84, -42 + j * 38, 27, INK, 'l', 800)
    c.drawLine(-88, 24, -20, 20, P('#d64545', stroke=4)); c.restore()


def pentorch(c):
    c.save(); c.rotate(-28)
    beam = _poly([(112, 0), (230, -70), (230, 70)]); c.drawPath(beam, P('#fff3c4', 120))
    rr(c, -124, -10, 236, 34, 14, P('#000000', 80, blur=8))
    rr(c, -130, -18, 200, 36, 16, P('#eef2f6')); rr(c, -130, -18, 200, 36, 16, P('#9fb2c2', stroke=3)); rr(c, 62, -24, 52, 48, 10, P(TEAL)); c.drawCircle(114, 0, 16, P('#fff8d8'))
    rr(c, -70, -30, 110, 9, 4, P('#9fb2c2')); rr(c, -134, -8, 12, 16, 4, P('#3a8fd6')); c.restore()


def three_pens(c):
    for j, (col, rot, dy) in enumerate((('#16202b', -40, -44), ('#2f6fd6', -32, 0), ('#d64545', -44, 44))):
        c.save(); c.translate(0, dy); c.rotate(rot)
        rr(c, -104, -4, 216, 22, 9, P('#000000', 70, blur=6)); rr(c, -108, -11, 170, 22, 8, P('#f4f6f8')); rr(c, -100, -4, 150, 8, 3, P(col, 190)); rr(c, 52, -13, 60, 26, 9, P(col))
        c.drawPath(_poly([(-108, -9), (-132, 0), (-108, 9)]), P('#c9d2da')); rr(c, 44, -22, 64, 8, 4, P(col)); c.restore()


def shears(c):
    c.save(); c.rotate(-32); c.translate(-20, 0)
    for sg in (-1, 1):
        c.drawCircle(-84 + 4, sg * 42 + 8, 36, P('#000000', 70, stroke=18, blur=5)); c.drawCircle(-84, sg * 42, 36, P('#f08a3c', stroke=18))
        c.drawLine(-52, sg * 26, 0, 0, P('#f08a3c', stroke=20))
    c.drawPath(_poly([(-6, -14), (150, -28), (166, -16), (150, -2), (-6, 12)]), P('#c9d2da')); c.drawPath(_poly([(-6, -12), (150, 6), (158, 22), (140, 26), (-6, 12)]), P('#aab6c0'))
    c.drawLine(8, -8, 140, -20, P('#ffffff', 150, stroke=3)); c.drawCircle(4, 0, 11, P('#5b6672')); c.drawCircle(4, 0, 4, P('#dfe5ea')); c.restore()


def stampcard(c):
    c.save(); c.rotate(4); sh(c, -124, -80, 248, 160, 12)
    rr(c, -124, -80, 248, 160, 12, P('#fffaf0')); c.save(); c.clipRect(skia.Rect.MakeXYWH(-124, -80, 248, 44)); rr(c, -124, -80, 248, 160, 12, P('#6b3f1d')); c.restore()
    text(c, 'COFFEE CARD', 0, -48, 24, '#fffaf0', 900, 'c')
    for j in range(10):
        x = -92 + (j % 5) * 46; y = -8 + (j // 5) * 48
        if j < 9: c.drawCircle(x, y, 17, P('#6b3f1d')); check(c, x, y, 8, '#fffaf0', 4)
        else: c.drawCircle(x, y, 17, P(GOLD)); text(c, 'FREE', x, y + 5, 12, INK, 900, 'c')
    c.restore()


def tape_roll(c):
    c.drawCircle(6, 10, 84, P('#000000', 90, blur=10))
    tail = _poly([(60, 44), (150, 76), (140, 104), (40, 72)]); c.drawPath(tail, P('#f4efe2')); c.drawLine(150, 76, 140, 104, P('#cfc8b6', stroke=4))
    c.drawCircle(0, 0, 84, P('#f4efe2')); c.drawCircle(0, 0, 84, P('#cfc8b6', stroke=4)); c.drawCircle(0, 0, 60, P('#e6dfcd', stroke=3))
    c.drawCircle(0, 0, 40, P('#8a6a44')); c.drawCircle(0, 0, 30, P('#000000', 110)); c.drawCircle(0, 0, 40, P('#6b5030', stroke=4))


def bizcards(c):
    for j, rot in enumerate((-14, -6, 3)):
        c.save(); c.rotate(rot); c.translate(j * 6 - 6, j * 6 - 6); sh(c, -124, -74, 248, 148, 8, 70); rr(c, -124, -74, 248, 148, 8, P('#fffdf8')); rr(c, -124, -74, 248, 148, 8, P('#e3dccb', stroke=2))
        if j == 2:
            rr(c, -124, -74, 12, 148, 4, P(TEAL_D)); text(c, 'Dr John Smith', -96, -18, 30, INK, 900); text(c, 'CONSULTANT', -96, 12, 18, TEAL_D, 900)
            c.drawLine(-96, 26, 60, 26, P(GOLD, stroke=3)); text(c, 'Emergency Medicine', -96, 52, 17, '#5b7083', 700)
        c.restore()


def glasses(c):
    for sx in (-1, 1):
        arm = skia.Path(); arm.moveTo(sx * 112, -14); arm.quadTo(sx * 124, -84, sx * 30, -78); c.drawPath(arm, P('#f4ead6', stroke=8))
    for sx in (-112, 12):
        rr(c, sx + 4, -30, 100, 72, 26, P('#000000', 60, blur=6)); rr(c, sx, -36, 100, 72, 26, P('#dff1f4', 200)); rr(c, sx, -36, 100, 72, 26, P('#f4ead6', stroke=9))
        c.drawLine(sx + 22, -16, sx + 48, -16, P('#ffffff', 200, stroke=5))
    c.drawArc(skia.Rect.MakeXYWH(-14, -22, 28, 26), 180, 180, False, P('#f4ead6', stroke=8))


def mints(c):
    c.save(); c.rotate(-8); sh(c, -104, -70, 208, 140, 30)
    rr(c, -104, -70, 208, 140, 30, grad(-104, -70, 104, 70, ['#eef2f6', '#aab6c0'])); rr(c, -104, -70, 208, 140, 30, P('#8a98a5', stroke=4))
    c.drawOval(skia.Rect.MakeXYWH(-78, -42, 156, 84), P(TEAL_D)); c.drawOval(skia.Rect.MakeXYWH(-70, -34, 140, 68), P('#ffffff', 200, stroke=3))
    text(c, 'MINTS', 0, 12, 36, '#ffffff', 900, 'c'); c.drawLine(-80, -56, -20, -60, P('#ffffff', 190, stroke=5)); c.restore()


def keycard(c):
    c.save(); c.rotate(-7); sh(c, -124, -80, 248, 160, 16, 110)
    rr(c, -124, -80, 248, 160, 16, grad(-124, -80, 124, 80, ['#ffe28a', '#f5b83d', '#c98f1f'])); rr(c, -124, -80, 248, 160, 16, P('#fff4cf', stroke=3))
    rr(c, -100, -54, 50, 38, 8, P('#fff4cf')); c.drawLine(-100, -35, -50, -35, P('#c98f1f', stroke=2)); c.drawLine(-75, -54, -75, -16, P('#c98f1f', stroke=2))
    text(c, 'ALL ACCESS', 104, -28, 24, INK, 900, 'r'); text(c, 'Dr John Smith', -100, 30, 28, INK, 900); text(c, 'ED DIRECTOR', -100, 58, 19, '#6b4a00', 900)
    c.restore(); sparkle(c, 96, -78, 26, 255, '#ffffff')


def valet(c):
    c.save(); c.rotate(6)
    st = skia.Path(); st.moveTo(0, -98); st.quadTo(34, -118, 14, -132); c.drawPath(st, P('#c9a26a', stroke=5))
    tg = _poly([(-70, -60), (-40, -100), (40, -100), (70, -60), (70, 96), (-70, 96)])
    c.save(); c.translate(5, 9); c.drawPath(tg, P('#000000', 80, blur=8)); c.restore(); c.drawPath(tg, P('#fffdf8')); c.drawPath(tg, P('#16202b', stroke=4))
    c.drawCircle(0, -74, 11, P('#000000', 90)); text(c, 'VALET', 0, -26, 34, '#16202b', 900, 'c'); c.drawLine(-50, -12, 50, -12, P(GOLD, stroke=4))
    text(c, 'No. 001', 0, 26, 26, '#16202b', 800, 'c'); text(c, 'FRONT DOOR', 0, 58, 17, '#5b7083', 900, 'c')
    dp = P('#16202b', stroke=3); dp.setPathEffect(skia.DashPathEffect.Make([6, 6], 0)); c.drawLine(-70, 72, 70, 72, dp); c.restore()


# ---------------------------------------------------------------- the five trays
# (surface, tray rim, tray base, label on the tray edge, mood, items: (fn, rotation, label, scale))
RANKS5 = [
    ('floor', '#6f7a85', '#8f9aa5', 'tired',
     [(two_coins, 0, '2 coins', 1.25), (coupon, 0, 'dinner plans', 1.0), (pen_cheap, 0, 'borrowed pen', 1.05), (lint, 0, 'lint. lots of it', 1.1)]),
    ('lino', '#0f766e', '#22bfae', 'ok',
     [(sticky, 0, 'to-do list', .95), (pentorch, 0, 'pen torch', .95), (granola, 0, 'breakfast', 1.0), (three_pens, 0, '3 pens. all his', 1.0)]),
    ('desk', '#aab6c0', '#e6ebef', 'happy',
     [(shears, 0, 'trauma shears', 1.05), (stampcard, 0, 'coffee card: full', .95), (car_key, 0, 'car key. it starts', .95), (tape_roll, 0, 'tape, always', .95)]),
    ('walnut', '#4a2410', '#8a4f2a', 'happy',
     [(fountain_pen, 0, 'fountain pen', 1.05), (bizcards, 0, 'his own cards', .9), (glasses, 0, 'reading glasses', 1.0), (mints, 0, 'mints', 1.0)]),
    ('marble', GOLD, '#16202b', 'happy',
     [(keycard, 0, 'opens every door', .92), (key_fob, -10, 'supercar key', .78), (valet, 0, 'valet ticket', .92), (sunglasses, -4, 'sunglasses', 1.1)]),
]
SUBS = ['Lint. 2 coins. A coupon.', 'A to-do list and a torch.', 'Shears and a full coffee card.', 'His own business cards.', 'One card opens every door.']
NOTES = ['Swipe: Resident', 'Swipe: Registrar', 'Swipe: Consultant', 'Swipe: the top', '']


def tray(c, i):
    _, rim, base, _, _ = RANKS5[i]
    rr(c, TX + 8, TY + 18, TW_, TH, 70, P('#000000', 120, blur=24))
    rr(c, TX, TY, TW_, TH, 70, P(rim)); rr(c, TX + 24, TY + 24, TW_ - 48, TH - 48, 50, P(base))
    ip = skia.Paint(AntiAlias=True); ip.setShader(skia.GradientShader.MakeLinear(points=[skia.Point(0, TY + 24), skia.Point(0, TY + 90)], colors=[C('#000000', 70), C('#000000', 0)]))
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(TX + 24, TY + 24, TW_ - 48, TH - 48), 50, 50), True); c.drawRect(skia.Rect.MakeXYWH(TX, TY + 24, TW_, 70), ip); c.restore()
    c.drawLine(TX + 70, TY + 12, TX + TW_ - 70, TY + 12, P('#ffffff', 70, stroke=5))
    if i == 0:   # dents
        for x, y, r in ((470, 640, 40), (620, 1150, 54), (880, 890, 30)): c.drawOval(skia.Rect.MakeXYWH(x, y, r * 2, r * 1.2), P('#000000', 28, blur=6))
    if i == 3:   # stitched leather
        dp = P('#f1d9a8', stroke=4); dp.setPathEffect(skia.DashPathEffect.Make([14, 10], 0)); rr(c, TX + 42, TY + 42, TW_ - 84, TH - 84, 36, dp)
    if i == 4: rr(c, TX + 24, TY + 24, TW_ - 48, TH - 48, 50, P('#fff4cf', 120, stroke=3))


def flatlay(c, i, mystery=False):
    kind, _, base, mood, items = RANKS5[i]
    surface(c, kind); header(c); tray(c, i)
    dark = i in (4,)
    for (fn, r, label, s), (x, y) in zip(items, CELLS):
        if fn is sunglasses:
            c.save(); c.rotate(5, x, y); sh(c, x - 150, y - 110, 300, 190, 10, 70); rr(c, x - 150, y - 110, 300, 190, 10, P('#f4ead6')); rr(c, x - 138, y - 98, 276, 166, 6, P('#d9cdb2', stroke=3)); c.restore()
        put(c, fn, x, y - 14, r, s); tape(c, x, y + 128, label, (-4, 3, 2, -3)[CELLS.index((x, y))], 30)
    if mystery:
        c.drawCircle(544, 876, 92, P('#000000', 90, blur=14)); c.drawCircle(540, 866, 86, P(INK)); c.drawCircle(540, 866, 86, P(GOLD, stroke=10)); text(c, '?', 540, 908, 120, GOLD, 900, 'c')
    else:
        badge(c, 540, 866, 86, OUT[i], mood, GOLD if i == 4 else '#ffffff')
    brand_bar(c)


def s1(c):
    flatlay(c, MYST, True)
    title2(c, 'Guess his rank.', 'Dr John Smith just emptied his pockets.', 356, size=120, sub_size=60, shadow=.4)
    x, y, w, h = 60, 1262, 860, 226
    rr(c, x, y + 10, w, h, 44, P('#000000', 70, blur=22)); rr(c, x, y, w, h, 44, P('#ffffff'))
    text(c, 'WHICH RANK IS THIS?  COMMENT YOUR GUESS', x + 40, y + 54, 27, '#5b7083', 800)
    cx = x + 36
    for j, rk in enumerate(RANKS):
        if j == 3: cx = x + 36
        cx += chip(c, cx, y + 78 + (0 if j < 3 else 70), rk, [TEAL, '#17a394', '#2f8f9d', INK, GOLD][j], INK if j == 4 else '#ffffff', 34) + 14
    pill(c, 330, 1554, 'Answer on slide 4', '#ffffff', INK, 34); swipe(c, 700, 1516)


def rank_slide(i):
    def f(c):
        flatlay(c, i)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4)
        c.save(); c.translate(960, 190); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()
        hud(c, i, BANK[i], i + 1)
        if i == MYST:
            c.save(); c.rotate(-4, 540, 540); pill(c, 540, 536, 'This was slide 1. Did you get it?', GOLD, INK, 40); c.restore()
        if i < 4:
            pill(c, 330, 1554, NOTES[i], '#ffffff', INK, 34); swipe(c, 700, 1516)
        else:
            rr(c, 60, 1516 + 8, 860, 104, 52, P('#000000', 80, blur=16)); rr(c, 60, 1516, 860, 104, 52, P(TEAL))
            text(c, 'Play free at bedsidebay.com', 490, 1586, 52, '#ffffff', 900, 'c')
    return f


def slides():
    return [s1] + [rank_slide(i) for i in range(5)]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
