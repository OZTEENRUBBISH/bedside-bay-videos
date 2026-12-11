"""Broke to Rich photo set 33 — "Dr John Smith's day off. Every rank. Which one do you take?" The climb told through
five postcards he sends on his one day off. Slide 1 is a flat-lay of all five postcards on a desk, numbered 1 to 5, and
asks the viewer to comment the one they would take; slides 2 to 6 show one postcard per rank, taped to that rank's
surface with his hand-written line under it and the career card below. Intern: the couch (a sagging sofa, a pizza box,
a brick-wall view). Resident: a tent (night sky, campfire). Registrar: the beach (umbrella, sailboat). Consultant: the
mountains (snow, a cabin with smoke). ED Director: his own island (sunset, palms, a yacht). The last slide carries the
Play free button. The trips, props and the bank amounts after the $2,000 start are illustrative. No real places or brands.
Usage: python3 b2r_33_postcards_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from fullgame_02 import OUT, BANK
from b2r_20_bag_photos import sh, hand, tape, surface, header, _poly

PW, PH = 920, 600                      # postcard size
PLACES = ['THE COUCH', 'A TENT', 'THE BEACH', 'THE MOUNTAINS', 'HIS OWN ISLAND']
SUBS = ['Day off: the couch.', 'Day off: a tent.', 'Day off: the beach.', 'Day off: the mountains.', 'Day off: his own island.']
LINES = ['Wish you were here. Bring food.', 'Slept outside. On purpose this time.', 'Got a tan. Kept the pager on.', 'Phone off. First time ever.', 'Liked the view. Bought it.']
KINDS = ['floor', 'lino', 'desk', 'walnut', 'marble']
NOTES = ['Swipe: Resident', 'Swipe: Registrar', 'Swipe: Consultant', 'Swipe: the top', '']
X0, Y0, X1, Y1 = -PW / 2 + 24, -PH / 2 + 24, PW / 2 - 24, PH / 2 - 24      # the picture inside the white border


def R(x, y, w, h): return skia.Rect.MakeXYWH(x, y, w, h)


def pine(c, x, y, s, col='#1f5a48'):
    rr(c, x - 6 * s, y - 20 * s, 12 * s, 30 * s, 3, P('#5a3a22'))
    for k in range(3): c.drawPath(_poly([(x - (46 - k * 10) * s, y - (16 + k * 34) * s), (x + (46 - k * 10) * s, y - (16 + k * 34) * s), (x, y - (76 + k * 34) * s)]), P(col))


def palm(c, x, y, s, lean=1):
    tr = skia.Path(); tr.moveTo(x, y); tr.quadTo(x + 26 * s * lean, y - 90 * s, x + 14 * s * lean, y - 170 * s); c.drawPath(tr, P('#7a4f2a', stroke=15 * s))
    tx, ty = x + 14 * s * lean, y - 170 * s
    for a in (-160, -120, -60, -20, 20, 200):
        r = math.radians(a); lf = skia.Path(); lf.moveTo(tx, ty); lf.quadTo(tx + math.cos(r) * 60 * s, ty + math.sin(r) * 60 * s - 26 * s, tx + math.cos(r) * 104 * s, ty + math.sin(r) * 70 * s + 14 * s)
        c.drawPath(lf, P('#1f8a5a', stroke=15 * s))
    c.drawCircle(tx - 6 * s, ty + 6 * s, 9 * s, P('#5a3a22')); c.drawCircle(tx + 8 * s, ty + 8 * s, 9 * s, P('#5a3a22'))


def scene(c, i):
    """The picture on postcard i, inside X0..X1 x Y0..Y1."""
    w, h = X1 - X0, Y1 - Y0
    if i == 0:      # the couch
        c.drawRect(R(X0, Y0, w, h), P('#cbbba6')); c.drawRect(R(X0, 150, w, Y1 - 150), P('#7a6654')); c.drawRect(R(X0, 150, w, 12), P('#5d4c3d'))
        crack = _poly([(120, Y0), (100, -190), (130, -150), (108, -90)], False); c.drawPath(crack, P('#9c8c78', stroke=4))
        rr(c, -400, -230, 190, 180, 6, P('#5d4c3d')); rr(c, -388, -218, 166, 156, 4, P('#a4553a'))                    # window: a brick wall
        for r_ in range(6):
            c.drawLine(-388, -218 + r_ * 26, -222, -218 + r_ * 26, P('#c98a70', stroke=3, cap=False))
            for b in range(4): c.drawLine(-388 + b * 44 + (22 if r_ % 2 else 0), -218 + r_ * 26, -388 + b * 44 + (22 if r_ % 2 else 0), -192 + r_ * 26, P('#c98a70', stroke=3, cap=False))
        c.drawLine(-305, -218, -305, -62, P('#5d4c3d', stroke=8, cap=False))
        c.drawOval(R(-330, 196, 560, 50), P('#000000', 60, blur=10))
        rr(c, -300, -60, 500, 180, 40, P('#6f7a52')); rr(c, -330, 30, 560, 150, 36, P('#7d8a5c'))                      # sofa
        rr(c, -340, 0, 80, 190, 34, P('#8a9766')); rr(c, 160, 0, 80, 190, 34, P('#8a9766'))
        sag = skia.Path(); sag.moveTo(-250, 60); sag.quadTo(-50, 110, 150, 60); c.drawPath(sag, P('#5f6a45', stroke=7))
        c.save(); c.rotate(-10, -130, 100); rr(c, -180, 70, 100, 70, 8, P('#b9844c')); c.restore()                     # patch
        for lx in (-300, 190): rr(c, lx, 176, 26, 30, 4, P('#3a2c22'))
        c.save(); c.rotate(-6, 40, 30); rr(c, -40, -6, 160, 44, 6, P('#e9dcc0')); rr(c, -40, -6, 160, 10, 4, P('#d64545')); text(c, 'PIZZA', 40, 30, 22, '#d64545', 900, 'c'); c.restore()
        rr(c, 262, -40, 110, 190, 6, P('#5d4c3d')); rr(c, 250, -110, 134, 84, 10, P('#2a2f36')); rr(c, 260, -100, 114, 64, 6, P('#9fb2c2'))   # tiny TV on a crate
        for k in range(5): c.drawLine(262, -92 + k * 12, 372, -90 + k * 12, P('#ffffff', 120, stroke=3, cap=False))
        doctor(c, -20, 52, .34, 'intern', .5, la=30, ra=-30, mood='tired')
    elif i == 1:    # a tent
        c.drawRect(R(X0, Y0, w, h), grad(0, Y0, 0, Y1, ['#0b1430', '#1d3a5c', '#2f6a6a']))
        for k in range(26): c.drawCircle(X0 + (k * 137) % w, Y0 + (k * 71) % 260, 2 + k % 3, P('#ffffff', 220))
        c.drawCircle(300, -180, 54, P('#fff4cf')); c.drawCircle(322, -192, 46, P('#16264a'))
        c.drawPath(_poly([(X0, 120), (-260, -40), (-60, 80), (140, -70), (X1, 90), (X1, Y1), (X0, Y1)]), P('#12322f'))
        c.drawRect(R(X0, 130, w, Y1 - 130), P('#1f4a33'))
        pine(c, -360, 150, 1.5, '#0f3a2c'); pine(c, 380, 150, 1.2, '#0f3a2c'); pine(c, -280, 170, 1.0, '#165040')
        c.drawPath(_poly([(-190, 200), (-20, -60), (150, 200)]), P('#f08a3c')); c.drawPath(_poly([(-20, -60), (150, 200), (60, 200)]), P('#d6702a'))
        c.drawPath(_poly([(-60, 200), (-20, 60), (20, 200)]), P('#3a2010')); c.drawLine(-20, -60, -20, -84, P('#dfe5ea', stroke=5))
        c.drawCircle(250, 180, 90, P('#ffb347', 70, blur=40))
        for a_, b_ in ((-34, 30), (34, -30)): c.save(); c.rotate(a_ / 2, 250, 208); rr(c, 196, 200, 108, 18, 8, P('#5a3a22')); c.restore()
        fl = skia.Path(); fl.moveTo(214, 200); fl.quadTo(206, 140, 246, 96); fl.quadTo(250, 140, 272, 130); fl.quadTo(300, 170, 286, 200); fl.close(); c.drawPath(fl, P('#f5732e'))
        f2 = skia.Path(); f2.moveTo(232, 200); f2.quadTo(230, 164, 252, 138); f2.quadTo(274, 170, 268, 200); f2.close(); c.drawPath(f2, P('#ffd34d'))
        doctor(c, -300, 236, .36, 'resident', .5, la=10, ra=-150, mood='happy')
    elif i == 2:    # the beach
        c.drawRect(R(X0, Y0, w, h), grad(0, Y0, 0, 40, ['#58b8ee', '#bfe6f7'])); c.drawCircle(-300, -170, 64, P('#ffd34d')); c.drawCircle(-300, -170, 96, P('#ffd34d', 60))
        for cx_, cy_ in ((120, -190), (300, -140)):
            for d in (-40, 0, 40): c.drawCircle(cx_ + d, cy_ + (0 if d else -16), 34, P('#ffffff', 235))
        c.drawRect(R(X0, 10, w, 110), grad(0, 10, 0, 120, ['#1f8fc4', '#3fc0c9']))
        for k in range(6): c.drawLine(X0 + 40 + k * 150, 46 + (k % 2) * 30, X0 + 110 + k * 150, 46 + (k % 2) * 30, P('#ffffff', 160, stroke=5))
        c.drawPath(_poly([(150, 20), (150, -60), (210, 14)]), P('#ffffff')); c.drawPath(_poly([(140, 20), (140, -40), (100, 14)]), P('#f4f1ea')); rr(c, 96, 18, 124, 18, 8, P('#d64545'))
        c.drawRect(R(X0, 110, w, Y1 - 110), P('#f2d9a0')); wv = skia.Path(); wv.moveTo(X0, 116)
        for k in range(8): wv.quadTo(X0 + k * 110 + 55, 96 + (k % 2) * 34, X0 + (k + 1) * 110, 116)
        c.drawPath(wv, P('#ffffff', 230, stroke=9))
        c.drawLine(-180, -110, -150, 230, P('#8a6a44', stroke=9))
        um = skia.Path(); um.addArc(R(-350, -220, 340, 240), 180, 180); um.close(); c.drawPath(um, P('#e5484d'))
        for k in (0, 2): s_ = skia.Path(); s_.moveTo(-180, -100); s_.arcTo(R(-350, -220, 340, 240), 180 + k * 72 + 36, 36, False); s_.close(); c.drawPath(s_, P('#ffffff'))
        c.save(); c.rotate(-4, -60, 200); rr(c, -230, 170, 300, 70, 10, P('#17b3a3'))
        for k in range(5): c.drawRect(R(-200 + k * 60, 170, 24, 70), P('#ffffff', 200))
        c.restore()
        rr(c, 300, 196, 60, 44, 8, P('#16202b')); rr(c, 310, 204, 40, 16, 3, P('#9fe6c0')); c.drawCircle(350, 230, 4, P('#e5484d'))     # the pager, on the sand
        doctor(c, 180, 250, .36, 'surgeon', .5, la=150, ra=-150, mood='happy')
    elif i == 3:    # the mountains
        c.drawRect(R(X0, Y0, w, h), grad(0, Y0, 0, Y1, ['#7fc4ee', '#e6f4fb']))
        for (mx, my, mw, col) in ((-250, -210, 330, '#6f86a8'), (160, -250, 380, '#5b7396'), (-20, -150, 260, '#8298b8')):
            c.drawPath(_poly([(mx - mw, 120), (mx, my), (mx + mw, 120)]), P(col))
            c.drawPath(_poly([(mx - mw * .26, my + (120 - my) * .26), (mx, my), (mx + mw * .26, my + (120 - my) * .26), (mx + mw * .12, my + (120 - my) * .2), (mx, my + (120 - my) * .3), (mx - mw * .12, my + (120 - my) * .2)]), P('#ffffff'))
        c.drawRect(R(X0, 110, w, Y1 - 110), P('#f4f8fb')); c.drawOval(R(-460, 90, 500, 90), P('#ffffff')); c.drawOval(R(60, 100, 460, 80), P('#e9f1f7'))
        for px, s_ in ((-380, 1.5), (-290, 1.1), (360, 1.4), (290, 1.0)): pine(c, px, 170, s_)
        rr(c, 60, 20, 250, 150, 6, P('#8a5a34'))                                                                         # log cabin
        for k in range(5): c.drawLine(60, 44 + k * 28, 310, 44 + k * 28, P('#6f4526', stroke=4, cap=False))
        c.drawPath(_poly([(36, 30), (185, -80), (334, 30)]), P('#5b3a22')); c.drawPath(_poly([(36, 30), (185, -80), (334, 30), (310, 30), (185, -56), (60, 30)]), P('#ffffff'))
        rr(c, 110, 80, 60, 90, 6, P('#3a2416')); rr(c, 210, 70, 66, 54, 6, P('#ffd34d')); c.drawLine(243, 70, 243, 124, P('#8a5a34', stroke=5, cap=False))
        rr(c, 250, -70, 34, 60, 4, P('#6f4526'))
        for k, (sx, sy, sr) in enumerate(((270, -100, 20), (286, -140, 26), (310, -186, 32))): c.drawCircle(sx, sy, sr, P('#ffffff', 220 - k * 40))
        doctor(c, -130, 246, .36, 'consultant', .5, la=10, ra=-150, mood='happy')
    else:           # his own island
        c.drawRect(R(X0, Y0, w, h), grad(0, Y0, 0, 60, ['#3b1d5e', '#e5484d', '#ffb347'])); c.drawCircle(-40, 58, 130, P('#fff0b8')); c.drawCircle(-40, 58, 190, P('#ffd34d', 60))
        c.drawRect(R(X0, 56, w, Y1 - 56), grad(0, 56, 0, Y1, ['#6a3a8a', '#24204a']))
        for k in range(7): c.drawLine(-40 - 110 + k * 12, 82 + k * 26, -40 + 110 - k * 12, 82 + k * 26, P('#ffd98a', 200 - k * 20, stroke=7))
        isl = skia.Path(); isl.moveTo(-440, 250); isl.quadTo(-300, 70, -110, 250); isl.close(); c.drawPath(isl, P('#f2d9a0'))
        g = skia.Path(); g.moveTo(-390, 200); g.quadTo(-300, 100, -180, 200); g.close(); c.drawPath(g, P('#1f8a5a'))
        palm(c, -330, 170, 1.0, 1); palm(c, -250, 184, .8, -1)
        rr(c, -300, 196, 6, 50, 2, P('#ffffff')); c.drawPath(_poly([(-294, 196), (-240, 208), (-294, 222)]), P(GOLD)); text(c, 'JS', -278, 216, 15, INK, 900, 'c')
        hull = _poly([(130, 150), (420, 150), (380, 200), (160, 200)]); c.drawPath(hull, P('#ffffff')); c.drawLine(140, 172, 400, 172, P(GOLD, stroke=5))   # yacht
        rr(c, 200, 106, 150, 46, 8, P('#eef2f6')); rr(c, 230, 74, 90, 34, 8, P('#ffffff'))
        for k in range(4): rr(c, 212 + k * 34, 118, 22, 16, 4, P('#24204a'))
        c.drawLine(275, 74, 275, 30, P('#dfe5ea', stroke=4)); c.drawLine(130, 204, 430, 204, P('#ffffff', 120, stroke=5))
        doctor(c, 30, 252, .36, 'director', .5, la=10, ra=-150, mood='happy')
        sparkle(c, 380, -200, 30, 255, '#fff4cf'); sparkle(c, -380, -210, 20, 255, '#fff4cf')


def postcard(c, i):
    """Postcard i drawn around (0, 0), PW x PH."""
    rr(c, -PW / 2 + 10, -PH / 2 + 20, PW, PH, 14, P('#000000', 130, blur=22))
    rr(c, -PW / 2, -PH / 2, PW, PH, 14, P('#fffdf6' if i < 4 else '#ffe9a8')); rr(c, -PW / 2, -PH / 2, PW, PH, 14, P(GOLD if i == 4 else '#e3dccb', stroke=5 if i == 4 else 3))
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(X0, Y0, X1, Y1), 8, 8), True); scene(c, i)
    c.drawRect(R(X0, Y0, X1 - X0, 190), grad(0, Y0, 0, Y0 + 190, ['#000000', '#000000'], 0)); c.restore()
    c.save(); c.rotate(-3, X0 + 40, Y0 + 60)                                                    # "Greetings from" ribbon
    lab = PLACES[i]; s = fit(lab, 78, 560); bw = max(tw(lab, s, 900), tw('GREETINGS FROM', 28, 900)) + 56
    rr(c, X0 + 22, Y0 + 26 + 6, bw, 142, 18, P('#000000', 100, blur=10)); rr(c, X0 + 22, Y0 + 26, bw, 142, 18, P(INK, 235)); rr(c, X0 + 22, Y0 + 26, bw, 142, 18, P(GOLD, stroke=4))
    text(c, 'GREETINGS FROM', X0 + 50, Y0 + 72, 28, GOLD, 900); text(c, lab, X0 + 50, Y0 + 142, s, '#ffffff', 900); c.restore()
    c.save(); c.translate(X1 - 74, Y0 + 86); c.rotate(5)                                        # stamp with the logo
    rr(c, -52, -62, 104, 124, 4, P('#fffdf6'))
    for k in range(6): c.drawCircle(-52, -52 + k * 21, 6, P('#000000', 40)); c.drawCircle(52, -52 + k * 21, 6, P('#000000', 40))
    rr(c, -40, -50, 80, 100, 4, P('#dff1f4')); logo(c, -28, -40, 56); text(c, 'DAY OFF', 0, 42, 14, INK, 900, 'c'); c.restore()
    c.drawCircle(X1 - 160, Y0 + 124, 50, P(INK, 110, stroke=4)); c.drawCircle(X1 - 160, Y0 + 124, 38, P(INK, 110, stroke=3))
    for k in range(3): c.drawLine(X1 - 230, Y0 + 104 + k * 18, X1 - 60, Y0 + 96 + k * 18, P(INK, 90, stroke=3))


def num(c, x, y, n, r=50):
    c.drawCircle(x + 3, y + 6, r, P('#000000', 110, blur=8)); c.drawCircle(x, y, r, P(GOLD)); c.drawCircle(x, y, r, P('#ffffff', stroke=6)); text(c, str(n), x, y + r * .36, r * 1.1, INK, 900, 'c')


def s1(c):
    surface(c, 'desk'); header(c); brand_bar(c)
    title2(c, "Dr John Smith's day off.", 'Every rank. Which one do you take?', 356, size=96, sub_size=62, shadow=.4)
    spots = [(290, 700, -5), (792, 716, 4), (286, 1000, 3), (796, 1010, -4), (540, 1268, -2)]
    for i, (x, y, rot) in enumerate(spots):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(.5, .5); postcard(c, i); c.restore()
    for i, (x, y, rot) in enumerate(spots): num(c, x + (200 if i == 3 else -200), y + 112, i + 1, 46)
    rr(c, 60, 1450 + 8, 600, 104, 52, P('#000000', 90, blur=14)); rr(c, 60, 1450, 600, 104, 52, P('#ffffff')); text(c, 'Comment 1 to 5', 360, 1520, 56, INK, 900, 'c')
    swipe(c, 700, 1464)


def rank_slide(i):
    def f(c):
        surface(c, KINDS[i]); header(c); brand_bar(c)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4)
        c.save(); c.translate(960, 190); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()
        c.save(); c.translate(540, 826); c.rotate((-2, 2, -1.5, 1.5, -1)[i]); postcard(c, i)
        for sx, sy, r_ in ((-PW / 2 + 30, -PH / 2 + 8, -38), (PW / 2 - 30, -PH / 2 + 8, 38)):     # tape on the top corners
            c.save(); c.translate(sx, sy); c.rotate(r_); rr(c, -70, -22, 140, 44, 4, P('#f6efdc', 225)); c.restore()
        c.restore()
        tape(c, 540, 1186, '“' + LINES[i] + '”', (-2, 2, -2, 2, -1)[i], 40)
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
