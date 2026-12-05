"""Broke to Rich photo set 29 — "Where Dr John Smith sits after a shift. Every rank." One seat per rank with him
standing beside it in that rank's outfit. Intern: an upturned crate in a bare room. Resident: a sagging second-hand
sofa with a spring poking out and books for a leg. Registrar: a proper two-seater with a cushion and a rug.
Consultant: a buttoned leather armchair under a reading lamp. ED Director: a huge corner sofa in front of the skyline.
Then the Play free card. Every prop and the bank amounts after the $2,000 start are illustrative. No real brands.
Usage: python3 b2r_29_sofa_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from fullgame_02 import OUT, BANK

FL = 1130                    # where the wall meets the floor
BASE = 1216                  # where furniture stands
DX = 900
WALL = [['#27303b', '#181d25'], ['#3f6f6a', '#2a504c'], ['#e9a76a', '#c97a4a'], ['#1d4a52', '#0d2a30'], ['#231a52', '#6a2f73', '#f27a6f']]
FLOOR = ['#2b241f', '#6f5a45', '#9a6a3c', '#4a2a15', '#efe6d6']
SUBS = ['An upturned crate.', 'Second-hand. One spring out.', 'A real two-seater.', 'Leather. Reading lamp.', 'The corner sofa. Skyline view.']
NOTES = ['1. Intern: a crate', 'Swipe: a real sofa', 'Swipe: leather', 'Swipe: the top floor', 'Same doctor. Better seat.']


def legs(c, xs, h=34, col='#3a2a1a', w=22):
    for x in xs: rr(c, x - w / 2, BASE - h, w, h, 5, P(col))


def s_crate(c):
    c.drawOval(skia.Rect.MakeXYWH(20, 640, 320, 180), P('#141a21', 150, blur=30))                    # damp patch
    c.drawLine(420, 0, 420, 560, P('#39424e', stroke=6)); c.drawCircle(420, 590, 32, P('#fff3c4', 220)); c.drawCircle(420, 610, 240, P('#fff3c4', 40, blur=90))
    cr = skia.Path(); cr.moveTo(700, 600); cr.lineTo(676, 680); cr.lineTo(706, 740); cr.lineTo(684, 820); c.drawPath(cr, P('#10151b', stroke=5))
    c.drawOval(skia.Rect.MakeXYWH(150, BASE - 16, 560, 44), P('#000000', 90, blur=14))
    x, y, w, h = 200, BASE - 300, 440, 300
    rr(c, x, y, w, h, 8, P('#8a6a44')); rr(c, x, y, w, h, 8, P('#5f4528', stroke=7))
    for j in range(4): rr(c, x + 18, y + 22 + j * 68, w - 36, 44, 5, P('#a07c52')); c.drawCircle(x + 36, y + 44 + j * 68, 5, P('#5f4528')); c.drawCircle(x + w - 36, y + 44 + j * 68, 5, P('#5f4528'))
    c.save(); c.rotate(-4, x + w / 2, y + 200); rr(c, x + 110, y + 170, 220, 70, 4, P('#f4f1ea', 235)); text(c, 'THIS SIDE UP', x + 220, y + 218, 28, '#d64545', 900, 'c'); c.restore()
    rr(c, x + 26, y - 34, w - 52, 44, 20, P('#6f7f8f')); rr(c, x + 26, y - 34, w - 52, 44, 20, P('#4a5866', stroke=5))        # one flat cushion
    for sx in (x + 120, x + 230, x + 330): c.drawLine(sx, y - 26, sx + 10, y + 2, P('#4a5866', stroke=4))
    cx = 110                                                                                        # noodle cup on the floor
    cup = skia.Path(); cup.moveTo(cx - 46, BASE - 96); cup.lineTo(cx + 46, BASE - 96); cup.lineTo(cx + 34, BASE); cup.lineTo(cx - 34, BASE); cup.close()
    c.drawPath(cup, P('#f4f1ea')); rr(c, cx - 44, BASE - 70, 88, 34, 2, P('#d64545')); c.drawLine(cx + 10, BASE - 96, cx + 40, BASE - 170, P('#c9a26a', stroke=6)); c.drawLine(cx + 24, BASE - 96, cx + 62, BASE - 164, P('#c9a26a', stroke=6))


def sofa(c, x, w, col, dark, back=250, seat=120, arm=70, n=2, light=None, piping=None, leg='#3a2a1a'):
    """Front view of a sofa standing on BASE from x to x + w."""
    top = BASE - 40 - seat - back
    c.drawOval(skia.Rect.MakeXYWH(x - 20, BASE - 20, w + 40, 48), P('#000000', 80, blur=14))
    legs(c, (x + 40, x + w - 40), 44, leg)
    rr(c, x + arm * .5, top, w - arm, back + seat, 46, P(col)); rr(c, x + arm * .5, top, w - arm, back + seat, 46, P(dark, stroke=6))
    cw = (w - 2 * arm - 12) / n
    for j in range(n):
        rr(c, x + arm + 6 + j * cw + 6, top + 26, cw - 12, back - 30, 30, P(light or col)); rr(c, x + arm + 6 + j * cw + 6, top + 26, cw - 12, back - 30, 30, P(dark, 150, stroke=5))
    rr(c, x + arm - 8, BASE - 40 - seat, w - 2 * arm + 16, seat, 26, P(light or col)); rr(c, x + arm - 8, BASE - 40 - seat, w - 2 * arm + 16, seat, 26, P(dark, stroke=6))
    for j in range(1, n): c.drawLine(x + arm + 6 + j * cw, BASE - 36 - seat, x + arm + 6 + j * cw, BASE - 46, P(dark, stroke=5))
    for ax in (x, x + w - arm):
        rr(c, ax, BASE - 40 - seat - 86, arm, seat + 86, 30, P(col)); rr(c, ax, BASE - 40 - seat - 86, arm, seat + 86, 30, P(dark, stroke=6))
        if piping: c.drawLine(ax + 14, BASE - 40 - seat - 60, ax + arm - 14, BASE - 40 - seat - 60, P(piping, stroke=5))
    return top


def s_sag(c):
    c.drawRect(skia.Rect.MakeXYWH(0, 770, W, 12), P('#2a504c'))
    for j in range(7): c.drawLine(40 + j * 160, 530, 40 + j * 160, 770, P('#ffffff', 10, stroke=40, cap=False))   # tired wallpaper stripes
    rr(c, 130, 600, 210, 150, 6, P('#e9e2cf')); rr(c, 144, 614, 182, 122, 4, P('#7aa6a0')); c.save(); c.rotate(5, 235, 675); c.restore()
    x, w = 70, 700; col, dk = '#b59a3c', '#7d6a22'
    c.drawOval(skia.Rect.MakeXYWH(x - 20, BASE - 20, w + 40, 48), P('#000000', 80, blur=14))
    rr(c, x + 30, BASE - 44, 22, 44, 5, P('#3a2a1a'))                                                # one real leg...
    for j, bc in enumerate(('#d64545', '#3a8fd6', '#e9e2cf')): rr(c, x + w - 110, BASE - 16 - j * 15, 90 - j * 6, 15, 3, P(bc))   # ...and three books
    top = BASE - 44 - 120 - 230
    back = skia.Path(); back.moveTo(x + 40, BASE - 60); back.lineTo(x + 40, top + 50); back.quadTo(x + 40, top, x + 100, top)
    back.quadTo(x + w / 2, top + 50, x + w - 100, top + 6); back.quadTo(x + w - 40, top + 6, x + w - 40, top + 56); back.lineTo(x + w - 40, BASE - 60); back.close()
    c.drawPath(back, P(col)); c.drawPath(back, P(dk, stroke=6))
    c.drawLine(x + w / 2, top + 40, x + w / 2 - 6, BASE - 170, P(dk, 170, stroke=5))
    seat = skia.Path(); sy = BASE - 44 - 120; seat.moveTo(x + 62, sy); seat.quadTo(x + w / 2, sy + 60, x + w - 62, sy + 6)            # the sag
    seat.lineTo(x + w - 62, BASE - 44); seat.quadTo(x + w / 2, BASE - 8, x + 62, BASE - 44); seat.close()
    c.drawPath(seat, P('#c4a945')); c.drawPath(seat, P(dk, stroke=6))
    for ax, tilt in ((x, -3), (x + w - 76, 4)):
        c.save(); c.rotate(tilt, ax + 38, BASE - 100); rr(c, ax, BASE - 44 - 200, 76, 200, 30, P(col)); rr(c, ax, BASE - 44 - 200, 76, 200, 30, P(dk, stroke=6)); c.restore()
    rr(c, x + 150, top + 80, 110, 90, 8, P('#8fbdb6')); rr(c, x + 150, top + 80, 110, 90, 8, P('#ffffff', 200, stroke=5))            # patch, stitched on
    for j in range(5): c.drawLine(x + 160 + j * 22, top + 74, x + 168 + j * 22, top + 86, P('#ffffff', stroke=4))
    sx, sy0 = x + 470, sy + 34                                                                       # the spring
    sp = skia.Path(); sp.moveTo(sx, sy0)
    for j in range(5): sp.quadTo(sx + (46 if j % 2 == 0 else -46), sy0 - 16 - j * 30, sx, sy0 - 30 - j * 30)
    c.drawPath(sp, P('#c9d2da', stroke=9)); c.drawPath(sp, P('#5b6672', 120, stroke=3))
    rr(c, sx - 34, sy0 - 12, 68, 22, 8, P(dk))
    for a in (-40, 0, 40): c.drawLine(sx + math.sin(math.radians(a)) * 70, sy0 - 190 - math.cos(math.radians(a)) * 20, sx + math.sin(math.radians(a)) * 104, sy0 - 190 - math.cos(math.radians(a)) * 50, P('#ffffff', 220, stroke=6))
    text(c, 'BOING', sx + 96, sy0 - 150, 34, '#ffffff', 900, a=230)
    rr(c, x + 30, BASE + 60, 0, 0, 0, P('#000000', 0))
    c.save(); c.rotate(-6, 250, 566); rr(c, 150, 536, 220, 60, 6, P('#ffe36e')); text(c, 'FREE. TAKE IT.', 260, 577, 28, INK, 900, 'c'); c.restore()


def s_two(c):
    c.drawCircle(160, 600, 280, P('#fff3c4', 80, blur=90))
    rr(c, 90, 540, 210, 280, 10, P('#ffffff')); rr(c, 104, 554, 182, 252, 6, grad(0, 554, 0, 806, ['#8fd3f4', '#dff4fb'])); c.drawCircle(240, 610, 28, P('#ffe36e'))
    c.drawLine(195, 554, 195, 806, P('#ffffff', stroke=8, cap=False)); c.drawLine(104, 680, 286, 680, P('#ffffff', stroke=8, cap=False))
    rr(c, 440, 580, 190, 150, 8, P('#fdf9ee')); rr(c, 454, 594, 162, 122, 4, P('#17b3a3', 120)); c.drawCircle(535, 655, 32, P('#ffffff', 210))
    c.drawOval(skia.Rect.MakeXYWH(40, BASE - 30, 760, 110), P('#b5503a')); c.drawOval(skia.Rect.MakeXYWH(70, BASE - 16, 700, 82), P('#d0694c'))     # rug
    top = sofa(c, 110, 620, '#17a394', '#0f766e', back=230, seat=120, arm=74, n=2, light='#22bfae', leg='#8a5a2c')
    c.save(); c.rotate(-12, 300, BASE - 230); rr(c, 232, BASE - 300, 140, 140, 26, P(GOLD)); rr(c, 232, BASE - 300, 140, 140, 26, P('#c98f1f', stroke=5)); c.drawCircle(302, BASE - 230, 9, P('#c98f1f')); c.restore()
    rr(c, 20, BASE - 150, 80, 22, 6, P('#8a5a2c')); rr(c, 52, BASE - 130, 16, 130, 4, P('#8a5a2c'))                                        # side table + mug
    rr(c, 34, BASE - 200, 50, 50, 8, P('#ffffff')); c.drawArc(skia.Rect.MakeXYWH(72, BASE - 192, 28, 30), -90, 180, False, P('#ffffff', stroke=7))
    for j in range(2):
        s = skia.Path(); s.moveTo(48 + j * 18, BASE - 210); s.quadTo(38 + j * 18, BASE - 232, 50 + j * 18, BASE - 250); c.drawPath(s, P('#ffffff', 170, stroke=5))


def s_leather(c):
    for px in range(5): c.drawRect(skia.Rect.MakeXYWH(30 + px * 212, 850, 180, 250), P('#2a626c', 140, stroke=5))
    c.drawRect(skia.Rect.MakeXYWH(0, 820, W, 10), P('#2a626c'))
    for j in range(3):                                                                              # bookshelf
        rr(c, 40, 640 + j * 68, 260, 10, 3, P('#3a2a1a'))
        for q in range(7): rr(c, 52 + q * 34, 648 + j * 68 - 70 + (q * 7 + j * 3) % 14, 26, 62 - (q * 7 + j * 3) % 14, 3, P(['#b5503a', '#e3b04a', '#2a7a4b', '#3a8fd6', '#e9e2cf'][(q + j) % 5]))
    lx = 690                                                                                        # reading lamp
    c.drawCircle(lx - 60, 700, 300, P('#ffe7a0', 60, blur=90))
    rr(c, lx - 8, 650, 16, BASE - 650, 6, P('#c98f1f')); c.drawOval(skia.Rect.MakeXYWH(lx - 70, BASE - 22, 140, 30), P('#b9841f'))
    sh = skia.Path(); sh.moveTo(lx - 60, 560); sh.lineTo(lx + 60, 560); sh.lineTo(lx + 100, 690); sh.lineTo(lx - 100, 690); sh.close(); c.drawPath(sh, P('#fbe9c0')); c.drawPath(sh, P('#c98f1f', stroke=5))
    cone = skia.Path(); cone.moveTo(lx - 96, 692); cone.lineTo(lx + 96, 692); cone.lineTo(lx + 60, BASE); cone.lineTo(lx - 420, BASE); cone.close(); c.drawPath(cone, P('#ffe7a0', 34))
    x, w = 150, 470; col, dk = '#7a3f1d', '#4a2410'
    c.drawOval(skia.Rect.MakeXYWH(x - 20, BASE - 20, w + 40, 48), P('#000000', 100, blur=14))
    legs(c, (x + 50, x + w - 50), 40, '#2a1a0e', 26)
    top = BASE - 40 - 130 - 330
    wing = skia.Path(); wing.moveTo(x + 30, BASE - 150); wing.lineTo(x + 20, top + 80); wing.quadTo(x + w / 2, top - 70, x + w - 20, top + 80); wing.lineTo(x + w - 30, BASE - 150); wing.close()
    c.drawPath(wing, grad(x, 0, x + w, 0, ['#6a3518', '#93502a', '#6a3518'])); c.drawPath(wing, P(dk, stroke=7))
    for r_ in range(4):                                                                              # buttons, diamond pattern
        for q in range(4 if r_ % 2 == 0 else 3):
            bx = x + 100 + q * 90 + (0 if r_ % 2 == 0 else 45); by = top + 110 + r_ * 62
            c.drawCircle(bx, by, 9, P(dk)); c.drawCircle(bx - 2, by - 2, 4, P('#b9743f'))
            if r_ < 3:
                for sgn in (-1, 1): c.drawLine(bx, by, bx + sgn * 45, by + 62, P(dk, 90, stroke=3))
    rr(c, x + 56, BASE - 40 - 130, w - 112, 130, 30, P('#93502a')); rr(c, x + 56, BASE - 40 - 130, w - 112, 130, 30, P(dk, stroke=6))
    for ax in (x, x + w - 86):
        rr(c, ax, BASE - 40 - 250, 86, 250, 40, P(col)); rr(c, ax, BASE - 40 - 250, 86, 250, 40, P(dk, stroke=6))
        c.drawCircle(ax + 43, BASE - 40 - 206, 26, P('#93502a')); c.drawCircle(ax + 43, BASE - 40 - 206, 26, P(dk, stroke=5))
        for j in range(4): c.drawCircle(ax + 43, BASE - 150 + j * 28, 6, P(GOLD))                    # brass studs
    c.save(); c.rotate(8, x + w / 2, BASE - 150); rr(c, x + 170, BASE - 196, 130, 34, 4, P('#fdf9ee')); rr(c, x + 170, BASE - 196, 130, 34, 4, P('#b5503a', stroke=4)); c.restore()   # an open book left on the seat


def s_corner(c):
    c.drawCircle(700, 1010, 260, P('#ffe2a6', 90, blur=70)); c.drawCircle(700, 1010, 110, P('#fff0c4'))
    for j, (bx, bw, bh) in enumerate(((0, 110, 260), (120, 80, 380), (230, 120, 220), (560, 90, 300), (800, 130, 420), (940, 140, 280))):
        rr(c, bx, FL - bh, bw, bh, 4, P('#2a1f55', 215))
        for q in range(int(bh / 62)):
            for r_ in range(int(bw / 36)):
                if (j + q * 2 + r_) % 3: c.drawRect(skia.Rect.MakeXYWH(bx + 14 + r_ * 32, FL - bh + 18 + q * 56, 14, 22), P('#ffd98a', 200))
    for wx in (0, 360, 720, 1080): c.drawRect(skia.Rect.MakeXYWH(wx - 6, 500, 12, FL - 500), P('#14181d'))
    c.drawRect(skia.Rect.MakeXYWH(0, FL, W, 10), P(GOLD))
    col, dk, li = '#f4ead6', '#bfae8c', '#fffaf0'
    # the long side runs along the back, the chaise comes forward on the left
    sofa(c, 30, 760, col, dk, back=210, seat=120, arm=64, n=4, light=li, leg='#c98f1f')
    ch = skia.Path(); ch.moveTo(30, BASE - 160); ch.lineTo(330, BASE - 160); ch.lineTo(390, BASE + 90); ch.lineTo(10, BASE + 90); ch.close()
    c.drawOval(skia.Rect.MakeXYWH(-10, BASE + 70, 430, 50), P('#000000', 70, blur=14))
    c.drawPath(ch, P(li)); c.drawPath(ch, P(dk, stroke=6)); rr(c, 10, BASE + 84, 380, 40, 14, P(col)); rr(c, 10, BASE + 84, 380, 40, 14, P(dk, stroke=5))
    for j, (cx, cy, cc, rot) in enumerate(((150, BASE - 250, GOLD, -10), (300, BASE - 240, '#25303d', 8), (470, BASE - 246, GOLD, -6), (640, BASE - 244, TEAL, 10))):
        c.save(); c.rotate(rot, cx, cy); rr(c, cx - 62, cy - 62, 124, 124, 24, P(cc)); rr(c, cx - 62, cy - 62, 124, 124, 24, P('#000000', 50, stroke=4)); c.restore()
    c.save(); c.rotate(-4, 200, BASE - 30); rr(c, 90, BASE - 60, 230, 120, 16, P(GOLD, 235)); rr(c, 90, BASE - 60, 230, 120, 16, P('#c98f1f', stroke=4))                  # a throw on the chaise
    for j in range(6): c.drawLine(110 + j * 38, BASE + 60, 110 + j * 38, BASE + 78, P('#c98f1f', stroke=5))
    c.restore()
    for sx, sy, r in ((80, 760, 24), (470, 700, 20), (760, 860, 26), (600, BASE + 30, 22), (380, 600, 18)): sparkle(c, sx, sy, r, 255, '#fff6d8')


SEAT = [(s_crate, 'tired'), (s_sag, 'ok'), (s_two, 'happy'), (s_leather, 'happy'), (s_corner, 'happy')]


def scene(c, i):
    fn, mood = SEAT[i]
    c.drawRect(skia.Rect.MakeWH(W, FL), grad(0, 0, 0, FL, WALL[i]))
    c.drawRect(skia.Rect.MakeXYWH(0, FL, W, H - FL), P(FLOOR[i]))
    if i == 0:
        for q in range(3): c.drawLine(0, FL + 50 + q * 60, W, FL + 50 + q * 60, P('#241d18', stroke=4))
    if i != 4: c.drawRect(skia.Rect.MakeXYWH(0, FL, W, 10), P('#000000', 50))
    fn(c)
    if i == 4: c.drawCircle(DX, 1000, 240, P(GOLD, 60, blur=80))
    doctor(c, DX, BASE + 24, .8, OUT[i], 0.5, la=10, ra=-150 if i == 4 else (60 if i in (2, 3) else -12), mood=mood)
    c.drawRect(skia.Rect.MakeLTRB(0, 1330, W, 1420), P('#0b1624'))
    c.drawRect(skia.Rect.MakeLTRB(0, 1420, W, H), grad(0, 1420, 0, H, ['#0b1624', '#0e3a48']))
    tp = skia.Paint(AntiAlias=True); tp.setShader(skia.GradientShader.MakeLinear(points=[skia.Point(0, 260), skia.Point(0, 640)], colors=[C('#000000', 130), C('#000000', 0)]))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 640), tp)
    hud(c, i, BANK[i], i + 1, y=1300); brand_bar(c)
    c.save(); c.translate(960, 190); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()
    pill(c, 330, 1612, NOTES[i], '#ffffff', INK, 34); swipe(c, 700, 1574)


def s1(c):
    scene(c, 0)
    text(c, 'Where Dr John Smith sits', W / 2, 342, fit('Where Dr John Smith sits', 84), GOLD, 900, 'c', shadow=.4)
    text(c, 'after a shift.', W / 2, 428, 84, GOLD, 900, 'c', shadow=.4)
    text(c, 'Every rank.', W / 2, 516, 80, '#ffffff', 900, 'c', shadow=.4)


def rank_slide(i):
    def f(c):
        scene(c, i)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4)
    return f


def slides():
    return [s1] + [rank_slide(i) for i in range(1, 5)] + [lambda c: cta2('Start on a crate.', 'Climb to ED Director.')(c, 2.8)]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
