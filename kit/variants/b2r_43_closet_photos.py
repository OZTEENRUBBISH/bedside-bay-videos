"""Broke to Rich photo set 43 — "Dr John Smith's closet. Every rank. Which one do you open?" A question put to the
viewer over five closets: slide 1 all five numbered with Comment 1 to 5, then one slide per rank with him beside it
and the career card. Intern: one chair with everything on it. Resident: a rail with three hangers (all scrubs).
Registrar: a real wardrobe with doors. Consultant: a walk-in with a mirror. ED Director: a whole room of suits.
The closets and the bank amounts after the $2,000 start are illustrative. No real brands.
Usage: python3 b2r_43_closet_photos.py <prefix> [sheet.jpg]"""
from common import *
from fullgame_02 import BANK, OUT

WALL = [['#4f4a3d', '#26231c'], ['#2f5f5a', '#12302c'], ['#7a5a3a', '#33230f'], ['#3a4f8f', '#141d3f'], ['#3a2a0d', '#140e04']]
SUBS = ['One chair. Everything on it.', 'A rail. Three hangers.', 'A real wardrobe. With doors.', 'A walk-in. With a mirror.', 'A whole room. Just suits.']
NOTES = ['Clean? Nobody knows.', 'All three are scrubs.', 'The doors even close.', 'He got lost in it once.']


def hung(c, x, y, col, kind='shirt', s=1.0):
    """One garment on a hanger; (x, y) is where the hook meets the rail."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawArc(skia.Rect.MakeXYWH(-12, -4, 24, 30), 180, 250, False, P('#c9d2da', stroke=5))
    hp = skia.Path(); hp.moveTo(0, 26); hp.lineTo(-62, 62); hp.lineTo(62, 62); hp.close(); c.drawPath(hp, P('#c9d2da', stroke=5))
    L = 250 if kind == 'suit' else 210
    b = skia.Path(); b.moveTo(-34, 48); b.lineTo(-78, 72); b.lineTo(-92, 170); b.lineTo(-62, 176); b.lineTo(-58, L + 50); b.lineTo(58, L + 50); b.lineTo(62, 176); b.lineTo(92, 170); b.lineTo(78, 72); b.lineTo(34, 48); b.close()
    c.drawPath(b, P(col))
    v = skia.Path(); v.moveTo(-26, 50); v.lineTo(0, 120 if kind == 'suit' else 92); v.lineTo(26, 50); v.close(); c.drawPath(v, P('#ffffff' if kind == 'suit' else '#000000', 255 if kind == 'suit' else 50))
    if kind == 'suit':
        tie = skia.Path(); tie.moveTo(-7, 56); tie.lineTo(7, 56); tie.lineTo(10, 104); tie.lineTo(0, 116); tie.lineTo(-10, 104); tie.close(); c.drawPath(tie, P(TEAL))
        c.drawLine(0, 124, 0, L + 46, P('#000000', 70, stroke=4)); c.drawCircle(10, 170, 5, P(GOLD)); c.drawCircle(10, 210, 5, P(GOLD))
    elif kind == 'scrub': rr(c, 16, 120, 34, 40, 6, P('#000000', 40))
    else:
        for j in range(4): c.drawCircle(0, 110 + j * 36, 4, P('#ffffff', 200))
    c.restore()


def closet(c, i):
    """The closet for rank i, centred on (0, 0), within about 760 x 600."""
    if i == 0:
        c.drawOval(skia.Rect.MakeXYWH(-300, 250, 600, 50), P('#000000', 80, blur=14))
        for x in (-170, 150): rr(c, x, 60, 24, 220, 8, P('#6b4a2c'))
        rr(c, -180, -260, 26, 540, 8, P('#7d5835')); rr(c, 156, -260, 26, 540, 8, P('#7d5835'))
        rr(c, -180, -250, 360, 150, 16, P('#8f6840')); rr(c, -200, 40, 400, 40, 12, P('#9a7248'))
        for x, y, w, h, col, r in ((-190, -60, 250, 120, '#8fbdb6', -8), (-60, -120, 270, 130, '#d9d3c4', 6), (-150, -170, 230, 110, '#5b7083', -4), (-20, -210, 200, 100, '#8fbdb6', 10), (-110, -250, 180, 80, '#e5484d', -12)):
            c.save(); c.translate(x + w / 2, y + h / 2); c.rotate(r); rr(c, -w / 2, -h / 2, w, h, 44, P(col)); c.drawLine(-w / 4, 0, w / 4, 6, P('#000000', 30, stroke=5)); c.restore()
        sl = skia.Path(); sl.moveTo(120, -40); sl.cubicTo(230, -20, 250, 80, 236, 180); c.drawPath(sl, P('#8fbdb6', stroke=46))      # a sleeve hanging off
        c.save(); c.translate(-290, 262); c.rotate(-20); rr(c, -60, -18, 120, 36, 18, P('#f4f1e8')); rr(c, -60, -18, 34, 36, 14, P('#e5484d')); c.restore()      # one sock on the floor
    elif i == 1:
        c.drawOval(skia.Rect.MakeXYWH(-340, 256, 680, 46), P('#000000', 80, blur=14))
        for x in (-300, 300):
            c.drawLine(x, -240, x, 270, P('#b9c2ca', stroke=14)); c.drawLine(x - 50, 276, x + 50, 276, P('#b9c2ca', stroke=14)); c.drawCircle(x - 50, 290, 12, P('#2a2f37')); c.drawCircle(x + 50, 290, 12, P('#2a2f37'))
        c.drawLine(-300, -240, 300, -240, P('#d5dde5', stroke=16))
        for x, col in ((-180, '#17a394'), (0, '#128778'), (180, '#17a394')): hung(c, x, -236, col, 'scrub', 1.25)
    elif i == 2:
        rr(c, -290, -300 + 14, 580, 600, 20, P('#000000', 80, blur=18)); rr(c, -290, -300, 580, 600, 20, grad(0, -300, 0, 300, ['#a8743f', '#7a5028']))
        rr(c, -258, -268, 516, 536, 10, P('#2b1c10')); c.drawLine(-250, -236, 250, -236, P('#d5dde5', stroke=10))
        for j, col in enumerate(('#3a8fd6', '#ffffff', '#8fbdb6', '#e9c46a')): hung(c, -168 + j * 112, -232, col, 'shirt', .92)
        rr(c, -258, 110, 516, 14, 4, P('#a8743f'))
        for j, col in enumerate(('#33475b', '#e5484d', '#eef2f6')):
            for k in range(2): rr(c, -220 + j * 160, 226 - k * 44, 130, 38, 10, P(col, 255 - k * 40))
        for sx in (-1, 1):      # the open doors
            d = skia.Path(); d.moveTo(sx * 290, -300); d.lineTo(sx * 400, -270); d.lineTo(sx * 400, 330); d.lineTo(sx * 290, 300); d.close(); c.drawPath(d, grad(0, -300, 0, 300, ['#b98348', '#8a5c2e'])); c.drawCircle(sx * 376, 20, 12, P(GOLD))
        rr(c, -250, 300, 40, 30, 6, P('#5a3a1c')); rr(c, 210, 300, 40, 30, 6, P('#5a3a1c'))
    elif i == 3:
        rr(c, -390, -300, 780, 600, 24, grad(0, -300, 0, 300, ['#f3efe6', '#d9d3c4'])); rr(c, -390, 230, 780, 70, 0, P('#b9a98a'))
        rr(c, -390, -300, 780, 46, 12, P('#c9b997'))
        for j, col in enumerate(('#3a8fd6', '#eef2f6', '#33475b')): rr(c, -350 + j * 96, -292, 80, 34, 6, P(col))
        for sx in (-1, 1):
            c.drawLine(sx * 370, -200, sx * 120, -200, P('#9aa7b3', stroke=10))
            for j, col in enumerate(('#ffffff', '#3a8fd6', '#33475b') if sx < 0 else ('#2b6cb0', '#e9c46a', '#ffffff')): hung(c, sx * (322 - j * 84), -196, col, 'shirt', .82)
            for j in range(3): c.drawOval(skia.Rect.MakeXYWH(sx * 290 - 34 + (j - 1) * 76, 250, 68, 28), P('#33475b' if j % 2 else '#8a5c2e'))
        rr(c, -84, -210, 168, 440, 84, P('#c9a35a')); rr(c, -70, -196, 140, 412, 70, grad(-70, -196, 70, 216, ['#dff1f4', '#9fd3db']))      # the mirror
        c.drawLine(-36, -120, 20, -170, P('#ffffff', 200, stroke=10)); c.drawLine(-40, -70, 40, -140, P('#ffffff', 140, stroke=8))
    else:
        c.drawCircle(0, -60, 420, P(GOLD, 46, blur=90))
        c.drawLine(0, -340, 0, -290, P(GOLD, stroke=8))      # chandelier
        for j in range(5):
            x = -120 + j * 60; c.drawLine(0, -290, x, -250, P(GOLD, stroke=6)); sparkle(c, x, -236, 22, 255, '#fff4cf')
        c.drawLine(-400, -180, 400, -180, P(GOLD, stroke=16)); c.drawCircle(-400, -180, 16, P('#ffd774')); c.drawCircle(400, -180, 16, P('#ffd774'))
        for j, col in enumerate(('#25303d', '#1b2440', '#25303d', '#3a2530', '#25303d', '#1b2440', '#25303d')): hung(c, -330 + j * 110, -176, col, 'suit', .92)
        rr(c, -400, 150, 800, 18, 6, P(GOLD))
        for j in range(6):
            x = -330 + j * 132; c.drawOval(skia.Rect.MakeXYWH(x - 44, 196, 88, 34), P('#111111')); c.drawOval(skia.Rect.MakeXYWH(x - 30, 200, 30, 10), P('#ffffff', 70))
        rr(c, -400, 240, 800, 18, 6, P(GOLD))


def room(c, i):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, WALL[i]))
    c.drawCircle(430, 880, 520, P('#ffe9b8', 30, blur=120))
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 90))


def s1(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#33230f', '#150d05'])); c.drawCircle(540, 950, 620, P('#ffe9b8', 34, blur=140)); brand_bar(c)
    title2(c, 'Dr John Smith’s closet.', 'Every rank.', 356, size=104, sub_size=96)
    text(c, 'Which one do you open?', 540, 560, 58, '#ffffff', 900, 'c', shadow=.35)
    spots = [(200, 780, .34), (540, 780, .34), (880, 780, .34), (330, 1130, .34), (780, 1130, .34)]
    for i, (x, y, s) in enumerate(spots):
        w = 320 if i < 3 else 420
        rr(c, x - w / 2, y - 160, w, 320, 30, P('#ffffff', 22))
        c.save(); c.translate(x, y); c.scale(s, s); closet(c, i); c.restore()
        bx = x - w / 2 + 30; c.drawCircle(bx, y - 130, 36, P(GOLD)); text(c, str(i + 1), bx, y - 114, 44, INK, 900, 'c')
    doctor(c, 900, 1530, .42, 'intern', 1.0, mood='tired')
    rr(c, 60, 1400 + 8, 600, 104, 52, P('#000000', 90, blur=14)); rr(c, 60, 1400, 600, 104, 52, P('#ffffff')); text(c, 'Comment 1 to 5', 360, 1470, 56, INK, 900, 'c')
    swipe(c, 700, 1560)


def rank_slide(i):
    def f(c):
        room(c, i); brand_bar(c)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4, sub_size=70)
        c.save(); c.translate(960, 190); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()
        s = (.9, .9, .82, .84, .78)[i]
        c.save(); c.translate((390, 380, 400, 380, 400)[i], (900, 890, 880, 880, 900)[i]); c.scale(s, s); closet(c, i); c.restore()
        doctor(c, 930, 1236, .7, OUT[i], 1.0, la=10, ra=-150 if i == 4 else -12, mood='tired' if i == 0 else 'happy')
        hud(c, i, BANK[i], i + 1)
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
