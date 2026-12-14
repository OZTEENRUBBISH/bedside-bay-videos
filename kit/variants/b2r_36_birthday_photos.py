"""Broke to Rich photo set 36 — "Dr John Smith's birthday. Every rank. Which party do you want?" The climb told through
five instant photos of his birthday cake. Slide 1 is a flat-lay of all five photos on a desk, numbered 1 to 5, and asks
the viewer to comment the one they want; slides 2 to 6 show one photo per rank, taped to that rank's surface, with his
hand-written line on the photo's white border and the career card below. Intern: one cupcake on a moving box, a match
for a candle. Resident: a supermarket sheet cake in the break room. Registrar: two tiers, bunting and balloons.
Consultant: three tiers with sparklers in a restaurant. ED Director: five gold tiers (one per rank) and fireworks.
The last slide carries the Play free button. The cakes, parties and the bank amounts after the $2,000 start are
illustrative. No real places or brands.
Usage: python3 b2r_36_birthday_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from fullgame_02 import OUT, BANK
from b2r_20_bag_photos import hand, surface, header, _poly

FW, FH = 900, 900                               # the instant photo (white frame)
X0, Y0, X1, Y1 = -410, -410, 410, 240           # the picture inside it
FLOOR = 120                                     # floor / table line inside the picture
SUBS = ['Birthday: one cupcake.', 'Birthday: break room cake.', 'Birthday: two tiers.', 'Birthday: three tiers.', 'Birthday: five tiers.']
LINES = ['Made a wish. It was rent.', 'The break room sang. Badly.', 'Two tiers. Paged twice.', 'Someone else lit the candles.', 'Five tiers. One per rank.']
KINDS = ['floor', 'lino', 'desk', 'walnut', 'marble']
NOTES = ['Swipe: Resident', 'Swipe: Registrar', 'Swipe: Consultant', 'Swipe: the top', '']


def R(x, y, w, h): return skia.Rect.MakeXYWH(x, y, w, h)


def flame(c, x, y, s=1.0):
    c.drawCircle(x, y - 12 * s, 26 * s, P('#ffd34d', 70, blur=10))
    f = skia.Path(); f.moveTo(x - 9 * s, y); f.quadTo(x - 12 * s, y - 18 * s, x, y - 34 * s); f.quadTo(x + 12 * s, y - 18 * s, x + 9 * s, y); f.close()
    c.drawPath(f, P('#ff9a2e')); c.drawOval(R(x - 4 * s, y - 16 * s, 8 * s, 16 * s), P('#fff4cf'))


def candles(c, cx, top, n, spread, cols=('#e5484d', '#3a8fd6', '#17b3a3', '#f5b83d'), h=44):
    for k in range(n):
        x = cx + (k - (n - 1) / 2) * spread
        rr(c, x - 5, top - h, 10, h, 3, P(cols[k % len(cols)])); c.drawLine(x - 5, top - h + 14, x + 5, top - h + 8, P('#ffffff', 170, stroke=3, cap=False))
        flame(c, x, top - h - 2)


def tiers(c, cx, base, spec):
    """spec: [(width, height, cake colour, icing colour)] from the bottom up. Returns the y of the top."""
    y = base
    for w, h, col, ic in spec:
        rr(c, cx - w / 2, y - h, w, h, 12, P(col)); c.drawRect(R(cx - w / 2, y - h * .45, w, 8), P('#000000', 22))
        rr(c, cx - w / 2 - 8, y - h - 6, w + 16, h * .36, 14, P(ic))
        n = max(3, int(w / 46))
        for k in range(n):
            x = cx - w / 2 + (k + .5) * w / n; d = (10, 22, 14, 26)[k % 4]
            rr(c, x - 11, y - h + h * .2, 22, h * .16 + d, 11, P(ic))
        y -= h
    return y


def plate(c, cx, base, w, col='#f4f6f8'):
    c.drawOval(R(cx - w / 2, base - 12, w, 34), P('#000000', 50, blur=8)); c.drawOval(R(cx - w / 2, base - 16, w, 32), P(col)); c.drawOval(R(cx - w / 2 + 16, base - 12, w - 32, 20), P('#000000', 14))


def stand(c, cx, base, w, col=GOLD):
    c.drawOval(R(cx - w * .3, base - 12, w * .6, 26), P(col)); rr(c, cx - 12, base - 96, 24, 90, 8, P(col)); c.drawOval(R(cx - w / 2, base - 116, w, 34), P(col))
    c.drawOval(R(cx - w / 2 + 14, base - 112, w - 28, 20), P('#ffffff', 90))
    return base - 104


def balloon(c, x, y, r, col, ln=220):
    s = skia.Path(); s.moveTo(x, y + r); s.quadTo(x + 18, y + r + ln * .5, x - 6, y + r + ln); c.drawPath(s, P('#ffffff', 170, stroke=3))
    c.drawOval(R(x - r, y - r * 1.15, r * 2, r * 2.3), P(col)); c.drawOval(R(x - r * .55, y - r * .8, r * .4, r * .7), P('#ffffff', 110))
    c.drawPath(_poly([(x - 8, y + r * 1.12), (x + 8, y + r * 1.12), (x, y + r * 1.12 - 12)]), P(col))


def hat(c, cx, foot, sc, col='#e5484d', dot='#ffd34d'):
    """A party hat on the doctor drawn at (cx, foot) with scale sc."""
    hy = foot + (-410 - 104) * sc; r = 82 * sc
    c.drawPath(_poly([(cx - r * .62, hy - r * .62), (cx + r * .5, hy - r * .78), (cx - r * .2, hy - r * 2.2)]), P(col))
    c.drawLine(cx - r * .3, hy - r * 1.1, cx + r * .22, hy - r * 1.22, P(dot, stroke=max(3, r * .12), cap=False)); c.drawCircle(cx - r * .2, hy - r * 2.2, r * .2, P(dot))


def burst(c, x, y, r, col, n=12):
    for k in range(n):
        a = k * 2 * math.pi / n
        c.drawLine(x + math.cos(a) * r * .3, y + math.sin(a) * r * .3, x + math.cos(a) * r, y + math.sin(a) * r, P(col, 230, stroke=5))
        c.drawCircle(x + math.cos(a) * r * 1.12, y + math.sin(a) * r * 1.12, 5, P(col))
    c.drawCircle(x, y, r * .5, P(col, 60, blur=20))


def sparkler(c, x, y, ln=120):
    c.drawLine(x, y, x, y - ln, P('#9aa5b1', stroke=4)); burst(c, x, y - ln, 34, '#fff4cf', 10); sparkle(c, x, y - ln, 22, 255, '#ffffff')


def scene(c, i):
    """The picture on photo i, inside X0..X1 x Y0..Y1."""
    w, h = X1 - X0, Y1 - Y0
    if i == 0:      # one cupcake on a moving box
        c.drawRect(R(X0, Y0, w, h), P('#cbbba6')); c.drawRect(R(X0, FLOOR, w, Y1 - FLOOR), P('#7a6654')); c.drawRect(R(X0, FLOOR, w, 12), P('#5d4c3d'))
        c.drawPath(_poly([(180, Y0), (160, -260), (196, -210), (170, -140)], False), P('#9c8c78', stroke=4))
        c.drawLine(-300, Y0, -300, -250, P('#3a2c22', stroke=4)); c.drawCircle(-300, -236, 20, P('#ffe9a8')); c.drawCircle(-300, -236, 60, P('#ffe9a8', 50, blur=20))   # bare bulb
        c.save(); c.rotate(4, 250, -190); rr(c, 180, -250, 150, 130, 4, P('#fff3a8')); hand(c, 'HAPPY', 255, -196, 34); hand(c, 'B-DAY', 255, -154, 34); c.restore()      # sticky note
        rr(c, -150, -40, 300, 200, 8, P('#b9844c')); c.drawRect(R(-150, -40, 300, 26), P('#a8733c')); c.drawRect(R(-24, -40, 48, 200), P('#d9c08a', 200))               # moving box
        text(c, 'KITCHEN', 0, 110, 30, '#7a4f2a', 900, 'c')
        plate(c, 0, -40, 170, '#e9e2d0')
        c.drawPath(_poly([(-44, -118), (44, -118), (34, -50), (-34, -50)]), P('#d9a066'))                                                                           # cupcake
        for k in range(5): c.drawLine(-36 + k * 18, -116, -30 + k * 15, -52, P('#b97f48', stroke=3, cap=False))
        for (fx, fy, fr) in ((-28, -126, 26), (28, -126, 26), (0, -134, 30), (-12, -156, 22), (14, -158, 20), (0, -176, 14)): c.drawCircle(fx, fy, fr, P('#f4b6c8'))
        c.drawLine(0, -186, 4, -236, P('#d9c08a', stroke=5)); c.drawCircle(4, -238, 6, P('#8a2c1f')); flame(c, 4, -242, .9)                                          # a match for a candle
        doctor(c, -270, 226, .4, 'intern', .5, la=10, ra=-12, mood='tired'); hat(c, -270, 226, .4, '#8fbdb6', '#ffffff')
    elif i == 1:    # supermarket sheet cake in the break room
        c.drawRect(R(X0, Y0, w, h), P('#dfe9ec')); c.drawRect(R(X0, FLOOR, w, Y1 - FLOOR), P('#b5ced3')); c.drawRect(R(X0, -40, w, 14), P('#c3d4d9'))
        rr(c, -390, -360, 220, 290, 8, P('#f4f6f8')); rr(c, -374, -344, 188, 110, 4, P('#ffffff')); rr(c, -374, -222, 188, 136, 4, P('#ffffff'))                     # staff fridge
        rr(c, -206, -330, 10, 70, 4, P('#9fb2c2')); rr(c, -206, -200, 10, 70, 4, P('#9fb2c2')); c.save(); c.rotate(-5, -300, -290); rr(c, -340, -320, 80, 60, 3, P('#fff3a8')); c.restore()
        rr(c, 150, -350, 230, 150, 8, P('#ffffff')); rr(c, 150, -350, 230, 34, 8, P(TEAL)); text(c, 'ROSTER', 265, -324, 22, '#ffffff', 900, 'c')                    # roster board
        for k in range(4): rr(c, 168, -300 + k * 24, 194 - k * 30, 12, 5, P('#c3cfda'))
        balloon(c, 80, -300, 50, '#e5484d', 300)
        rr(c, -330, 40, 660, 34, 8, P('#f4f6f8')); rr(c, -300, 74, 26, 170, 4, P('#9fb2c2')); rr(c, 274, 74, 26, 170, 4, P('#9fb2c2'))                               # table
        rr(c, -190, -48, 380, 92, 10, P('#f6e3b4')); rr(c, -198, -58, 396, 36, 12, P('#ffffff'))
        for k in range(9): c.drawCircle(-176 + k * 44, -22, 13, P('#ffffff'))
        for k in range(8): c.drawCircle(-154 + k * 44, -40, 8, P(('#e5484d', '#3a8fd6', '#17b3a3')[k % 3]))
        rr(c, -214, -70, 428, 124, 14, P('#ffffff', 60)); rr(c, -214, -70, 428, 124, 14, P('#9fb2c2', 200, stroke=4))                                               # plastic lid
        rr(c, 96, 6, 96, 40, 4, P('#ffd34d')); text(c, 'SALE', 144, 36, 26, '#b3261e', 900, 'c')
        candles(c, 0, -58, 3, 70)
        for k, (cx_, col) in enumerate(((-280, '#e5484d'), (264, '#3a8fd6'))):                                                                                       # paper cups
            c.drawPath(_poly([(cx_ - 22, -10), (cx_ + 22, -10), (cx_ + 16, 40), (cx_ - 16, 40)]), P(col))
        doctor(c, 320, 236, .4, 'resident', .5, la=10, ra=-150, mood='happy'); hat(c, 320, 236, .4, '#3a8fd6')
    elif i == 2:    # two tiers, bunting, balloons
        c.drawRect(R(X0, Y0, w, h), grad(0, Y0, 0, FLOOR, ['#f7d9c4', '#f2c1a8'])); c.drawRect(R(X0, FLOOR, w, Y1 - FLOOR), P('#c98a5a')); c.drawRect(R(X0, FLOOR, w, 10), P('#a86e42'))
        bl = skia.Path(); bl.moveTo(X0, -360); bl.quadTo(0, -250, X1, -360); c.drawPath(bl, P('#ffffff', 220, stroke=5))
        for k in range(9):
            u = (k + .5) / 9; x = X0 + u * w; y = -360 + 110 * (1 - (2 * u - 1) ** 2) * 1.0
            c.drawPath(_poly([(x - 34, y - 4), (x + 34, y - 4), (x, y + 70)]), P(('#e5484d', '#ffd34d', '#17b3a3', '#3a8fd6')[k % 4]))
        balloon(c, -330, -150, 56, '#17b3a3', 240); balloon(c, -250, -220, 50, '#ffd34d', 300); balloon(c, 330, -170, 56, '#e5484d', 250)
        rr(c, -260, 20, 520, 220, 10, P('#ffffff')); c.drawPath(_poly([(-260, 20), (260, 20), (260, 80), (200, 110), (130, 80), (60, 110), (-10, 80), (-80, 110), (-150, 80), (-210, 110), (-260, 80)]), P('#bfe9e4'))
        plate(c, 0, 20, 400)
        top = tiers(c, 0, 8, [(320, 110, '#f6e3b4', '#ffffff'), (210, 96, '#f4b6c8', '#ffffff')])
        for k in range(6): c.drawCircle(-130 + k * 52, -36, 11, P(('#e5484d', '#17b3a3', '#3a8fd6')[k % 3]))
        candles(c, 0, top - 4, 5, 38)
        rr(c, 196, -22, 64, 44, 8, P('#16202b')); rr(c, 204, -14, 48, 18, 3, P('#9fe6c0')); c.drawCircle(250, 12, 4, P('#e5484d'))                                    # the pager, next to the cake
        doctor(c, -300, 236, .4, 'surgeon', .5, la=150, ra=-12, mood='happy'); hat(c, -300, 236, .4, '#ffd34d', '#e5484d')
    elif i == 3:    # three tiers with sparklers, restaurant
        c.drawRect(R(X0, Y0, w, h), grad(0, Y0, 0, FLOOR, ['#2a1a2e', '#4a2a3a'])); c.drawRect(R(X0, FLOOR, w, Y1 - FLOOR), P('#2a1712'))
        for k, (lx, ly) in enumerate(((-300, -300), (-120, -340), (120, -330), (300, -290))):                                                                        # warm hanging lights
            c.drawLine(lx, Y0, lx, ly, P('#000000', 120, stroke=3)); c.drawCircle(lx, ly, 70, P('#ffd98a', 60, blur=30)); c.drawCircle(lx, ly, 20, P('#ffe9a8'))
        for k in range(14): c.drawCircle(X0 + 30 + (k * 61) % w, -200 + (k * 37) % 150, 5 + k % 4, P('#ffd98a', 90))
        rr(c, -330, 30, 660, 210, 10, P('#f7f3ea')); c.drawRect(R(-330, 30, 660, 16), P('#e6dfd0'))                                                                  # white tablecloth
        s_top = stand(c, 0, 34, 330, '#dfe5ea')
        top = tiers(c, 0, s_top, [(280, 92, '#fbf6ea', '#ffffff'), (200, 84, '#fbf6ea', '#ffffff'), (124, 76, '#fbf6ea', '#ffffff')])
        for k, (x, y) in enumerate(((-110, s_top - 44), (-40, s_top - 50), (50, s_top - 42), (118, s_top - 48), (-70, s_top - 132), (62, s_top - 130), (0, s_top - 214))):
            c.drawCircle(x, y, 12, P(GOLD)); c.drawCircle(x - 3, y - 3, 4, P('#fff4cf'))
        sparkler(c, -30, top - 2, 110); sparkler(c, 30, top - 2, 130)
        for gx in (-250, 250):                                                                                                                                       # glasses
            c.drawPath(_poly([(gx - 24, -60), (gx + 24, -60), (gx + 8, -6), (gx - 8, -6)]), P('#ffe9a8', 200)); c.drawLine(gx, -6, gx, 26, P('#dfe5ea', stroke=5)); c.drawOval(R(gx - 20, 22, 40, 12), P('#dfe5ea'))
        doctor(c, 316, 236, .4, 'consultant', .5, la=10, ra=-150, mood='happy'); hat(c, 316, 236, .4, '#17b3a3', '#ffffff')
    else:           # five gold tiers, fireworks
        c.drawRect(R(X0, Y0, w, h), grad(0, Y0, 0, FLOOR, ['#0b1030', '#3b1d5e'])); c.drawRect(R(X0, FLOOR, w, Y1 - FLOOR), grad(0, FLOOR, 0, Y1, ['#efe9dc', '#d9d1bf']))
        for k in range(22): c.drawCircle(X0 + (k * 149) % w, Y0 + (k * 67) % 300, 2 + k % 3, P('#ffffff', 220))
        burst(c, -290, -270, 90, '#ffd34d', 14); burst(c, 300, -300, 76, '#f4b6c8', 12); burst(c, 250, -130, 50, '#7fd0f2', 10); burst(c, -330, -90, 44, '#17b3a3', 10)
        for k in range(9): rr(c, X0 + 20 + k * 96, FLOOR - 70, 12, 70, 4, P('#ffffff', 210))                                                                         # terrace balustrade
        rr(c, X0, FLOOR - 82, w, 16, 6, P('#ffffff'))
        s_top = stand(c, -40, 226, 420, GOLD)
        spec = [(360 - k * 58, 76, '#fff4cf' if k % 2 else '#ffe9a8', GOLD) for k in range(5)]
        top = tiers(c, -40, s_top, spec)
        for k in range(5): text(c, RANKS[k].upper(), -40, s_top - k * 76 - 18, 20 if k < 4 else 15, '#8a5a12', 900, 'c')
        sparkle(c, -40, top - 46, 44, 255, '#fff4cf'); c.drawCircle(-40, top - 46, 60, P('#ffd34d', 70, blur=20))
        sparkle(c, 170, -120, 20, 255, '#ffffff'); sparkle(c, -250, 20, 18, 255, '#ffffff')
        doctor(c, 300, 236, .4, 'director', .5, la=10, ra=-150, mood='happy'); hat(c, 300, 236, .4, GOLD, '#ffffff')


def photo(c, i):
    """Instant photo i drawn around (0, 0), FW x FH: the picture, then his line on the white border."""
    rr(c, -FW / 2 + 10, -FH / 2 + 20, FW, FH, 12, P('#000000', 130, blur=22))
    rr(c, -FW / 2, -FH / 2, FW, FH, 12, P('#fffdf6' if i < 4 else '#fff1c4')); rr(c, -FW / 2, -FH / 2, FW, FH, 12, P(GOLD if i == 4 else '#e3dccb', stroke=5 if i == 4 else 3))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(X0, Y0, X1, Y1), True); scene(c, i); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(X0, Y0, X1, Y1), P('#000000', 40, stroke=3, cap=False))
    logo(c, X1 - 86, Y0 + 22, 64)
    hand(c, f'{RANKS[i]} birthday', 0, Y1 + 80, 60, INK, wt=800)
    hand(c, LINES[i], 0, Y1 + 150, 44, '#5b7083')


def num(c, x, y, n, r=50):
    c.drawCircle(x + 3, y + 6, r, P('#000000', 110, blur=8)); c.drawCircle(x, y, r, P(GOLD)); c.drawCircle(x, y, r, P('#ffffff', stroke=6)); text(c, str(n), x, y + r * .36, r * 1.1, INK, 900, 'c')


def s1(c):
    surface(c, 'desk'); header(c); brand_bar(c)
    title2(c, "Dr John Smith's birthday.", 'Every rank. Which party do you want?', 356, size=96, sub_size=60, shadow=.4)
    spots = [(196, 730, -5), (540, 716, 3), (884, 734, -3), (350, 1130, 4), (736, 1126, -4)]
    for i, (x, y, rot) in enumerate(spots):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(.385, .385); photo(c, i); c.restore()
    for i, (x, y, rot) in enumerate(spots): num(c, x - 124, y - 150, i + 1, 42)
    rr(c, 60, 1400 + 8, 600, 104, 52, P('#000000', 90, blur=14)); rr(c, 60, 1400, 600, 104, 52, P('#ffffff')); text(c, 'Comment 1 to 5', 360, 1470, 56, INK, 900, 'c')
    swipe(c, 700, 1414)


def rank_slide(i):
    def f(c):
        surface(c, KINDS[i]); header(c); brand_bar(c)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4)
        c.save(); c.translate(960, 190); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()
        c.save(); c.translate(540, 870); c.rotate((-2, 2, -1.5, 1.5, -1)[i]); c.scale(.76, .76); photo(c, i)
        for sx, sy, r_ in ((-FW / 2 + 30, -FH / 2 + 8, -38), (FW / 2 - 30, -FH / 2 + 8, 38)):       # tape on the top corners
            c.save(); c.translate(sx, sy); c.rotate(r_); rr(c, -80, -26, 160, 52, 4, P('#f6efdc', 225)); c.restore()
        c.restore()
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
