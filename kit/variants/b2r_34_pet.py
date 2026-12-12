"""Broke to Rich variant 34 — "Dr John Smith's pet at every rank." The climb told through who is waiting for him at home:
the pet sits in the middle of the frame, the room behind it gets better with every promotion and the career card climbs
with every cut. Intern: a goldfish in a jam jar on a crate. Resident: a hamster running in its wheel. Registrar: a cat
on a cushion. Consultant: a dog on its bed. ED Director: a horse on his own lawn.
The pets, the rooms and the bank amounts after the $2,000 start are illustrative. No real brands. Music: upbeat.
Video: python3 b2r_34_pet.py <out.mp4>     Preview: python3 b2r_34_pet.py preview <sheet.jpg>
One frame: python3 b2r_34_pet.py frame <scene> <t> <out.jpg>     Voice check: python3 b2r_34_pet.py phonemes"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 860, 1236
PX = 320                                # centre of the pet
WALL = [['#2a333f', '#171c24'], ['#3b2d52', '#1a1228'], ['#1d4a47', '#0c2725'], ['#6a4526', '#2a1a0c'], ['#12406f', '#5aa6de']]
FLOOR = ['#2e2620', '#3a2f26', '#5a4632', '#2a180a', '#3f9a4f']
NAME = ['A goldfish. In a jar.', 'A hamster. Never sleeps.', 'A cat. Ignores him.', 'A dog. Adores him.', 'A horse. Obviously.']


def oval(c, x, y, w, h, p):
    c.drawOval(skia.Rect.MakeXYWH(x, y, w, h), p)


def fish(c, x, y, s, t, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    wag = math.sin(t * 9) * 12
    tail = skia.Path(); tail.moveTo(-34, 0); tail.lineTo(-78, -30 + wag); tail.lineTo(-66, wag * .4); tail.lineTo(-78, 30 + wag); tail.close()
    c.drawPath(tail, P('#ff8a2a')); oval(c, -44, -28, 92, 56, P('#ff9d2e')); oval(c, -20, -34, 40, 20, P('#ff8a2a'))
    oval(c, -30, -8, 50, 30, P('#ffc46b', 150)); c.drawCircle(28, -6, 8, P('#ffffff')); c.drawCircle(30, -6, 4, P('#1a1a1a'))
    c.restore()


def jar(c, t):
    """Jam jar with one goldfish, on an upturned crate. Crate top at y=1096."""
    y = 1096
    rr(c, PX - 200, y, 400, 140, 8, P('#8a6a44'))
    for j in range(3):
        rr(c, PX - 200, y + 10 + j * 44, 400, 30, 4, P('#a9865a')); c.drawLine(PX - 190, y + 42 + j * 44, PX + 190, y + 42 + j * 44, P('#5c4326', stroke=4, cap=False))
    for x in (PX - 180, PX + 180): c.drawCircle(x, y + 24, 5, P('#3a2a16')); c.drawCircle(x, y + 112, 5, P('#3a2a16'))
    jx, jy, jw, jh = PX - 130, y - 330, 260, 330
    rr(c, jx + 10, jy + 20, jw, jh, 40, P('#000000', 80, blur=14))
    rr(c, jx, jy + 30, jw, jh - 30, 44, P('#bfe6f5', 70)); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(jx, jy + 30, jw, jh - 30), 44, 44), True)
    c.drawRect(skia.Rect.MakeXYWH(jx, jy + 84 + math.sin(t * 3) * 3, jw, jh), P('#3aa7d9', 200))
    for j in range(4):
        u = (t * .45 + j / 4) % 1; c.drawCircle(jx + 60 + j * 38 + math.sin(t * 4 + j) * 6, jy + jh - 30 - u * 210, 5 + j % 2 * 3, P('#ffffff', 170 * (1 - u)))
    sw = math.sin(t * 1.5); fish(c, PX + sw * 40, jy + 200 + math.sin(t * 2.3) * 22, 1.25, t, flip=math.cos(t * 1.5) < 0)
    c.restore()
    rr(c, jx, jy + 30, jw, jh - 30, 44, P('#ffffff', 200, stroke=7)); c.drawLine(jx + 34, jy + 110, jx + 34, jy + 240, P('#ffffff', 150, stroke=9))
    rr(c, jx + 16, jy, jw - 32, 44, 12, P('#c94a3a')); rr(c, jx + 16, jy + 28, jw - 32, 16, 6, P('#9c3327'))
    c.save(); c.rotate(-4, PX, jy + 290); rr(c, PX - 70, jy + 262, 140, 46, 6, P('#f7f1e1')); text(c, 'JAM', PX, jy + 297, 32, '#9c3327', 900, 'c'); c.restore()


def hamster(c, t):
    """Wire cage on a side table, hamster running in the wheel. Table top at y=1106."""
    y = 1106
    rr(c, PX - 240, y, 480, 28, 8, P('#7b6aa8')); rr(c, PX - 210, y + 28, 22, 110, 4, P('#4d4270')); rr(c, PX + 188, y + 28, 22, 110, 4, P('#4d4270'))
    cx, cw, ch = PX - 215, 430, 380; top = y - ch
    rr(c, cx, top + 10, cw, ch, 40, P('#000000', 70, blur=14)); rr(c, cx, top, cw, ch, 44, P('#fdf6e3', 46))
    rr(c, cx, y - 64, cw, 64, 18, P('#ef6f5a')); rr(c, cx + 10, y - 84, cw - 20, 30, 10, P('#f1d9a0'))
    wx, wy, R = PX + 10, y - 220, 132
    c.drawCircle(wx, wy, R, P('#d9e2ea', 60)); c.drawCircle(wx, wy, R, P('#aeb9c4', stroke=14))
    for j in range(8):
        a = t * 7 + j * math.pi / 4; c.drawLine(wx, wy, wx + math.cos(a) * R, wy + math.sin(a) * R, P('#aeb9c4', stroke=5))
    c.drawCircle(wx, wy, 16, P('#7b8a97'))
    bob = abs(math.sin(t * 14)) * 6
    c.save(); c.translate(wx - 6, wy + R - 60 - bob)                       # the hamster, facing right
    for j, fx in enumerate((-44, -14, 26, 52)):
        c.drawLine(fx, 28, fx + math.sin(t * 14 + j * 1.6) * 16, 48, P('#e7a98c', stroke=11))
    oval(c, -70, -44, 136, 86, P('#e0a35c')); oval(c, -40, -8, 90, 50, P('#f8e6c8')); c.drawCircle(-66, 2, 12, P('#f8e6c8'))
    c.drawCircle(56, -18, 44, P('#e0a35c')); oval(c, 46, -6, 50, 36, P('#f8e6c8'))
    c.drawCircle(34, -58, 16, P('#c9853f')); c.drawCircle(34, -58, 8, P('#f3b9a6')); c.drawCircle(72, -56, 14, P('#c9853f'))
    c.drawCircle(66, -24, 7, P('#1a1a1a')); c.drawCircle(68, -26, 2.5, P('#ffffff')); c.drawCircle(96, -6, 6, P('#e58f8f'))
    c.restore()
    for j in range(13): c.drawLine(cx + 22 + j * 32.2, top + 26, cx + 22 + j * 32.2, y - 80, P('#f4f6f8', 190, stroke=5, cap=False))
    rr(c, cx, top, cw, ch - 60, 44, P('#f4f6f8', stroke=9)); rr(c, PX - 50, top - 30, 100, 40, 20, P('#f4f6f8', stroke=9))


def cat(c, t):
    """Grey cat sitting on a floor cushion, tail swishing, looking away."""
    y = FOOT
    oval(c, PX - 250, y - 76, 500, 110, P('#000000', 70, blur=14)); oval(c, PX - 250, y - 96, 500, 120, P('#d9534f')); oval(c, PX - 220, y - 100, 440, 90, P('#e86a63'))
    c.save(); c.translate(PX, y - 62)
    sw = math.sin(t * 2.6) * 22
    tail = skia.Path(); tail.moveTo(90, -30); tail.cubicTo(210, -20, 230 + sw, -150, 180 + sw * 1.4, -230); c.drawPath(tail, P('#6c7684', stroke=40))
    tip = skia.Path(); tip.moveTo(196 + sw * 1.2, -196); tip.lineTo(180 + sw * 1.4, -230); c.drawPath(tip, P('#f4f6f8', stroke=40))
    oval(c, -120, -290, 240, 300, P('#7d8794')); oval(c, -66, -230, 132, 220, P('#f4f6f8'))
    for sx in (-52, 52): oval(c, sx - 40, -40, 80, 50, P('#f4f6f8'))
    for j in range(3): c.drawLine(-112 + j * 6, -200 + j * 44, -70, -190 + j * 44, P('#5b6470', stroke=10))
    hy = -350
    for sx in (-1, 1):
        e = skia.Path(); e.moveTo(sx * 30, hy - 70); e.lineTo(sx * 92, hy - 150); e.lineTo(sx * 100, hy - 30); e.close(); c.drawPath(e, P('#7d8794'))
        e = skia.Path(); e.moveTo(sx * 50, hy - 76); e.lineTo(sx * 84, hy - 122); e.lineTo(sx * 88, hy - 56); e.close(); c.drawPath(e, P('#f3b9a6'))
    oval(c, -106, hy - 92, 212, 184, P('#7d8794')); oval(c, -50, hy + 6, 100, 74, P('#f4f6f8'))
    for j in (-1, 0, 1): c.drawLine(j * 22, hy - 88, j * 18, hy - 54, P('#5b6470', stroke=9))
    blink = (t % 2.8) < .14
    for sx in (-46, 46):
        if blink: c.drawLine(sx - 18, hy - 6, sx + 18, hy - 6, P('#2a1d16', stroke=6))
        else:
            oval(c, sx - 20, hy - 26, 40, 40, P('#b7e36a')); oval(c, sx - 5 + 9, hy - 22, 10, 32, P('#16202b'))           # looking away
        c.drawLine(sx - 24, hy - 34, sx + 24, hy - 30 + (8 if sx < 0 else -8) * 0, P('#5b6470', stroke=7))
    n = skia.Path(); n.moveTo(-12, hy + 22); n.lineTo(12, hy + 22); n.lineTo(0, hy + 38); n.close(); c.drawPath(n, P('#e58f8f'))
    c.drawLine(0, hy + 38, 0, hy + 50, P('#5b6470', stroke=4))
    for sx in (-1, 1):
        for j in (-1, 0, 1): c.drawLine(sx * 34, hy + 42 + j * 6, sx * 120, hy + 34 + j * 18, P('#ffffff', 220, stroke=3))
    rr(c, -56, hy + 84, 112, 22, 11, P(TEAL)); c.drawCircle(0, hy + 112, 13, P(GOLD))
    c.restore()


def dog(c, t):
    """Golden dog sitting on its bed, tail wagging, tongue out, looking up at him."""
    y = FOOT
    rr(c, PX - 250, y - 70, 560, 90, 44, P('#000000', 70, blur=14)); rr(c, PX - 250, y - 90, 560, 100, 48, P('#2b6cb0')); rr(c, PX - 210, y - 96, 480, 64, 32, P('#bcd3ee'))
    c.save(); c.translate(PX + 40, y - 56)
    wag = math.sin(t * 13) * 26
    c.save(); c.translate(-120, -70); c.rotate(-40 + wag)
    rr(c, -22, -190, 44, 200, 22, P('#d99a3c')); oval(c, -34, -210, 68, 110, P('#f1c878')); c.restore()
    oval(c, -170, -210, 220, 210, P('#d99a3c'))
    oval(c, -110, -380, 250, 380, P('#e0a84e')); oval(c, -34, -330, 150, 280, P('#f6dca6'))
    for fx in (-10, 84):
        rr(c, fx - 30, -200, 60, 200, 28, P('#e0a84e')); oval(c, fx - 40, -40, 84, 50, P('#f6dca6'))
    hx, hy = 50, -430
    rr(c, hx - 62, hy + 84, 124, 30, 15, P('#e5484d')); c.drawCircle(hx + 4, hy + 124, 17, P(GOLD)); c.drawCircle(hx + 4, hy + 124, 8, P('#fff4cf'))
    c.save(); c.translate(hx, hy); c.rotate(-10)
    c.drawCircle(0, 0, 104, P('#e0a84e'))
    for sx in (-1, 1):
        c.save(); c.translate(sx * 88, -40); c.rotate(sx * -18 + math.sin(t * 13) * 3); oval(c, -34, 0, 68, 150, P('#b97a2a')); c.restore()
    oval(c, -8, 0, 150, 96, P('#f6dca6')); oval(c, 96, 6, 44, 34, P('#2a1d16'))
    tg = 34 + abs(math.sin(t * 9)) * 16; rr(c, 44, 70, 46, tg, 20, P('#f08a9b')); c.drawLine(67, 76, 67, 76 + tg * .6, P('#d76a7e', stroke=4))
    m = skia.Path(); m.moveTo(10, 62); m.quadTo(70, 96, 128, 60); c.drawPath(m, P('#2a1d16', stroke=7))
    for ex in (-30, 44):
        c.drawCircle(ex, -30, 15, P('#2a1d16')); c.drawCircle(ex + 5, -36, 5, P('#ffffff')); c.drawArc(skia.Rect.MakeXYWH(ex - 24, -66, 48, 24), 200, 140, False, P('#b97a2a', stroke=7))
    c.restore(); c.restore()
    for j in range(3):                                                   # little hearts
        u = (t * .6 + j / 3) % 1; hx2 = PX + 250 + j * 26 + math.sin(t * 3 + j) * 10; hy2 = 800 - u * 150; a = 255 * (1 - u); r = 16 + u * 8
        c.drawCircle(hx2 - r * .5, hy2, r * .6, P('#ff6b81', a)); c.drawCircle(hx2 + r * .5, hy2, r * .6, P('#ff6b81', a))
        h = skia.Path(); h.moveTo(hx2 - r * 1.08, hy2 + r * .2); h.lineTo(hx2, hy2 + r * 1.4); h.lineTo(hx2 + r * 1.08, hy2 + r * .2); h.close(); c.drawPath(h, P('#ff6b81', a))


def horse(c, t):
    """Brown horse standing on the lawn, facing him, tail swishing."""
    c.save(); c.translate(PX - 40, FOOT + 6); c.scale(.82, .82)
    oval(c, -300, -24, 620, 60, P('#000000', 70, blur=14))
    sw = math.sin(t * 2.4) * 26
    tail = skia.Path(); tail.moveTo(-190, -420); tail.cubicTo(-290, -400, -300 + sw, -260, -270 + sw * 1.5, -120); c.drawPath(tail, P('#2f1c0e', stroke=46))
    for x, col in ((-110, '#6e4526'), (150, '#6e4526'), (-160, '#8a5a34'), (100, '#8a5a34')):
        rr(c, x - 22, -280, 46, 270, 20, P(col)); rr(c, x - 26, -74, 54, 44, 10, P('#f4f1ea')); rr(c, x - 28, -32, 58, 34, 10, P('#2a1d16'))
    rr(c, -220, -470, 430, 240, 110, P('#8a5a34')); oval(c, -210, -330, 400, 110, P('#7a4d2b'))
    neck = skia.Path(); neck.moveTo(70, -440); neck.lineTo(206, -300); neck.lineTo(300, -640); neck.lineTo(196, -690); neck.close(); c.drawPath(neck, P('#8a5a34'))
    mane = skia.Path(); mane.moveTo(206, -700); mane.cubicTo(150, -640, 110, -540, 70, -450); c.drawPath(mane, P('#2f1c0e', stroke=44))
    nod = math.sin(t * 2.2) * 4
    c.save(); c.translate(236, -680); c.rotate(32 + nod)
    for ex in (-6, 30):
        e = skia.Path(); e.moveTo(ex - 20, -34); e.lineTo(ex + 4, -100); e.lineTo(ex + 28, -34); e.close(); c.drawPath(e, P('#8a5a34'))
    rr(c, -50, -52, 250, 116, 54, P('#8a5a34')); rr(c, 110, -46, 96, 104, 46, P('#f1dcc0'))
    bl = skia.Path(); bl.moveTo(10, -50); bl.lineTo(120, -44); bl.lineTo(120, -16); bl.lineTo(30, -26); bl.close(); c.drawPath(bl, P('#f4f1ea'))
    c.drawCircle(52, 0, 13, P('#1a120c')); c.drawCircle(56, -4, 4, P('#ffffff')); c.drawCircle(178, 4, 7, P('#7a4d2b'))
    c.drawLine(96, -50, 96, 62, P(GOLD, stroke=9)); c.drawLine(-30, 20, 96, 30, P(GOLD, stroke=9)); c.drawCircle(96, 30, 11, P('#fff4cf'))
    fore = skia.Path(); fore.moveTo(-10, -50); fore.quadTo(30, -30, 30, 10); c.drawPath(fore, P('#2f1c0e', stroke=26))
    c.restore()
    rr(c, -110, -486, 220, 150, 30, P(TEAL)); rr(c, -110, -486, 220, 150, 30, P(GOLD, stroke=9)); text(c, 'JS', 0, -384, 70, '#ffffff', 900, 'c')
    c.restore()
    for j in range(5):
        a = j * 1.26 + t * 1.1; sparkle(c, PX + math.cos(a) * 300, 880 + math.sin(a) * 190, 26 * abs(math.sin(t * 3 + j * 1.3)), 255, '#fff6d8')


PETS = [jar, hamster, cat, dog, horse]


def room(c, i, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, 1240, WALL[i]))
    if i == 4:                                                             # his own lawn: sun, hills, white fence
        c.drawCircle(820, 600, 300, P('#fff7d6', 90, blur=90)); c.drawCircle(820, 600, 70, P('#fff7d6'))
        oval(c, -200, 1010, 900, 500, P('#2f8a45')); oval(c, 420, 1060, 1000, 460, P('#37934c'))
        c.drawRect(skia.Rect.MakeLTRB(0, 1236, W, H), P(FLOOR[i]))
        for j in range(8): rr(c, 30 + j * 150, 1040, 26, 200, 6, P('#ffffff'))
        for yy in (1080, 1160): rr(c, 0, yy, W, 24, 6, P('#ffffff'))
        return
    c.drawRect(skia.Rect.MakeLTRB(0, 1236, W, H), P(FLOOR[i])); c.drawRect(skia.Rect.MakeXYWH(0, 1228, W, 12), P('#000000', 50))
    if i == 0:                                                             # bare bulb, crack in the wall
        c.drawLine(620, 0, 620, 560, P('#0e1116', stroke=6, cap=False)); c.drawCircle(620, 590, 120, P('#ffe9a8', 60, blur=50)); c.drawCircle(620, 590, 30, P('#ffe9a8'))
        cr = skia.Path(); cr.moveTo(60, 620); cr.lineTo(110, 700); cr.lineTo(84, 760); cr.lineTo(140, 860); c.drawPath(cr, P('#0e1116', 160, stroke=5))
    elif i == 1:                                                           # a shelf of textbooks
        rr(c, 60, 700, 300, 18, 6, P('#7b6aa8'))
        for j, (col, hh) in enumerate((('#b0343a', 120), ('#2f6fb0', 100), ('#e3b04a', 130), ('#17a394', 96), ('#f4f1ea', 112))): rr(c, 80 + j * 50, 700 - hh, 42, hh, 5, P(col))
    elif i == 2:                                                           # framed picture and a floor lamp
        rr(c, 440, 600, 220, 160, 8, P('#e9edf1')); rr(c, 454, 614, 192, 132, 4, P('#234a7a')); c.drawCircle(510, 660, 22, P(GOLD))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(454, 614, 192, 132)); oval(c, 470, 700, 220, 90, P('#17b3a3')); c.restore()
        c.drawCircle(160, 700, 170, P('#fff0b8', 50, blur=70))
    else:                                                                  # panelled wall, fireplace glow
        for j in range(5): rr(c, 40 + j * 210, 560, 180, 560, 10, P('#000000', 34))
        c.drawCircle(330, 1100, 380, P('#ffb85a', 46 + 12 * math.sin(t * 5), blur=110))


def stage(c, i, t):
    room(c, i, t); PETS[i](c, t)
    look = {3: -150 + math.sin(t * 6) * 12, 4: -150 + math.sin(t * 6) * 12}.get(i, -12)
    doctor(c, DX, FOOT, .74, OUT[i], t, la=10, ra=look, mood='tired' if i < 2 else 'happy', flip=True)


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    stage(c, 0, t)
    title2(c, 'Dr John Smith’s pet', 'at every rank.', 356, size=96, sub_size=96)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .6: pill(c, PX, 700, 'Intern: a goldfish in a jar', GOLD, INK, 40, pop((t - .6) / .3))
    if t > 1.4: badge(c, 0, pop((t - 1.4) / .35))


def _rank(i):
    def f(c, t):
        stage(c, i, t)
        k = ease(t / .3)
        title2(c, RANKS[i], NAME[i], 356, dy=(1 - k) * -30, a=255 * k, shadow=.45, size=108, sub_size=78)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .25: badge(c, i, pop((t - .25) / .35))
    return f


SC = [(e_hook, 3.2)] + [(_rank(i), 2.7 if i < 4 else 3.3) for i in range(1, 5)] + [(cta2('Start with a goldfish.', 'Climb to a horse.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, "Doctor John Smith's pet, at every rank.", 2.8), (T[1] + .2, 'Resident. A hamster.', 2.3), (T[2] + .2, 'Registrar. A cat.', 2.3),
         (T[3] + .2, 'Consultant. A dog.', 2.3), (T[4] + .2, 'E.D. Director. A horse.', 2.9), (T[5] + .15, 'Start with a goldfish. Bedside Bay. Play free.', 3.15)]


def soundtrack(wav):
    import sound
    st = T[1:5]
    cues = [(.05, 'whoosh'), (.6, 'pop'), (1.4, 'ding')] + [(.9 + j * .5, 'pop') for j in range(4)] + [(s - .2, 'whoosh') for s in st]
    cues += [(s + .25, 'pop') for s in st] + [(s + .5, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .85, 'cash') for s in st]
    cues += [(st[0] + 1.4 + j * .14, 'tick') for j in range(6)] + [(T[4] + 2.2, 'ding'), (T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'upbeat', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 0.5), (0, 2.6), (1, 0.4), (1, 2.3), (2, 2.3), (3, 2.3), (4, 0.6), (4, 3.0), (5, 2.5)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 5)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
