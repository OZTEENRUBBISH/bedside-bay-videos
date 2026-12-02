"""Broke to Rich photo set 26 — "Dr John Smith's keys. Every rank." One key ring per rank, hanging by the door with
Dr John Smith beside it, upgrading every promotion. Intern: one worn key to apartment 4B and a bike-lock key on a bent
nail. Resident: hook 3 of 4 in the shared apartment, key 2A, a locker key, still the bike. Registrar: his own front
door (27), a mailbox key and a first car key. Consultant: brass house key, a car remote and an office key. ED Director:
the gold set, the estate gate remote, a supercar key and the ED Director master key. Then the Play free card.
No real brands. Bank amounts after the $2,000 start and every prop are illustrative.
Usage: python3 b2r_26_keys_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from fullgame_02 import OUT, BANK
from b2r_20_bag_photos import _poly, tape, hand, header, TOPH

HX, HY = 390, 650            # the hook
BRASS, BRASS_D, SILVER, SILVER_D = '#c9973a', '#8f6a22', '#c9d2da', '#7b8a97'
BOT = 1270


def wall(c, cols):
    c.drawRect(skia.Rect.MakeLTRB(0, TOPH, W, BOT), grad(0, TOPH, 0, BOT, cols))


def key(c, col, dk, ln=300, square=False, worn=False):
    """A key hanging down from (0, 0)."""
    c.save(); c.translate(5, 8)
    c.drawCircle(0, 56, 56, P('#000000', 70, blur=8)); c.drawRect(skia.Rect.MakeXYWH(-12, 100, 24, ln - 100), P('#000000', 70, blur=8)); c.restore()
    c.drawRect(skia.Rect.MakeXYWH(-12, 96, 24, ln - 110), P(col)); c.drawPath(_poly([(-12, ln - 14), (12, ln - 14), (0, ln + 6)]), P(col))
    for dy, w in ((ln - 96, 20), (ln - 68, 30), (ln - 40, 18)): c.drawRect(skia.Rect.MakeXYWH(10, dy, w, 18), P(col))
    c.drawLine(-3, 110, -3, ln - 20, P(dk, stroke=4, cap=False))
    if square: rr(c, -54, 0, 108, 108, 22, P(col)); rr(c, -54, 0, 108, 108, 22, P(dk, stroke=5))
    else: c.drawCircle(0, 56, 56, P(col)); c.drawCircle(0, 56, 56, P(dk, stroke=5))
    c.drawCircle(0, 30, 15, P(dk)); c.drawCircle(-22, 70, 10, P('#ffffff', 110))
    if worn:
        for sx, sy in ((14, 80), (-20, 46), (2, 170), (-4, 230)): c.drawCircle(sx, sy, 7, P('#5e4a1c', 150))


def carkey(c, head='#1c2530', blade=SILVER):
    c.drawRect(skia.Rect.MakeXYWH(-11, 120, 22, 160), P(blade)); c.drawPath(_poly([(-11, 280), (11, 280), (0, 300)]), P(blade)); c.drawLine(-2, 130, -2, 270, P(SILVER_D, stroke=4, cap=False))
    rr(c, -44, 8, 100, 134, 28, P('#000000', 70, blur=8)); rr(c, -50, 0, 100, 134, 28, P(head)); c.drawCircle(0, 26, 13, P('#5b6672')); rr(c, -26, 60, 52, 44, 10, P('#33475b'))


def fob(c, col='#1c2530', trim=SILVER, gem=None):
    """Car / gate remote."""
    rr(c, -54, 8, 120, 220, 36, P('#000000', 80, blur=10)); rr(c, -60, 0, 120, 220, 36, P(col)); rr(c, -60, 0, 120, 220, 36, P(trim, stroke=6))
    c.drawCircle(0, 28, 13, P(trim))
    for i in range(3): c.drawCircle(0, 84 + i * 48, 18, P(trim if i else (gem or trim))); c.drawCircle(0, 84 + i * 48, 8, P(col, 120))
    c.drawLine(-36, 40, -36, 180, P('#ffffff', 40, stroke=5))


def tag(c, col, lines, fg=INK, size=40, rim=None, drop=75):
    """A key tag on a string."""
    c.drawLine(0, 0, 0, 52 + drop, P('#e9edf1', stroke=5)); c.translate(0, drop)
    rr(c, -68, 46, 148, 190, 18, P('#000000', 70, blur=8)); rr(c, -74, 38, 148, 190, 18, P(col))
    if rim: rr(c, -74, 38, 148, 190, 18, P(rim, stroke=6))
    c.drawCircle(0, 62, 10, P('#000000', 90))
    y0 = 150 - (len(lines) - 1) * size * .55
    for i, ln in enumerate(lines):
        sz = size
        while tw(ln, sz, 900) > 122: sz -= 1
        text(c, ln, 0, y0 + i * size * 1.1 + size * .3, sz, fg, 900, 'c')


def ring(c, items, col=SILVER, wd=12, s=1.2):
    """Key ring on the hook with (fn, angle) items fanned out below it."""
    c.drawCircle(HX + 5, HY + 98, 60, P('#000000', 70, stroke=wd, blur=6))
    for fn, ang in items:
        c.save(); c.translate(HX, HY + 150); c.rotate(ang); c.scale(s, s); fn(c); c.restore()
    c.drawCircle(HX, HY + 90, 60, P(col, stroke=wd)); c.drawArc(skia.Rect.MakeXYWH(HX - 60, HY + 30, 120, 120), 200, 60, False, P('#ffffff', 150, stroke=wd * .4))


def hook(c, col, plate=None):
    if plate: plate(c)
    h = skia.Path(); h.moveTo(HX, HY - 6); h.lineTo(HX, HY + 20); h.quadTo(HX, HY + 48, HX + 26, HY + 40)
    c.drawPath(h, P('#000000', 70, stroke=16, blur=5)); c.drawPath(h, P(col, stroke=14))


# ---------------------------------------------------------------- the five key rings
def k_intern(c):
    wall(c, ['#7f8672', '#6c7361'])
    for sx, sy, sw, sh_ in ((560, 620, 220, 130), (40, 900, 170, 100), (620, 1050, 240, 110)): c.drawOval(skia.Rect.MakeXYWH(sx, sy, sw, sh_), P('#000000', 34, blur=22))
    c.drawPath(_poly([(690, TOPH), (676, 560), (702, 610), (684, 690), (706, 742)], False), P('#3e4437', stroke=5))
    c.drawPath(_poly([(150, 1270), (170, 1180), (140, 1120)], False), P('#3e4437', stroke=5))
    nail = skia.Path(); nail.moveTo(HX - 4, HY - 12); nail.lineTo(HX + 6, HY + 18); nail.lineTo(HX + 26, HY + 30)       # bent nail
    c.drawPath(nail, P('#000000', 70, stroke=12, blur=4)); c.drawPath(nail, P('#8a8a8a', stroke=10)); c.drawCircle(HX - 4, HY - 12, 12, P('#6e6e6e'))
    ring(c, [(lambda c: tag(c, '#f3e7c9', ['4B'], '#8c1d2f', 72), 52), (lambda c: (key(c, '#b08d3c', '#7a5f22', 300, False, True)), 14),
             (lambda c: (c.scale(.7, .7), key(c, SILVER, SILVER_D, 250, True))[-1], -34)], '#9a9a9a', 8)
    tape(c, 190, 1190, 'apartment 4B', 4, 30); tape(c, 640, 1090, 'bike lock', -5, 30); tape(c, 620, 640, 'a bent nail', -3, 28)


def k_resident(c):
    wall(c, ['#e3dccb', '#d6ceba'])
    rr(c, 96, HY - 52, 600, 76, 16, P('#000000', 60, blur=8)); rr(c, 90, HY - 60, 600, 76, 16, P('#f8f6f0')); rr(c, 90, HY - 60, 600, 76, 16, P('#c5bda9', stroke=4))
    for i, nm in enumerate(('LEE', 'KHAN', 'SMITH', 'DIAZ')):
        x = 150 + i * 120 + (0 if i < 3 else 60)
        rr(c, x - 50, HY - 50, 100, 34, 6, P('#fff2a8' if i == 2 else '#ffffff')); text(c, nm, x, HY - 25, 22, '#c0392b' if i == 2 else INK, 900, 'c')
        if i != 2:
            c.drawLine(x, HY - 10, x, HY + 30, P('#aeb6bd', stroke=10))
            if i != 1:
                c.save(); c.translate(x, HY + 30); c.scale(.5, .5); c.drawCircle(0, 40, 40, P(('#8a63d2', '', '', '#3aa76d')[i], stroke=10)); c.translate(0, 80); key(c, SILVER, SILVER_D, 240); c.restore()
    hook(c, '#aeb6bd')
    ring(c, [(lambda c: tag(c, '#3a8fd6', ['2A'], '#ffffff', 72), 54), (lambda c: key(c, SILVER, SILVER_D, 300), 18),
             (lambda c: (c.scale(.7, .7), key(c, '#b08d3c', '#7a5f22', 250, True))[-1], -18), (lambda c: (c.scale(.82, .82), tag(c, '#e5484d', ['STAFF', 'LOCKER'], '#ffffff', 30))[-1], -54)])
    tape(c, 560, 1170, 'still has the bike', -4, 28); tape(c, 180, 1190, 'hook 3 of 4', 4, 28)


def k_registrar(c):
    wall(c, ['#dfe7ea', '#cdd8dd'])
    for i in range(6): c.drawLine(0, TOPH + 90 + i * 130, W, TOPH + 90 + i * 130, P('#ffffff', 90, stroke=4, cap=False))
    def plate(c):
        c.drawPath(_poly([(HX - 190, HY - 40), (HX, HY - 130), (HX + 190, HY - 40), (HX + 190, HY + 30), (HX - 190, HY + 30)]), P('#000000', 70, blur=10))
        c.drawPath(_poly([(HX - 196, HY - 48), (HX, HY - 140), (HX + 196, HY - 48), (HX + 196, HY + 22), (HX - 196, HY + 22)]), P('#a9744a'))
        text(c, 'HOME', HX, HY - 36, 44, '#f3e7c9', 900, 'c')
        for dx in (-130, 130): c.drawLine(HX + dx, HY, HX + dx, HY + 40, P('#5b6672', stroke=10))
    hook(c, '#5b6672', plate)
    ring(c, [(lambda c: tag(c, '#8a5a3c', ['27'], '#f3e7c9', 72), 54), (lambda c: key(c, '#dfe5ea', SILVER_D, 300, True), 18),
             (lambda c: (c.scale(.66, .66), key(c, BRASS, BRASS_D, 240))[-1], -16), (lambda c: carkey(c), -50)])
    tape(c, 190, 1190, 'own front door', 4, 28); tape(c, 640, 1170, 'first car', -5, 30)


def k_consultant(c):
    wall(c, ['#1f4a3a', '#173a2e'])
    for x in (40, 400): rr(c, x, TOPH + 60, 320, 330, 6, P('#2b6350', stroke=6)); rr(c, x, TOPH + 430, 320, 330, 6, P('#2b6350', stroke=6))
    rr(c, 760, TOPH + 60, 320, 330, 6, P('#2b6350', stroke=6)); rr(c, 760, TOPH + 430, 320, 330, 6, P('#2b6350', stroke=6))
    def plate(c):
        rr(c, HX - 54, HY - 74, 116, 116, 16, P('#000000', 80, blur=8)); rr(c, HX - 60, HY - 80, 120, 120, 16, P(BRASS)); rr(c, HX - 60, HY - 80, 120, 120, 16, P('#f0cf7a', stroke=5))
        for dx, dy in ((-40, -60), (40, -60), (-40, 20), (40, 20)): c.drawCircle(HX + dx, HY + dy, 7, P(BRASS_D))
    hook(c, '#f0cf7a', plate)
    ring(c, [(lambda c: tag(c, '#ffffff', ['OFFICE', 'Consultant'], INK, 30, BRASS), 54), (lambda c: key(c, BRASS, BRASS_D, 300), 18),
             (lambda c: (c.scale(.7, .7), key(c, SILVER, SILVER_D, 250, True))[-1], -16), (lambda c: fob(c), -52)], BRASS)
    tape(c, 210, 1190, 'an office with a door', 3, 26); tape(c, 640, 1170, 'car remote', -5, 30)


def k_director(c):
    wall(c, ['#f7f4ee', '#ebe6dc'])
    for x0, y0, x1, y1, col in ((-20, 600, 300, 900, '#d8d3c9'), (640, 520, 1100, 760, '#d8d3c9'), (700, 900, 1100, 1090, GOLD), (-20, 980, 200, 1200, GOLD), (300, 500, 620, 640, '#d8d3c9')):
        v = skia.Path(); v.moveTo(x0, y0); v.cubicTo(lerp(x0, x1, .3), y0 + 80, lerp(x0, x1, .6), y1 - 110, x1, y1); c.drawPath(v, P(col, 170, stroke=5))
    def plate(c):
        c.drawCircle(HX + 5, HY - 12, 84, P('#000000', 70, blur=10)); c.drawCircle(HX, HY - 20, 84, P(GOLD)); c.drawCircle(HX, HY - 20, 66, P('#1c2530')); c.drawCircle(HX, HY - 20, 84, P('#fff4cf', stroke=5))
        text(c, 'S', HX, HY - 2, 60, GOLD, 900, 'c')
    hook(c, GOLD, plate)
    ring(c, [(lambda c: tag(c, GOLD, ['ED', 'DIRECTOR'], INK, 30, '#b07d14'), 56), (lambda c: key(c, GOLD, '#b07d14', 300), 20),
             (lambda c: fob(c, '#1c2530', GOLD, '#e5484d'), -16), (lambda c: tag(c, '#1c2530', ['SMITH', 'ESTATE'], GOLD, 30, GOLD), -56)], GOLD, 14)
    for sx, sy, r in ((250, 760, 26), (620, 700, 22), (520, 1160, 26), (120, 1040, 20), (660, 960, 18)): sparkle(c, sx, sy, r, 255, '#fff6d8')
    tape(c, 560, 1200, 'supercar key', -5, 28); tape(c, 180, 1190, 'master key', 4, 28)


RINGS = [(k_intern, 'tired'), (k_resident, 'happy'), (k_registrar, 'happy'), (k_consultant, 'happy'), (k_director, 'happy')]
SUBS = ['One key. One nail.', 'Hook 3 of 4.', 'His own front door.', 'An office key.', 'The gold set.']
NOTES = ['1. Intern: one key', 'Swipe: his first car', 'Swipe: an office key', 'Swipe: the gold set', 'Same doctor. Better keys.']


def scene(c, i):
    fn, mood = RINGS[i]
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, TOPH, W, BOT)); fn(c)
    c.drawRect(skia.Rect.MakeLTRB(0, BOT - 70, W, BOT), grad(0, BOT - 70, 0, BOT, ['#00000000', '#000000'], 60)); c.restore()
    doctor(c, 900, 1250, .8, OUT[i], 0.5, la=10, ra=-150 if i == 4 else -12, mood=mood)
    c.drawRect(skia.Rect.MakeLTRB(0, 1262, W, H), grad(0, 1262, 0, H, ['#0e3a48', '#0b1624']))
    header(c); hud(c, i, BANK[i], i + 1); brand_bar(c)
    pill(c, 330, 1554, NOTES[i], '#ffffff', INK, 34); swipe(c, 700, 1516)


def s1(c):
    scene(c, 0)
    title2(c, "Dr John Smith's keys.", 'Every rank.', 352, size=100, sub_size=92, shadow=.4)


def rank_slide(i):
    def f(c):
        scene(c, i)
        title2(c, f'{i + 1}. {RANKS[i]}', SUBS[i], 356, shadow=.4)
    return f


def slides():
    return [s1] + [rank_slide(i) for i in range(1, 5)] + [lambda c: cta2('Start with one key.', 'Climb to ED Director.')(c, 2.8)]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
