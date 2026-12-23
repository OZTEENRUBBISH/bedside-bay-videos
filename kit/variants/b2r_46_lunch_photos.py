"""Broke to Rich photo set 46 — "Dr John Smith's lunch. Every rank. Which rank are you eating like?" A question put
to the viewer over five lunches seen from above (a flat-lay, like the gym-bag photo set): slide 1 all five numbered
with Comment 1 to 5, then one slide per rank with him beside it and the career card. Intern: cup noodles and a
vending-machine coffee. Resident: leftovers in a lunchbox. Registrar: a cafe sandwich and a latte. Consultant: sushi
on a board. ED Director: a set table and a steak. The lunches and the bank amounts after the $2,000 start are
illustrative. No real brands.
Usage: python3 b2r_46_lunch_photos.py <prefix> [sheet.jpg]"""
from common import *
from fullgame_02 import BANK, OUT

WALL = [['#4a4f57', '#1e2228'], ['#2f5f5a', '#12302c'], ['#7a4a3a', '#331a0f'], ['#2d3f7a', '#10183a'], ['#3a2a0d', '#140e04']]
SUBS = ['Cup noodles. Eaten standing.', 'Leftovers. Cold in the middle.', 'A cafe sandwich. Sitting down.', 'Sushi. Delivered to his desk.', 'A set table. A real steak.']
NOTES = ['Lunch break: 4 minutes.', 'Microwave line: 6 people.', 'He even got a chair.', 'Nobody paged him. Odd.']


def table(c, cols, r=40, edge=None):
    rr(c, -380, -290 + 14, 760, 580, r, P('#000000', 90, blur=20)); rr(c, -380, -290, 760, 580, r, grad(-380, -290, 380, 290, cols))
    if edge: rr(c, -366, -276, 732, 552, r - 10, P(edge, stroke=6))


def dish(c, x, y, r, rim='#ffffff', inner='#eef2f6'):
    c.drawCircle(x + 4, y + 10, r, P('#000000', 70, blur=10)); c.drawCircle(x, y, r, P(rim)); c.drawCircle(x, y, r * .78, P(inner))


def cutlery(c, x, y, kind, col='#c9d2da', rot=0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rr(c, -7, -10, 14, 150, 7, P(col))
    if kind == 'fork':
        for j in (-15, -5, 5, 15): rr(c, j - 3, -110, 6, 70, 3, P(col))
        rr(c, -18, -50, 36, 46, 12, P(col))
    else: 
        b = skia.Path(); b.moveTo(-9, -8); b.lineTo(-9, -120); b.quadTo(14, -100, 12, -8); b.close(); c.drawPath(b, P(col))
    c.restore()


def lunch(c, i):
    """The lunch for rank i seen from above, centred on (0, 0), within about 760 x 580."""
    if i == 0:
        table(c, ['#aab0b8', '#868d96'])
        for j in range(5): c.drawLine(-340 + j * 150, -250 + j * 30, -260 + j * 150, -230 + j * 30, P('#ffffff', 50, stroke=4))      # scratches
        c.drawCircle(-116, 0, 176, P('#000000', 70, blur=12)); c.drawCircle(-120, -10, 172, P('#e5484d')); c.drawCircle(-120, -10, 150, P('#ffffff')); c.drawCircle(-120, -10, 136, P('#f0c46a'))
        for j in range(9):      # noodles
            a = j * 40; c.drawArc(skia.Rect.MakeXYWH(-120 - 110 + (j % 3) * 22, -10 - 104 + (j % 4) * 18, 170 - (j % 2) * 40, 150 - (j % 3) * 30), a, 210, False, P('#fbe9b0', stroke=13))
        for x, y, col in ((-170, -50, '#3aa76d'), (-80, 40, '#e5484d'), (-110, -80, '#3aa76d'), (-60, -30, '#f08c2e')): rr(c, x, y, 20, 14, 5, P(col))
        lid = skia.Path(); lid.addArc(skia.Rect.MakeXYWH(-292, -182, 344, 344), 200, 150); lid.close(); c.drawPath(lid, P('#d5dde5')); c.drawPath(lid, P('#ffffff', 120, stroke=5))
        cutlery(c, 110, 120, 'fork', '#ffffff', 24, 1.25)
        c.drawCircle(244, -146, 92, P('#000000', 70, blur=10)); c.drawCircle(240, -152, 90, P('#f4f1e8')); c.drawCircle(240, -152, 72, P('#5a3a1c')); c.drawCircle(220, -170, 14, P('#ffffff', 60))
        c.save(); c.translate(236, 150); c.rotate(8); rr(c, -100, -74, 200, 150, 8, P('#ffe36e')); text(c, 'BACK IN', 0, -14, 36, INK, 900, 'c'); text(c, '4 MIN', 0, 36, 44, '#e5484d', 900, 'c'); c.restore()
    elif i == 1:
        table(c, ['#e9d9bd', '#cdb991'])
        rr(c, -330, -220 + 12, 430, 440, 50, P('#000000', 70, blur=14)); rr(c, -330, -220, 430, 440, 50, P('#3a8fd6')); rr(c, -306, -196, 382, 392, 34, P('#e8f1fb'))
        rr(c, -292, -182, 354, 180, 24, P('#ffffff'))      # rice
        for j in range(26): rr(c, -276 + (j * 53) % 310, -168 + (j * 37) % 140, 16, 8, 4, P('#dfe7ee'))
        rr(c, -292, 14, 170, 168, 24, P('#d9efe0'))      # greens
        for x, y in ((-250, 60), (-200, 50), (-230, 110), (-180, 120), (-255, 140)): c.drawCircle(x, y, 30, P('#3aa76d')); c.drawCircle(x - 8, y - 8, 12, P('#5cc48a'))
        rr(c, -108, 14, 170, 168, 24, P('#fbe9c8'))      # egg
        c.drawOval(skia.Rect.MakeXYWH(-92, 40, 138, 116), P('#ffffff')); c.drawCircle(-24, 98, 34, P('#f5b83d'))
        b = skia.Path(); b.moveTo(160, -210); b.cubicTo(330, -180, 350, 20, 210, 90); c.drawPath(b, P('#b98a1a', stroke=64)); c.drawPath(b, P('#ffd84a', stroke=54)); c.drawCircle(160, -210, 12, P('#5a3a1c')); c.drawCircle(210, 90, 10, P('#5a3a1c'))      # banana
        cutlery(c, 190, 250, 'fork', '#c9d2da', -70, 1.1)
        c.drawCircle(300, 190, 64, P('#000000', 60, blur=10)); c.drawCircle(296, 184, 62, P('#9fd3db')); c.drawCircle(296, 184, 34, P('#3a8fd6')); c.drawCircle(296, 184, 20, P('#2b6cb0'))
    elif i == 2:
        table(c, ['#2f6b4f', '#17402d'])
        rr(c, -340, -250, 680, 500, 30, P('#c98f52')); rr(c, -322, -232, 644, 464, 22, P('#b57c41'))      # tray
        dish(c, -130, 20, 190)
        for sx, rot in ((-1, -8), (1, 10)):
            c.save(); c.translate(-130 + sx * 62, 20 + sx * 10); c.rotate(rot)
            tpa = skia.Path(); tpa.moveTo(-70, 90); tpa.lineTo(70, 90); tpa.lineTo(0, -100); tpa.close()
            c.drawPath(tpa, P('#000000', 50, blur=6)); c.drawPath(tpa, P('#e9c46a')); c.drawPath(tpa, P('#b98348', stroke=9))
            c.drawLine(-52, 60, 52, 60, P('#3aa76d', stroke=12)); c.drawLine(-40, 34, 40, 34, P('#e5484d', stroke=10)); c.drawLine(-28, 8, 28, 8, P('#fbe9b0', stroke=10))
            c.restore()
        dish(c, 200, -110, 116, '#ffffff', '#f4f6f8'); c.drawCircle(200, -110, 82, P('#ffffff')); c.drawCircle(200, -110, 70, P('#b9773f'))
        h = skia.Path(); h.moveTo(200, -76); h.cubicTo(140, -120, 176, -160, 200, -128); h.cubicTo(224, -160, 260, -120, 200, -76); h.close(); c.drawPath(h, P('#fff4e0'))
        rr(c, 300, -124, 60, 28, 14, P('#ffffff'))
        c.drawCircle(210, 130, 70, P('#000000', 60, blur=8)); c.drawCircle(206, 124, 68, P('#c98a4a'))
        for x, y in ((180, 100), (226, 110), (196, 150), (236, 150), (206, 124)): c.drawCircle(x, y, 10, P('#4a2c14'))
        c.save(); c.translate(-10, 232); rr(c, -120, -6, 240, 26, 6, P('#ffffff')); text(c, 'TABLE 12', 0, 14, 20, '#5b7083', 900, 'c'); c.restore()
    elif i == 3:
        table(c, ['#6b4426', '#3a2413'])
        for j in range(6): c.drawLine(-360, -240 + j * 96, 360, -250 + j * 96, P('#000000', 30, stroke=4))
        rr(c, -330, -170 + 12, 500, 330, 24, P('#000000', 80, blur=14)); rr(c, -330, -170, 500, 330, 24, P('#262b33'))
        for j in range(6):      # rolls
            x = -270 + (j % 3) * 110; y = -110 + (j // 3) * 110
            c.drawCircle(x, y, 46, P('#111418')); c.drawCircle(x, y, 38, P('#ffffff')); c.drawCircle(x, y, 17, P('#f08c5a' if j % 2 == 0 else '#3aa76d')); c.drawCircle(x - 6, y - 6, 5, P('#ffffff', 150))
        for j in range(2):      # nigiri
            c.save(); c.translate(96, -100 + j * 110); c.rotate(-18); rr(c, -58, -28, 116, 56, 28, P('#ffffff')); rr(c, -62, -34, 124, 44, 22, P('#f08c5a'))
            for k in range(3): c.drawLine(-36 + k * 30, -30, -20 + k * 30, 6, P('#ffd0b0', stroke=5))
            c.restore()
        c.drawCircle(-280, 120, 24, P('#7fc77a')); c.drawOval(skia.Rect.MakeXYWH(-230, 96, 90, 46), P('#f5b8c4'))
        c.drawLine(-320, 236, 150, 196, P('#e9d9bd', stroke=12)); c.drawLine(-320, 262, 150, 226, P('#e9d9bd', stroke=12)); rr(c, 150, 190, 50, 44, 10, P('#c9d2da'))
        dish(c, 280, -150, 80, '#1c2530', '#3a2413')
        c.drawCircle(284, 90, 96, P('#000000', 70, blur=10)); c.drawCircle(280, 84, 94, P('#eef2f6')); c.drawCircle(280, 84, 76, P('#9cc46a')); c.drawCircle(262, 66, 14, P('#ffffff', 80))
    else:
        table(c, ['#ffffff', '#ece6d8'], 40, GOLD)
        c.drawCircle(-40, 10, 330, P(GOLD, 40, blur=60))
        c.drawCircle(-36, 22, 236, P('#000000', 60, blur=14)); c.drawCircle(-40, 10, 232, P('#ffffff')); c.drawCircle(-40, 10, 226, P(GOLD, stroke=10)); c.drawCircle(-40, 10, 176, P('#f7f4ec')); c.drawCircle(-40, 10, 176, P(GOLD, 160, stroke=3))
        st = skia.Path(); st.moveTo(-150, -30); st.cubicTo(-140, -120, 20, -130, 60, -50); st.cubicTo(90, 20, 30, 90, -50, 80); st.cubicTo(-120, 76, -160, 30, -150, -30); st.close()
        c.drawPath(st, P('#000000', 60, blur=8)); c.drawPath(st, P('#7a3b1e')); c.drawPath(st, P('#5a2a12', stroke=8))
        for j in range(4): c.drawLine(-110 + j * 44, -70 + j * 4, -70 + j * 44, 50 + j * 4, P('#3a1a0a', stroke=8))
        c.drawCircle(-50, -24, 26, P('#f5d98a'))      # butter
        for j in range(4): c.drawLine(40 + j * 16, 60, 110 + j * 16, -60, P('#3aa76d', stroke=12))
        sw = skia.Path(); sw.moveTo(-170, 90); sw.quadTo(-80, 170, 50, 130); c.drawPath(sw, P('#8a2a2a', stroke=16))
        cutlery(c, -322, 80, 'fork', GOLD, 0, 1.5); cutlery(c, 240, 80, 'knife', GOLD, 0, 1.5)
        c.drawCircle(290, -190, 70, P('#000000', 50, blur=10)); c.drawCircle(286, -196, 68, P('#dff1f4')); c.drawCircle(286, -196, 68, P('#ffffff', stroke=6)); c.drawCircle(286, -196, 46, P('#bfe6ec')); c.drawCircle(270, -212, 12, P('#ffffff', 200))
        c.save(); c.translate(250, 230); c.rotate(-6); rr(c, -100, -36, 200, 72, 8, P('#ffffff')); rr(c, -100, -36, 200, 72, 8, P(GOLD, stroke=5)); text(c, 'Dr Smith', 0, 14, 38, INK, 900, 'c'); c.restore()
        for x, y, r in ((-300, -210, 30), (340, 20, 22), (-200, 250, 20)): sparkle(c, x, y, r, 255, GOLD)


def room(c, i):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, WALL[i]))
    c.drawCircle(430, 880, 520, P('#ffe9b8', 30, blur=120))
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 90))


def s1(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#0f3d4a', '#06181f'])); c.drawCircle(540, 950, 620, P('#ffe9b8', 34, blur=140)); brand_bar(c)
    title2(c, 'Dr John Smith’s lunch.', 'Every rank.', 356, size=104, sub_size=96)
    text(c, 'Which rank are you eating like?', 540, 560, 58, '#ffffff', 900, 'c', shadow=.35)
    spots = [(200, 790, .4), (540, 790, .4), (880, 790, .4), (330, 1130, .5), (780, 1130, .5)]
    for i, (x, y, s) in enumerate(spots):
        c.save(); c.translate(x, y); c.scale(s, s); lunch(c, i); c.restore()
        bx = x - 380 * s + 20; c.drawCircle(bx, y - 290 * s + 16, 38, P(GOLD)); text(c, str(i + 1), bx, y - 290 * s + 32, 46, INK, 900, 'c')
    doctor(c, 900, 1560, .42, 'intern', 1.0, mood='tired')
    rr(c, 60, 1400 + 8, 600, 104, 52, P('#000000', 90, blur=14)); rr(c, 60, 1400, 600, 104, 52, P('#ffffff')); text(c, 'Comment 1 to 5', 360, 1470, 56, INK, 900, 'c')
    swipe(c, 700, 1560)


def rank_slide(i):
    def f(c):
        room(c, i); brand_bar(c)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4, sub_size=70)
        c.save(); c.translate(960, 190); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()
        c.save(); c.translate(400, 880); c.scale(.92, .92); lunch(c, i); c.restore()
        doctor(c, 930, 1236, .62, OUT[i], 1.0, la=10, ra=-150 if i == 4 else -12, mood='tired' if i == 0 else 'happy')
        hud(c, i, BANK[i], i + 1)
        if i < 4:
            pill(c, 340, 1554, NOTES[i], '#ffffff', INK, 34); swipe(c, 700, 1516)
        else:
            rr(c, 60, 1516 + 8, 860, 104, 52, P('#000000', 80, blur=16)); rr(c, 60, 1516, 860, 104, 52, P(TEAL))
            text(c, 'Play free at bedsidebay.com', 490, 1586, 52, '#ffffff', 900, 'c')
    return f


def slides():
    return [s1] + [rank_slide(i) for i in range(5)]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
