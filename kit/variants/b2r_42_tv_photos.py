"""Broke to Rich photo set 42 — "Dr John Smith's TV. Every rank. Which one are you watching on?" A question put to the
viewer over five screens: slide 1 all five numbered with Comment 1 to 5, then one slide per rank with him beside the
screen and the career card. Intern: his phone propped on a noodle cup. Resident: a box TV found on the curb. Registrar:
a flat screen bought on sale. Consultant: wall mounted with surround sound. ED Director: a cinema in his house.
The TVs and the bank amounts after the $2,000 start are illustrative. No real brands.
Usage: python3 b2r_42_tv_photos.py <prefix> [sheet.jpg]"""
from common import *
from fullgame_02 import BANK, OUT

WALL = [['#4a4640', '#26231f'], ['#5a6b4a', '#2a3322'], ['#3a5f8f', '#16283f'], ['#5a3a6b', '#22142b'], ['#2a0d12', '#12060a']]
SUBS = ['His phone. On a noodle cup.', 'A box TV. Found on the curb.', 'A flat screen. Bought on sale.', 'Wall mounted. Surround sound.', 'A cinema. In his house.']
NOTES = ['6 inches. Cracked.', '2 channels. One is static.', 'It has a remote now.', 'The neighbours can hear it.']


def show(c, x, y, w, h, static=False):
    """What is on: a hospital drama (a teal pulse line on a dark screen)."""
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), grad(x, y, x + w, y + h, ['#0d3540', '#0a1a2c']))
    if static:
        import random; r = random.Random(4)
        for _ in range(260): c.drawRect(skia.Rect.MakeXYWH(x + r.random() * w, y + r.random() * h, 14, 5), P('#ffffff', 40 + r.random() * 110))
    pts = [(0, 0), (.3, 0), (.37, -.28), (.45, .3), (.52, -.12), (.58, 0), (1, 0)]; p = skia.Path()
    for i, (px, py) in enumerate(pts): (p.lineTo if i else p.moveTo)(x + w * px, y + h * .55 + h * py)
    c.drawPath(p, P(TEAL, stroke=max(4, h * .035)))
    c.restore()


def tv(c, i):
    """The screen for rank i, centred on (0, 0), within about 760 x 560."""
    if i == 0:
        c.save(); c.translate(120, 0)
        cup = skia.Path(); cup.moveTo(-40, -40); cup.lineTo(200, -40); cup.lineTo(170, 220); cup.lineTo(-10, 220); cup.close()
        c.drawOval(skia.Rect.MakeXYWH(-380, 196, 560, 50), P('#000000', 80, blur=14)); c.drawPath(cup, P('#f4f1e8')); c.drawRect(skia.Rect.MakeXYWH(-34, 30, 228, 70), P('#e5484d'))
        text(c, 'NOODLES', 80, 80, 36, '#ffffff', 900, 'c'); rr(c, -52, -62, 264, 30, 12, P('#d9d3c4')); c.restore()
        c.save(); c.translate(-90, 110); c.rotate(-14); rr(c, -170, -100, 340, 200, 22, P('#15181d')); show(c, -150, -84, 300, 168)
        cr = skia.Path(); cr.moveTo(150, -84); cr.lineTo(60, -20); cr.lineTo(96, 10); cr.lineTo(20, 84); c.drawPath(cr, P('#ffffff', 220, stroke=4)); c.drawLine(60, -20, 10, -50, P('#ffffff', 200, stroke=3)); c.restore()
    elif i == 1:
        c.drawLine(-40, -250, -170, -400, P('#b9c2ca', stroke=8)); c.drawLine(40, -250, 170, -400, P('#b9c2ca', stroke=8))
        rr(c, -300, -250 + 14, 600, 480, 50, P('#000000', 80, blur=18)); rr(c, -300, -250, 600, 480, 50, grad(0, -250, 0, 230, ['#9a6a3c', '#6b4424']))
        rr(c, -264, -214, 410, 400, 60, P('#1b1b1f')); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-250, -200, 382, 372), 50, 50), True); show(c, -250, -200, 382, 372, True); c.restore()
        c.drawCircle(220, -130, 44, P('#2a2a2e')); c.drawLine(220, -130, 240, -160, P('#e9edf1', stroke=8)); c.drawCircle(220, -10, 44, P('#2a2a2e')); c.drawLine(220, -10, 190, -30, P('#e9edf1', stroke=8))
        for j in range(5): c.drawLine(176, 70 + j * 22, 264, 70 + j * 22, P('#3a2512', stroke=6))
        rr(c, -240, 230, 40, 50, 8, P('#4a2f18')); rr(c, 200, 230, 40, 50, 8, P('#4a2f18'))
    elif i == 2:
        rr(c, -340, -210 + 14, 680, 400, 16, P('#000000', 80, blur=18)); rr(c, -340, -210, 680, 400, 16, P('#15181d')); show(c, -322, -192, 644, 364)
        rr(c, -30, 190, 60, 60, 4, P('#2a2f37')); rr(c, -170, 244, 340, 22, 11, P('#2a2f37'))
        c.save(); c.translate(-250, 150); c.rotate(-8); rr(c, 0, 0, 250, 88, 10, P('#e5484d')); text(c, 'ON SALE', 125, 60, 46, '#ffffff', 900, 'c'); c.restore()
        c.save(); c.translate(330, 250); c.rotate(20); rr(c, -26, -80, 52, 160, 16, P('#2a2f37')); c.drawCircle(0, -50, 10, P('#e5484d'))
        for j in range(3): c.drawCircle(0, -14 + j * 30, 8, P('#9aa7b3'))
        c.restore()
    elif i == 3:
        rr(c, -380, -250 + 16, 760, 440, 14, P('#000000', 90, blur=22)); rr(c, -380, -250, 760, 440, 14, P('#0d0f13')); show(c, -368, -238, 736, 416)
        rr(c, -300, 220, 600, 46, 23, P('#1b1f26'))
        for j in range(9): c.drawCircle(-240 + j * 60, 243, 9, P('#4a5562'))
        for sx in (-1, 1):
            for j in range(3): c.drawArc(skia.Rect.MakeXYWH(sx * 330 - 40 - j * 26, 200 - j * 26, 80 + j * 52, 80 + j * 52), -40 if sx > 0 else 140, 80, False, P('#ffffff', 200 - j * 50, stroke=8))
    else:
        rr(c, -390, -280, 780, 470, 8, P('#f6f1e4')); show(c, -374, -264, 748, 438)
        for sx in (-1, 1):      # curtains
            c.save(); c.scale(sx, 1)
            for j in range(4): rr(c, 392 + j * 30, -330, 34, 590, 14, grad(392 + j * 30, 0, 426 + j * 30, 0, ['#a81f2e', '#6b0f1a']))
            c.restore()
        rr(c, -520, -350, 1040, 50, 10, P(GOLD))
        for j in range(5):      # seats
            x = -360 + j * 180; rr(c, x - 70, 250, 140, 150, 34, grad(0, 250, 0, 400, ['#8a1826', '#4a0b13'])); rr(c, x - 84, 330, 28, 80, 12, P('#3a0810')); rr(c, x + 56, 330, 28, 80, 12, P('#3a0810'))
        c.drawCircle(0, -40, 420, P(GOLD, 40, blur=90))


def room(c, i):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, WALL[i]))
    c.drawCircle(430, 880, 520, P('#4fd1c1', 40, blur=120))        # the glow of the screen
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 90))


def s1(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#16283f', '#0a1220'])); c.drawCircle(540, 950, 620, P('#4fd1c1', 40, blur=140)); brand_bar(c)
    title2(c, 'Dr John Smith’s TV.', 'Every rank.', 356, size=104, sub_size=96)
    text(c, 'Which one are you watching on?', 540, 560, 54, '#ffffff', 900, 'c', shadow=.35)
    spots = [(200, 760, .3), (540, 760, .34), (880, 760, .34), (330, 1110, .42), (780, 1110, .34)]
    for i, (x, y, s) in enumerate(spots):
        rr(c, x - 160 if i < 3 else x - 210, y - 150, 320 if i < 3 else 420, 300, 30, P('#ffffff', 22))
        c.save(); c.translate(x, y + (10 if i == 1 else 0)); c.scale(s, s); tv(c, i); c.restore()
        bx = x - (130 if i < 3 else 180); c.drawCircle(bx, y - 120, 36, P(GOLD)); text(c, str(i + 1), bx, y - 104, 44, INK, 900, 'c')
    doctor(c, 900, 1500, .42, 'intern', 1.0, mood='tired')
    rr(c, 60, 1400 + 8, 600, 104, 52, P('#000000', 90, blur=14)); rr(c, 60, 1400, 600, 104, 52, P('#ffffff')); text(c, 'Comment 1 to 5', 360, 1470, 56, INK, 900, 'c')
    swipe(c, 700, 1540)


def rank_slide(i):
    def f(c):
        room(c, i); brand_bar(c)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4, sub_size=70)
        c.save(); c.translate(960, 190); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()
        doctor(c, 930, 1236, .7, OUT[i], 1.0, la=10, ra=-150 if i == 4 else -12, mood='tired' if i == 0 else 'happy')
        s = (.95, .9, .92, .88, .78)[i]
        c.save(); c.translate((400, 390, 400, 410, 440)[i], (880, 900, 850, 860, 840)[i]); c.scale(s, s); tv(c, i); c.restore()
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
