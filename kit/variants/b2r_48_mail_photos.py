"""Broke to Rich photo set 48 — "Dr John Smith's mail. Every rank. Which pile would you open first?" A question put
to the viewer over five doormats seen from above with that rank's mail on them (a new setting: the hallway floor):
slide 1 all five numbered with Comment 1 to 5, then one slide per rank with him beside it and the career card.
Intern: a final notice, rent due and a pizza flyer. Resident: his first payslip and a bill stamped PAID.
Registrar: a parcel, a postcard and a magazine. Consultant: an invitation and a thank-you card.
ED Director: a gold-sealed letter and a small gift box. The mail and the bank amounts after the $2,000 start are
illustrative. No real brands.
Usage: python3 b2r_48_mail_photos.py <prefix> [sheet.jpg]"""
from common import *
from fullgame_02 import BANK, OUT

FLOOR = [['#6b6f76', '#3a3d43'], ['#b08a5a', '#7a5a34'], ['#8a5a3a', '#4f2f1a'], ['#5a4634', '#2b2018'], ['#2a2a30', '#0f0f14']]
MAT = [('#8d8f86', '#6f7168', 'hi.', '#55574f'), ('#b9773f', '#9a5f2c', 'HOME', '#5a3414'), ('#3f7a5a', '#2c5c42', 'WELCOME', '#e9f5ee'),
       ('#2d3f7a', '#1c2a5a', 'WELCOME', '#f4e6c2'), ('#17171c', '#0b0b0f', 'J.S.', GOLD)]
SUBS = ['Final notice. Rent due. A flyer.', 'His first real payslip.', 'A parcel he forgot ordering.', 'Invitations. A thank-you card.', 'Gold seal. Hand delivered.']
NOTES = ['Opened: none of them.', 'He framed the payslip.', 'It was socks.', 'RSVP: on call.']
RED = '#e5484d'


def mat(c, i):
    a, b, word, wc = MAT[i]
    rr(c, -380, -290 + 14, 760, 580, 36, P('#000000', 110, blur=22)); rr(c, -380, -290, 760, 580, 36, grad(-380, -290, 380, 290, [a, b]))
    for j in range(18):      # bristle rows
        c.drawLine(-350, -262 + j * 31, 350, -262 + j * 31, P('#000000', 22, stroke=5))
    rr(c, -352, -262, 704, 524, 22, P(wc, 150 if i < 4 else 255, stroke=6 if i < 4 else 8))
    text(c, word, 0, 250, fit(word, 92, 600), wc, 900, 'c', a=235)
    if i == 0:      # worn patches
        for x, y, r in ((-250, 150, 70), (240, -180, 60)): c.drawCircle(x, y, r, P('#a3a59c', 120, blur=16))


def env(c, x, y, w, h, rot, col='#ffffff', flap='#e6ebf0', lab=None, lab_col=INK, stamp=None, seal=None, window=False, edge=None):
    """An envelope seen from the front, centred on (x, y)."""
    c.save(); c.translate(x, y); c.rotate(rot)
    rr(c, -w / 2 + 6, -h / 2 + 12, w, h, 12, P('#000000', 90, blur=12)); rr(c, -w / 2, -h / 2, w, h, 12, P(col))
    f = skia.Path(); f.moveTo(-w / 2 + 6, -h / 2 + 4); f.lineTo(0, h * .12); f.lineTo(w / 2 - 6, -h / 2 + 4); c.drawPath(f, P(flap, stroke=6))
    if edge: rr(c, -w / 2 + 5, -h / 2 + 5, w - 10, h - 10, 9, P(edge, stroke=6))
    if window: rr(c, -w * .36, h * .08, w * .42, h * .26, 8, P('#cfe6f2')); c.drawLine(-w * .32, h * .17, -w * .02, h * .17, P('#7b8a97', stroke=5)); c.drawLine(-w * .32, h * .26, -w * .1, h * .26, P('#7b8a97', stroke=5))
    if stamp: rr(c, w / 2 - 78, -h / 2 + 18, 56, 66, 6, P(stamp)); rr(c, w / 2 - 70, -h / 2 + 26, 40, 50, 4, P('#ffffff', 90))
    if lab: text(c, lab, 0 if not window else w * .2, h * .36 if not window else h * .28, fit(lab, 44, (w - 50) if not window else w * .5), lab_col, 900, 'c')
    if seal: c.drawCircle(0, h * .1, 40, P('#000000', 70, blur=6)); c.drawCircle(0, h * .08, 38, P(seal)); c.drawCircle(0, h * .08, 26, P('#ffffff', 60, stroke=4)); sparkle(c, 0, h * .08, 18, 255, '#fff4cf')
    c.restore()


def mail(c, i):
    """The doormat and the mail for rank i seen from above, centred on (0, 0), within about 760 x 580."""
    mat(c, i); c.save(); c.translate(0, -40); c.scale(.9, .9); _items(c, i); c.restore()


def _items(c, i):
    if i == 0:
        env(c, -175, -150, 380, 240, -10, '#ffffff', '#d5dde5', 'FINAL NOTICE', RED, window=False, edge=RED)
        env(c, 185, -40, 340, 220, 9, '#fff3f3', '#f1c9c9', 'RENT DUE', RED, stamp='#9fb2c2')
        c.save(); c.translate(-180, 120); c.rotate(-5); rr(c, -150, -86 + 10, 300, 172, 10, P('#000000', 80, blur=10)); rr(c, -150, -86, 300, 172, 10, P('#ffd84a'))
        c.drawCircle(-86, 0, 56, P('#e9a23b')); c.drawCircle(-86, 0, 46, P('#f6d37a'))
        for px, py in ((-100, -14), (-70, 10), (-96, 22), (-66, -22)): c.drawCircle(px, py, 9, P(RED))
        text(c, '2 FOR 1', 50, -4, 48, RED, 900, 'c'); text(c, 'PIZZA', 50, 44, 40, INK, 900, 'c'); c.restore()
    elif i == 1:
        env(c, -160, -110, 430, 264, -7, '#ffffff', '#d5dde5', 'PAYSLIP', TEAL_D, window=True, stamp=TEAL)
        env(c, 210, 60, 310, 200, 10, '#f4f6f8', '#d5dde5', 'ELECTRIC', '#5b7083', stamp='#f5b83d')
        c.save(); c.translate(210, 40); c.rotate(-14); rr(c, -90, -32, 180, 64, 10, P('#3aa76d', stroke=8)); text(c, 'PAID', 0, 19, 50, '#3aa76d', 900, 'c'); c.restore()
        c.save(); c.translate(-200, 150); c.rotate(6); rr(c, -120, -70 + 8, 240, 140, 8, P('#000000', 70, blur=8)); rr(c, -120, -70, 240, 140, 8, P('#ff7a59'))
        text(c, 'NOODLE BAR', 0, -10, 32, '#ffffff', 900, 'c'); text(c, 'menu', 0, 34, 34, '#ffe3d9', 800, 'c'); c.restore()
    elif i == 2:
        c.save(); c.translate(-120, -60); c.rotate(-6)      # parcel
        rr(c, -200, -150 + 14, 400, 300, 14, P('#000000', 100, blur=14)); rr(c, -200, -150, 400, 300, 14, P('#c9975a')); rr(c, -200, -26, 400, 52, 0, P('#e3c48f')); rr(c, -26, -150, 52, 300, 0, P('#e3c48f'))
        rr(c, 40, 50, 140, 80, 6, P('#ffffff')); c.drawLine(56, 76, 160, 76, P('#7b8a97', stroke=5)); c.drawLine(56, 102, 130, 102, P('#7b8a97', stroke=5)); c.restore()
        c.save(); c.translate(210, -130); c.rotate(11); rr(c, -130, -90 + 8, 260, 180, 8, P('#000000', 80, blur=8)); rr(c, -130, -90, 260, 180, 8, P('#ffffff')); rr(c, -118, -78, 236, 156, 4, grad(0, -78, 0, 78, ['#7fd0f2', '#ffe9b8']))
        c.drawCircle(60, -20, 30, P('#ffd84a')); pth = skia.Path(); pth.moveTo(-118, 78); pth.lineTo(-40, -10); pth.lineTo(20, 50); pth.lineTo(60, 20); pth.lineTo(118, 78); pth.close(); c.drawPath(pth, P('#3aa76d')); c.restore()
        c.save(); c.translate(180, 130); c.rotate(-8); rr(c, -140, -100 + 8, 280, 200, 8, P('#000000', 80, blur=8)); rr(c, -140, -100, 280, 200, 8, P('#2b6cb0')); text(c, 'MEDICINE', 0, -40, 40, '#ffffff', 900, 'c'); text(c, 'MONTHLY', 0, 4, 34, '#bcd7f5', 800, 'c'); rr(c, -100, 30, 200, 50, 6, P('#ffffff', 60)); c.restore()
    elif i == 3:
        env(c, -140, -90, 440, 280, -8, '#fbf5e6', '#e6d9b8', 'YOU’RE INVITED', '#2d3f7a', edge='#2d3f7a', seal='#2d3f7a')
        c.save(); c.translate(180, -80); c.rotate(10); rr(c, -130, -96 + 8, 260, 192, 10, P('#000000', 80, blur=8)); rr(c, -130, -96, 260, 192, 10, P('#ffffff')); rr(c, -130, -96, 260, 192, 10, P(TEAL, stroke=6))
        h = skia.Path(); h.moveTo(0, 0); h.cubicTo(-70, -50, -30, -96, 0, -58); h.cubicTo(30, -96, 70, -50, 0, 0); h.close(); c.save(); c.translate(0, -8); c.drawPath(h, P(RED)); c.restore()
        text(c, 'THANK YOU', 0, 52, 38, INK, 900, 'c'); text(c, 'Dr Smith', 0, 84, 28, '#5b7083', 800, 'c'); c.restore()
        env(c, 60, 140, 400, 200, 4, '#ffffff', '#d5dde5', 'CONFERENCE PASS', '#2d3f7a', stamp='#2d3f7a')
    else:
        c.drawCircle(0, -20, 330, P(GOLD, 40, blur=70))
        env(c, -110, -80, 500, 310, -6, '#1c1c22', '#3a3a44', 'Dr John Smith', GOLD, edge=GOLD, seal=GOLD)
        c.save(); c.translate(230, 110); c.rotate(8)      # gift box
        rr(c, -110, -100 + 12, 220, 200, 14, P('#000000', 110, blur=12)); rr(c, -110, -100, 220, 200, 14, P('#f7f4ec')); rr(c, -16, -100, 32, 200, 0, P(GOLD)); rr(c, -110, -16, 220, 32, 0, P(GOLD))
        for sx in (-1, 1): c.drawOval(skia.Rect.MakeXYWH(-4 + sx * 34 - 30, -44, 60, 40), P('#ffd774')); c.drawOval(skia.Rect.MakeXYWH(-4 + sx * 34 - 16, -36, 32, 24), P('#f7f4ec'))
        c.drawCircle(0, -22, 14, P(GOLD)); c.restore()
        env(c, -220, 160, 300, 170, 7, '#f7f4ec', '#d9cfae', 'ED DIRECTOR', '#8a6a1f', edge=GOLD)
        for x, y, r in ((-320, -230, 30), (330, -200, 24), (60, 250, 20)): sparkle(c, x, y, r, 255, GOLD)


def floor(c, i):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, FLOOR[i]))
    for k in range(9):      # floorboards
        c.drawLine(k * 135, 0, k * 135, H, P('#000000', 40, stroke=4, cap=False))
        for j in range(5): c.drawLine(k * 135, ((k * 311 + j * 430) % 1920), k * 135 + 135, ((k * 311 + j * 430) % 1920), P('#000000', 34, stroke=4, cap=False))
    c.drawCircle(430, 880, 560, P('#ffe9b8', 34, blur=130))
    for j in range(16):      # soft shade behind the headline and under the career card
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 700 - j * 40), P('#000000', 9)); c.drawRect(skia.Rect.MakeLTRB(0, 1150 + j * 16, W, H), P('#000000', 9))


def s1(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#4a2f1a', '#160c05']))
    for k in range(9): c.drawLine(k * 135, 0, k * 135, H, P('#000000', 40, stroke=4, cap=False))
    c.drawCircle(540, 950, 620, P('#ffe9b8', 34, blur=140)); brand_bar(c)
    title2(c, 'Dr John Smith’s mail.', 'Every rank.', 356, size=104, sub_size=96)
    text(c, 'Which pile would you open first?', 540, 560, 58, '#ffffff', 900, 'c', shadow=.35)
    spots = [(200, 790, .4), (540, 790, .4), (880, 790, .4), (330, 1130, .5), (780, 1130, .5)]
    for i, (x, y, s) in enumerate(spots):
        c.save(); c.translate(x, y); c.scale(s, s); mail(c, i); c.restore()
        bx = x - 380 * s + 20; c.drawCircle(bx, y - 290 * s + 16, 38, P(GOLD)); text(c, str(i + 1), bx, y - 290 * s + 32, 46, INK, 900, 'c')
    doctor(c, 900, 1560, .42, 'intern', 1.0, mood='tired')
    rr(c, 60, 1400 + 8, 600, 104, 52, P('#000000', 90, blur=14)); rr(c, 60, 1400, 600, 104, 52, P('#ffffff')); text(c, 'Comment 1 to 5', 360, 1470, 56, INK, 900, 'c')
    swipe(c, 700, 1560)


def rank_slide(i):
    def f(c):
        floor(c, i); brand_bar(c)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4, sub_size=70)
        c.save(); c.translate(960, 190); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()
        c.save(); c.translate(400, 890); c.scale(.92, .92); mail(c, i); c.restore()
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
