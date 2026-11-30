"""Broke to Rich photo set 23 — "Dr John Smith's front door. Every rank." One front door per rank with Dr John Smith
standing beside it, upgrading every promotion. Intern: apartment 4B, peeling paint, three locks and a RENT DUE notice
under a bare bulb. Resident: a shared apartment, four names on the buzzer and a chore note. Registrar: his own place,
a blue door in a brick wall with SMITH on the mailbox. Consultant: a green door with a brass knocker, lanterns and
clipped trees. ED Director: the mansion's double doors, marble columns, gold handles and a red carpet. Then the
Play free card. No real brands. Bank amounts after the $2,000 start and every prop are illustrative.
Usage: python3 b2r_23_door_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from fullgame_02 import OUT, BANK
from b2r_20_bag_photos import _poly, tape, hand, header, TOPH

FLOOR = 1150          # floor line; the scene runs from TOPH down to the career card
DX, DW, DT = 390, 320, 610   # door centre x, width, top
BRASS, BRASS_L = '#c9973a', '#f0cf7a'


def wall(c, cols, floor_cols, base=None, base_h=34):
    c.drawRect(skia.Rect.MakeLTRB(0, TOPH, W, FLOOR), grad(0, TOPH, 0, FLOOR, cols))
    c.drawRect(skia.Rect.MakeLTRB(0, FLOOR, W, 1270), grad(0, FLOOR, 0, 1270, floor_cols))
    if base: c.drawRect(skia.Rect.MakeLTRB(0, FLOOR - base_h, W, FLOOR), P(base))


def door(c, col, line, frame, panels=(), x=None, w=DW, y=DT, fw=22):
    """Door leaf with a frame; panels are (x, y, w, h) as fractions of the leaf."""
    x = DX - w / 2 if x is None else x; h = FLOOR - y
    c.drawRect(skia.Rect.MakeXYWH(x - fw + 8, y - fw + 10, w + 2 * fw, h + fw), P('#000000', 70, blur=14))
    c.drawRect(skia.Rect.MakeXYWH(x - fw, y - fw, w + 2 * fw, h + fw), P(frame))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(col))
    for px, py, pw, ph in panels:
        r = skia.Rect.MakeXYWH(x + px * w, y + py * h, pw * w, ph * h)
        c.drawRect(r, P('#ffffff', 22)); c.drawRect(r, P(line, stroke=6, cap=False))
    return x, y, w, h


def glow(c, x, y, r, col='#ffe9a8', a=110):
    c.drawCircle(x, y, r, P(col, a, blur=r * .5))


def plant(c, x, pot, leaf, s=1.0, ball=False):
    c.save(); c.translate(x, FLOOR + 30); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-70, -10, 140, 26), P('#000000', 70, blur=8))
    c.drawPath(_poly([(-52, -110), (52, -110), (40, 0), (-40, 0)]), P(pot)); rr(c, -60, -124, 120, 26, 8, P(pot)); c.drawRect(skia.Rect.MakeXYWH(-60, -100, 120, 5), P('#000000', 40))
    if ball:
        c.drawRect(skia.Rect.MakeXYWH(-7, -210, 14, 96), P('#6b4a2f'))
        c.drawCircle(0, -270, 84, P(leaf)); c.drawCircle(-26, -296, 34, P('#ffffff', 26)); c.drawCircle(0, -270, 84, P('#000000', 30, stroke=4))
    else:
        for ang, ln in ((-50, 150), (-22, 190), (4, 210), (28, 180), (54, 140)):
            c.save(); c.translate(0, -118); c.rotate(ang)
            lf = skia.Path(); lf.moveTo(0, 0); lf.quadTo(-34, -ln * .55, 0, -ln); lf.quadTo(34, -ln * .55, 0, 0); c.drawPath(lf, P(leaf)); c.drawLine(0, -8, 0, -ln + 14, P('#000000', 40, stroke=3)); c.restore()
    c.restore()


def mat(c, x, w, col, label=None, fg='#ffffff'):
    c.drawPath(_poly([(x - w / 2 + 20, FLOOR + 22), (x + w / 2 - 20, FLOOR + 22), (x + w / 2 + 14, FLOOR + 84), (x - w / 2 - 14, FLOOR + 84)]), P(col))
    if label: text(c, label, x, FLOOR + 70, 36, fg, 900, 'c')


def knob(c, x, y, col=BRASS, r=17):
    c.drawCircle(x + 3, y + 5, r, P('#000000', 80, blur=5)); c.drawCircle(x, y, r, P(col)); c.drawCircle(x - r * .3, y - r * .3, r * .35, P('#ffffff', 150))


def lantern(c, x, y, s=1.0):
    glow(c, x, y + 30 * s, 110 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -8, -70, 16, 34, 4, P('#1c2530')); c.drawPath(_poly([(-40, -36), (40, -36), (26, -62), (-26, -62)]), P('#1c2530'))
    rr(c, -32, -36, 64, 96, 6, P('#ffe9a8')); rr(c, -32, -36, 64, 96, 6, P('#1c2530', stroke=7)); c.drawLine(0, -36, 0, 60, P('#1c2530', stroke=5))
    rr(c, -40, 58, 80, 14, 4, P('#1c2530')); c.restore()


# ---------------------------------------------------------------- the five doors
def d_intern(c):
    wall(c, ['#7f8672', '#6c7361'], ['#40382f', '#2e2822'], '#4f5646', 190)
    c.drawLine(0, FLOOR - 190, W, FLOOR - 190, P('#3e4437', stroke=6, cap=False))
    for sx, sy, sw, sh_ in ((620, 640, 190, 120), (30, 880, 150, 90), (800, 560, 220, 80)): c.drawOval(skia.Rect.MakeXYWH(sx, sy, sw, sh_), P('#000000', 34, blur=22))
    c.drawPath(_poly([(690, TOPH), (676, 560), (702, 610), (684, 690), (706, 742)], False), P('#3e4437', stroke=5))        # crack
    c.drawPath(_poly([(684, 690), (650, 716)], False), P('#3e4437', stroke=4))
    c.drawLine(110, TOPH, 110, 584, P('#1c1c1c', stroke=6)); rr(c, 96, 578, 28, 30, 6, P('#3a3a3a'))                     # bare bulb
    glow(c, 110, 640, 150, '#ffe9a8', 120); c.drawCircle(110, 634, 30, P('#fff3c4')); c.drawCircle(110, 634, 30, P('#e8c65a', stroke=4))
    x, y, w, h = door(c, '#7b5a40', '#5e432e', '#5a4a3a', [(.12, .07, .76, .36), (.12, .52, .76, .40)])
    for px, py, pw, ph, col in ((.10, .30, .22, .13, '#a98862'), (.60, .08, .26, .10, '#a98862'), (.52, .62, .34, .16, '#b7a183'), (.14, .80, .20, .09, '#a98862')):   # peeling paint
        c.drawOval(skia.Rect.MakeXYWH(x + px * w, y + py * h, pw * w, ph * h), P(col))
        c.drawOval(skia.Rect.MakeXYWH(x + (px + .03) * w, y + (py + .03) * h, pw * w * .5, ph * h * .5), P('#cdbb9e'))
    c.save(); c.rotate(13, x + w / 2, y + 74); rr(c, x + w / 2 - 52, y + 44, 104, 62, 8, P('#2a2a2a')); text(c, '4B', x + w / 2, y + 92, 48, '#d9c48a', 900, 'c')
    c.drawCircle(x + w / 2 - 40, y + 54, 5, P('#8a8a8a')); c.restore()
    c.drawCircle(x + w / 2, y + 150, 13, P('#2a2a2a')); c.drawCircle(x + w / 2, y + 150, 6, P('#9fb2c2'))                # peephole
    for i in range(3):                                                                                                  # three locks
        ly = y + 250 + i * 54; rr(c, x + w - 66, ly - 18, 46, 36, 8, P('#aeb6bd')); c.drawCircle(x + w - 43, ly, 9, P('#5b6672'))
    knob(c, x + w - 44, y + 430, '#9a8f7c')
    c.save(); c.rotate(-5, x + 110, y + 300)                                                                           # the notice
    rr(c, x + 30, y + 216, 176, 190, 4, P('#000000', 70, blur=8)); rr(c, x + 26, y + 208, 176, 190, 4, P('#ff9db0'))
    text(c, 'RENT', x + 114, y + 268, 50, '#8c1d2f', 900, 'c'); text(c, 'DUE', x + 114, y + 320, 58, '#8c1d2f', 900, 'c')
    hand(c, '2nd notice', x + 114, y + 366, 28, '#8c1d2f'); rr(c, x + 84, y + 196, 60, 26, 3, P('#e8e0c8', 230)); c.restore()
    c.drawPath(_poly([(x + 34, FLOOR + 24), (x + w - 50, FLOOR + 18), (x + w - 22, FLOOR + 78), (x + 8, FLOOR + 84)]), P('#a98862'))   # cardboard mat
    c.drawLine(x + 60, FLOOR + 50, x + w - 70, FLOOR + 46, P('#8a6c4a', stroke=4))
    c.save(); c.rotate(-16, 110, FLOOR + 50); rr(c, 50, FLOOR + 14, 130, 80, 4, P('#f3e7c9')); rr(c, 60, FLOOR + 24, 110, 22, 3, P('#d64545')); c.drawLine(62, FLOOR + 62, 150, FLOOR + 62, P('#9a8f7c', stroke=5))
    c.drawLine(62, FLOOR + 78, 130, FLOOR + 78, P('#9a8f7c', stroke=5)); c.restore()                                    # takeout flyer
    tape(c, 664, 838, '3 locks', 4, 30); tape(c, 150, 1010, 'apartment 4B', -4, 30)


def d_resident(c):
    wall(c, ['#e3dccb', '#d6ceba'], ['#b08a62', '#94714d'], '#f4f1ea')
    x, y, w, h = door(c, '#f3f0e8', '#d3cdbf', '#c5bda9', [(.12, .07, .76, .36), (.12, .52, .76, .40)])
    rr(c, x + w / 2 - 44, y + 42, 88, 54, 8, P('#33475b')); text(c, '2A', x + w / 2, y + 84, 42, '#ffffff', 900, 'c')
    rr(c, x + w - 62, y + 300, 30, 70, 8, P('#aeb6bd')); knob(c, x + w - 47, y + 350, '#c9d2da', 15)
    c.save(); c.rotate(4, x + 110, y + 280)                                                                            # chore note
    rr(c, x + 36, y + 196, 170, 170, 4, P('#000000', 60, blur=8)); rr(c, x + 32, y + 190, 170, 170, 4, P('#fff2a8'))
    hand(c, 'Dishes:', x + 117, y + 244, 34, INK); hand(c, 'YOUR turn,', x + 117, y + 290, 30, '#c0392b', wt=800); hand(c, 'John', x + 117, y + 332, 34, '#c0392b', wt=800); c.restore()
    bx, by = 620, 700                                                                                                    # buzzer with four names
    rr(c, bx + 6, by + 10, 178, 300, 14, P('#000000', 70, blur=10)); rr(c, bx, by, 178, 300, 14, P('#aeb6bd')); rr(c, bx + 14, by + 14, 150, 44, 8, P('#33475b'))
    for i in range(6): c.drawLine(bx + 34 + i * 22, by + 26, bx + 34 + i * 22, by + 46, P('#aeb6bd', stroke=5))
    for i, nm in enumerate(('M. LEE', 'A. KHAN', 'R. DIAZ', 'J. SMITH')):
        ny = by + 74 + i * 54; rr(c, bx + 14, ny, 108, 40, 6, P('#fffbe9' if i == 3 else '#ffffff')); text(c, nm, bx + 68, ny + 28, 20, '#c0392b' if i == 3 else INK, 900, 'c')
        c.drawCircle(bx + 148, ny + 20, 15, P('#5b6672')); c.drawCircle(bx + 148, ny + 20, 8, P('#33475b'))
    mat(c, x + w / 2, 300, '#8a5a3c', 'HI.', '#f3e7c9')
    for i, (sx, col, rot) in enumerate(((60, '#e5484d', -12), (128, '#3a8fd6', 8), (40, '#f4f1ea', 10), (118, '#2f3b47', -6), (186, '#3aa76d', 14))):   # everyone's shoes
        sy = FLOOR + (28 if i < 2 else 62)
        c.save(); c.rotate(rot, sx, sy); c.drawOval(skia.Rect.MakeXYWH(sx - 34, sy - 15, 68, 32), P('#000000', 60, blur=5)); c.drawOval(skia.Rect.MakeXYWH(sx - 36, sy - 20, 72, 34), P(col))
        c.drawOval(skia.Rect.MakeXYWH(sx - 30, sy - 16, 34, 22), P('#000000', 60)); c.restore()
    c.drawLine(60, 650, 200, 650, P('#8a5a3c', stroke=12))                                                               # coat hooks, four of them
    for i, col in enumerate(('#3a8fd6', '#e0b322', '#17a394', '#8a4a6b')):
        hx = 72 + i * 38; c.drawLine(hx, 650, hx, 672, P('#5b6672', stroke=6))
        if i != 1: rr(c, hx - 16, 668, 32, 150 + (i % 2) * 40, 12, P(col))
    tape(c, 704, 652, '4 names, 1 buzzer', -3, 28); tape(c, 118, 930, '3 roommates', 3, 28)


def d_registrar(c):
    wall(c, ['#a9573d', '#9a4c35'], ['#9aa3a8', '#7f888d'])
    for r in range(13):                                                                                                 # brick courses
        yy = TOPH + r * 52; c.drawLine(0, yy, W, yy, P('#d9b9a0', 150, stroke=5, cap=False))
        for k in range(8): c.drawLine(k * 160 + (80 if r % 2 else 0), yy, k * 160 + (80 if r % 2 else 0), yy + 52, P('#d9b9a0', 150, stroke=5, cap=False))
    c.drawRect(skia.Rect.MakeXYWH(DX - DW / 2 - 60, FLOOR, DW + 120, 26), P('#c9d2da'))                                # step
    x, y, w, h = door(c, '#2c6f93', '#1f5573', '#f4f1ea', [(.12, .44, .34, .22), (.54, .44, .34, .22), (.12, .71, .34, .22), (.54, .71, .34, .22)], fw=26)
    rr(c, x + w * .16, y + 40, w * .68, 150, 12, P('#cfeaf5')); rr(c, x + w * .16, y + 40, w * .68, 150, 12, P('#1f5573', stroke=8))
    c.drawLine(x + w / 2, y + 40, x + w / 2, y + 190, P('#1f5573', stroke=6)); c.drawLine(x + w * .24, y + 150, x + w * .40, y + 70, P('#ffffff', 170, stroke=8))
    rr(c, x + w - 62, y + 300, 30, 78, 8, P(BRASS)); knob(c, x + w - 47, y + 350)
    for i, d in enumerate('27'): rr(c, x + w / 2 - 46 + i * 50, y + 206, 42, 50, 6, P(BRASS)); text(c, d, x + w / 2 - 25 + i * 50, y + 246, 40, '#3c2518', 900, 'c')
    glow(c, 112, 640, 120); rr(c, 96, 560, 32, 26, 6, P('#1c2530')); c.drawPath(_poly([(70, 590), (154, 590), (136, 690), (88, 690)]), P('#ffe9a8')); c.drawPath(_poly([(70, 590), (154, 590), (136, 690), (88, 690)]), P('#1c2530', stroke=6))
    mx, my = 622, 760                                                                                                    # his own mailbox
    rr(c, mx + 6, my + 10, 190, 130, 14, P('#000000', 80, blur=10)); rr(c, mx, my, 190, 130, 14, P('#1c2530')); rr(c, mx + 16, my + 16, 158, 16, 6, P('#0b1218'))
    rr(c, mx + 18, my + 50, 154, 56, 6, P('#f4f1ea')); text(c, 'SMITH', mx + 95, my + 92, 40, INK, 900, 'c')
    c.save(); c.rotate(-10, mx + 100, my); rr(c, mx + 60, my - 22, 90, 50, 3, P('#ffffff')); c.drawPath(_poly([(mx + 60, my - 22), (mx + 105, my + 6), (mx + 150, my - 22)], False), P('#c9d2da', stroke=4)); c.restore()
    plant(c, 120, '#c8703f', '#3aa76d', 1.0)
    mat(c, x + w / 2, 320, '#2f3b47', 'HOME', '#f4f1ea')
    tape(c, 700, 936, 'own mailbox', -3, 28); tape(c, 112, 760, 'no roommates', 4, 25)


def d_consultant(c):
    wall(c, ['#efe9db', '#e2dbc9'], ['#bfc5c9', '#a3aaaf'])
    for r in range(7):                                                                                                  # big stone blocks
        yy = TOPH + r * 100; c.drawLine(0, yy, W, yy, P('#cfc7b3', stroke=4, cap=False))
        for k in range(5): c.drawLine(k * 270 + (135 if r % 2 else 0), yy, k * 270 + (135 if r % 2 else 0), yy + 100, P('#cfc7b3', stroke=4, cap=False))
    for i in range(2): c.drawRect(skia.Rect.MakeXYWH(DX - DW / 2 - 130 + i * 20, FLOOR + i * 0 - 0 + 26 * i, DW + 260 - i * 40, 26), P('#d9dde0' if i == 0 else '#c3c9cd'))
    for sx in (DX - DW / 2 - 96, DX + DW / 2 + 32):                                                                     # sidelights
        c.drawRect(skia.Rect.MakeXYWH(sx - 8, DT - 8, 80, FLOOR - DT + 8), P('#ffffff')); c.drawRect(skia.Rect.MakeXYWH(sx, DT, 64, FLOOR - DT - 60), P('#ffe9a8'))
        for k in range(1, 4): c.drawLine(sx, DT + k * 120, sx + 64, DT + k * 120, P('#ffffff', stroke=6, cap=False))
    c.drawPath(_poly([(DX - DW / 2 - 130, DT - 30), (DX + DW / 2 + 130, DT - 30), (DX + DW / 2 + 110, DT - 66), (DX - DW / 2 - 110, DT - 66)]), P('#ffffff'))   # lintel
    x, y, w, h = door(c, '#1f4a3a', '#14342a', '#ffffff', [(.12, .06, .34, .24), (.54, .06, .34, .24), (.12, .36, .34, .24), (.54, .36, .34, .24), (.12, .68, .34, .26), (.54, .68, .34, .26)], fw=20)
    kx, ky = x + w / 2, y + 176                                                                                          # brass knocker
    c.drawCircle(kx, ky - 30, 20, P(BRASS)); c.drawArc(skia.Rect.MakeXYWH(kx - 40, ky - 40, 80, 96), 0, 180, False, P('#000000', 70, stroke=16)); c.drawArc(skia.Rect.MakeXYWH(kx - 40, ky - 46, 80, 96), 0, 180, False, P(BRASS, stroke=14))
    c.drawCircle(kx, ky + 50, 13, P(BRASS_L)); c.drawCircle(kx - 6, ky - 36, 6, P('#ffffff', 160))
    rr(c, x + w / 2 - 70, y + h * .625, 140, 26, 6, P(BRASS)); rr(c, x + w / 2 - 56, y + h * .625 + 8, 112, 10, 4, P('#3c2518'))   # letter slot
    knob(c, x + w - 30, y + 330, BRASS, 19)
    for sx in (30, 740): lantern(c, sx + 40, 700, 1.0)
    plant(c, 96, '#33475b', '#2f8f5b', .86, True); plant(c, 716, '#33475b', '#2f8f5b', .86, True)
    tape(c, 830, 566, 'lights that work', 3, 26)


def d_director(c):
    wall(c, ['#f7f4ee', '#ebe6dc'], ['#e9e4da', '#cfc8ba'])
    for x0, y0, x1, y1, col in ((-20, 600, 300, 900, '#d8d3c9'), (700, 520, 1100, 760, '#d8d3c9'), (760, 900, 1100, 1090, GOLD), (-20, 980, 160, 1120, GOLD)):
        v = skia.Path(); v.moveTo(x0, y0); v.cubicTo(lerp(x0, x1, .3), y0 + 80, lerp(x0, x1, .6), y1 - 110, x1, y1); c.drawPath(v, P(col, 170, stroke=5))
    L, R = DX - 200, DX + 200; top = 640
    for i in range(3): c.drawRect(skia.Rect.MakeXYWH(L - 150 + i * 26, FLOOR + i * 24, 700 - i * 52, 24), P(('#ffffff', '#efeae0', '#dfd9cc')[i]))   # steps
    arch = skia.Path(); arch.addArc(skia.Rect.MakeLTRB(L - 26, top - 150, R + 26, top + 150), 180, 180); arch.lineTo(R + 26, FLOOR); arch.lineTo(L - 26, FLOOR); arch.close()
    c.save(); c.translate(8, 10); c.drawPath(arch, P('#000000', 70, blur=14)); c.restore(); c.drawPath(arch, P(GOLD))
    fan = skia.Path(); fan.addArc(skia.Rect.MakeLTRB(L, top - 124, R, top + 124), 180, 180); fan.close(); c.drawPath(fan, P('#ffe9a8'))
    for a in (30, 60, 90, 120, 150): c.drawLine(DX, top, DX - math.cos(math.radians(a)) * 200, top - math.sin(math.radians(a)) * 124, P(GOLD, stroke=6))
    c.drawRect(skia.Rect.MakeLTRB(L, top, R, FLOOR), P('#161d26'))
    for s in (0, 1):                                                                                                    # two leaves
        lx = L + s * 200
        c.drawRect(skia.Rect.MakeXYWH(lx + 6, top + 6, 188, FLOOR - top - 6), grad(lx, 0, lx + 200, 0, ['#2d3947', '#1b232d']));
        for py, ph in ((30, 190), (250, 220)):
            c.drawRect(skia.Rect.MakeXYWH(lx + 34, top + py, 132, ph), P(GOLD, stroke=5, cap=False)); c.drawRect(skia.Rect.MakeXYWH(lx + 48, top + py + 14, 104, ph - 28), P('#ffffff', 14))
        hx = L + 200 + (-34 if s == 0 else 34)
        rr(c, hx - 9, top + 210, 18, 150, 9, P('#000000', 90, blur=4)); rr(c, hx - 11, top + 204, 18, 150, 9, P(GOLD)); c.drawLine(hx - 6, top + 216, hx - 6, top + 340, P('#fff4cf', stroke=4))
    c.drawLine(DX, top, DX, FLOOR, P(GOLD, stroke=5, cap=False))
    for cx in (L - 96, R + 96):                                                                                         # marble columns
        c.drawRect(skia.Rect.MakeXYWH(cx - 34, 590, 68, FLOOR - 590), grad(cx - 34, 0, cx + 34, 0, ['#ffffff', '#e4dfd4', '#ffffff']))
        for k in (-16, 0, 16): c.drawLine(cx + k, 606, cx + k, FLOOR - 20, P('#cfc8ba', stroke=4))
        rr(c, cx - 52, 560, 104, 36, 8, P('#ffffff')); rr(c, cx - 46, 548, 92, 18, 6, P(GOLD)); rr(c, cx - 52, FLOOR - 26, 104, 30, 6, P('#ffffff'))
    rr(c, R + 176, 606, 150, 96, 10, P('#000000', 70, blur=8)); rr(c, R + 172, 600, 150, 96, 10, P(GOLD)); rr(c, R + 182, 610, 130, 76, 6, P('#1c2530'))
    text(c, 'SMITH', R + 247, 646, 30, GOLD, 900, 'c'); text(c, 'ESTATE', R + 247, 674, 20, '#fff4cf', 800, 'c')
    carpet = _poly([(DX - 150, FLOOR), (DX + 150, FLOOR), (DX + 250, 1270), (DX - 250, 1270)]); c.drawPath(carpet, P('#b3202c'))
    c.drawPath(_poly([(DX - 150, FLOOR), (DX - 250, 1270)], False), P(GOLD, stroke=8)); c.drawPath(_poly([(DX + 150, FLOOR), (DX + 250, 1270)], False), P(GOLD, stroke=8))
    for sx, sy, r in ((L + 40, 560, 30), (R + 60, 668, 22), (DX + 60, 900, 26), (L - 150, 760, 20), (960, 560, 22)): sparkle(c, sx, sy, r, 255, '#fff6d8')


DOORS = [(d_intern, 'tired'), (d_resident, 'happy'), (d_registrar, 'happy'), (d_consultant, 'happy'), (d_director, 'happy')]
SUBS = ['Apartment 4B.', 'Shared apartment.', 'His own place.', 'Brass knocker.', 'The mansion.']
NOTES = ['1. Intern: apartment 4B', 'Swipe: his own mailbox', 'Swipe: a brass knocker', 'Swipe: one more door', 'Same doctor. Bigger door.']


def scene(c, i):
    fn, mood = DOORS[i]
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, TOPH, W, 1270)); fn(c); c.restore()
    doctor(c, 900, 1236, .8, OUT[i], 0.5, la=10, ra=-150 if i == 4 else -12, mood=mood)
    c.drawRect(skia.Rect.MakeLTRB(0, 1262, W, H), grad(0, 1262, 0, H, ['#0e3a48', '#0b1624']))
    header(c); hud(c, i, BANK[i], i + 1); brand_bar(c)
    pill(c, 330, 1554, NOTES[i], '#ffffff', INK, 34); swipe(c, 700, 1516)


def s1(c):
    scene(c, 0)
    title2(c, "Dr John Smith's front door.", 'Every rank.', 352, size=96, sub_size=92, shadow=.4)


def rank_slide(i):
    def f(c):
        scene(c, i)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4)
    return f


def slides():
    return [s1] + [rank_slide(i) for i in range(1, 5)] + [lambda c: cta2('Start at apartment 4B.', 'Climb to ED Director.')(c, 2.8)]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
