"""Full Game photo set 31 — "4 doors. Pick one. Comment A, B, C or D." A question put to the viewer: a hospital corridor
with four big coloured doors lettered A to D, one per way to play (Career, Quick shift, Case practice, First aid).
Slide 2: behind every door, 163 patients (a door swung open on a crowd of real faces). Slide 3: every patient is
4 moves and nobody tells you the diagnosis. Slide 4: door A goes up, 5 ranks, with Dr John Smith on every step.
Slide 5: Dr John Smith in front of the four doors, "So, which door?". Slide 6: end card.
The doors are an illustration of the four modes, not a game feature. Only facts listed in CLAUDE.md.
Usage: python3 fullgame_31_doors_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from case import TILES
import json

CASES = json.load(open(os.path.join(KIT, 'cases.json')))
DOORS = [('A', 'Career', 'career', '#17a394', '#0c6a60'), ('B', 'Quick shift', 'shift', '#2f7fc4', '#17487a'),
         ('C', 'Case practice', 'practice', '#7650c0', '#3d2678'), ('D', 'First aid', 'firstaid', '#d5444a', '#7d1f25')]
OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
TILE_BG = [['#0f8f84', '#0a4f4a'], ['#2f7fc4', '#143a66'], ['#7650c0', '#33205e'], ['#d5444a', '#6a1a20']]


def corridor(c, floor=1460, tint=TEAL):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, floor, ['#0c1a2e', '#12344a']))
    c.drawCircle(540, 900, 640, P(tint, 34, blur=160))
    for i in range(5):                                                   # ceiling lights
        x = 108 + i * 216; rr(c, x - 70, 56, 140, 14, 7, P('#dff6ff', 200)); c.drawCircle(x, 66, 90, P('#bfeaff', 26, blur=40))
    c.drawRect(skia.Rect.MakeXYWH(0, floor, W, H - floor), grad(0, floor, 0, H, ['#1d4a5a', '#0b2330']))
    for i in range(-4, 12): c.drawLine(540 + (i - 4) * 150, floor, 540 + (i - 4) * 420, H, P('#ffffff', 14, stroke=3, cap=False))
    c.drawRect(skia.Rect.MakeXYWH(0, floor - 10, W, 14), P('#2f6f80'))


def door(c, x, y, w, h, d, big=True, ajar=0.0):
    """One lettered door with its sign. (x, y) = top-left of the frame."""
    let, lab, ic, c1, c2 = d; s = w / 400.0
    rr(c, x - 14 * s, y - 14 * s, w + 28 * s, h + 14 * s, 18 * s, P('#dfe9ef'))                        # frame
    if ajar:
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P('#fff3c4')); c.drawCircle(x + w / 2, y + h / 2, w * .7, P('#fff3c4', 90, blur=50 * s))
    c.save()
    if ajar: c.translate(x, 0); c.scale(1 - ajar, 1); c.translate(-x, 0)
    rr(c, x, y, w, h, 8 * s, grad(x, y, x + w, y + h, [c1, c2]))
    rr(c, x + 30 * s, y + h * .56, w - 60 * s, h * .36, 12 * s, P('#000000', 40))                      # lower panel
    rr(c, x + w - 120 * s, y + 34 * s, 86 * s, 130 * s, 10 * s, P('#cfefff', 210)); rr(c, x + w - 120 * s, y + 34 * s, 86 * s, 130 * s, 10 * s, P('#ffffff', 220, stroke=5 * s))
    c.drawCircle(x + 96 * s, y + 100 * s, 66 * s, P('#ffffff')); text(c, let, x + 96 * s, y + 138 * s, 108 * s, c2, 900, 'c')
    rr(c, x + w - 62 * s, y + h * .5 - 8 * s, 40 * s, 16 * s, 8 * s, P('#f1f5f8')); c.drawCircle(x + w - 58 * s, y + h * .5, 14 * s, P('#f1f5f8'))   # handle
    if big:
        rr(c, x + 24 * s, y + 196 * s, w - 48 * s, 92 * s, 20 * s, P('#ffffff')); text(c, lab, x + w / 2, y + 258 * s, fit(lab, 54 * s, w - 80 * s), INK, 900, 'c')
        c.drawCircle(x + w / 2, y + h * .81, 54 * s, P('#ffffff', 50)); icon(c, ic, x + w / 2, y + h * .81, 68 * s)
    c.restore()


def swipe_r(c): rr(c, 646, 1524, 300, 76, 38, P('#000000', 80, blur=12)); swipe(c, 640, 1516)


def s_doors(c):
    corridor(c); brand_bar(c)
    title2(c, '4 doors. Pick one.', 'Comment A, B, C or D.', 356, size=118, sub_size=80)
    for i, d in enumerate(DOORS): door(c, 96 + (i % 2) * 492, 548 + (i // 2) * 462, 396, 430, d)
    swipe_r(c)


def s_patients(c):
    corridor(c, tint='#f5b83d'); brand_bar(c)
    title2(c, 'Behind every door:', '163 patients.', 332, top_col='#ffffff', col=GOLD, size=80, sub_size=112)
    x, y, w, h = 200, 590, 680, 870
    rr(c, x - 22, y - 22, w + 44, h + 22, 22, P('#dfe9ef')); c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), grad(0, y, 0, y + h, ['#fff6d2', '#ffe19a']))
    c.drawCircle(540, 1000, 520, P('#fff3c4', 60, blur=90))
    for n in range(16):
        K = CASES[(n * 5 + 3) % len(CASES)]; fx = x + 110 + (n % 4) * 154; fy = y + 130 + (n // 4) * 185
        c.drawCircle(fx, fy + 6, 68, P('#000000', 60, blur=10)); face(c, fx, fy, 66, K['skin'], K['hair'], K['style'], 'pain' if n % 3 else 'ok', n * .7)
    dr = skia.Path(); dr.moveTo(x, y); dr.lineTo(x - 150, y + 40); dr.lineTo(x - 150, y + h + 50); dr.lineTo(x, y + h); dr.close()      # the door, swung open
    c.drawPath(dr, grad(x - 150, y, x, y + h, ['#17a394', '#0c6a60'])); c.drawCircle(x - 120, y + h / 2 + 20, 14, P('#f1f5f8'))
    pill(c, 540, 1420, 'All of them waiting for you.', '#ffffff', INK, 46)
    swipe_r(c)


def s_moves(c):
    corridor(c, tint='#3a8fd6'); brand_bar(c)
    title2(c, 'Every patient: 4 moves.', 'Nobody tells you the diagnosis.', 356, size=96, sub_size=66)
    for i, (ic, lab, sub) in enumerate(TILES):
        y = 556 + i * 212
        rr(c, 96, y + 12, 900, 184, 40, P('#000000', 110, blur=16)); rr(c, 90, y, 900, 184, 40, grad(90, y, 990, y + 184, TILE_BG[i])); rr(c, 90, y, 900, 184, 40, P('#ffffff', 200, stroke=6))
        c.drawCircle(210, y + 92, 64, P('#ffffff', 46)); icon(c, ic, 210, y + 92, 84)
        text(c, lab, 310, y + 96, 76, '#ffffff', 900); text(c, sub, 312, y + 146, 34, '#ffffff', 800, a=225)
        c.drawCircle(908, y + 92, 40, P(GOLD)); text(c, str(i + 1), 908, y + 110, 50, INK, 900, 'c')
    swipe_r(c)


def s_career(c):
    corridor(c, floor=1500, tint='#17a394'); brand_bar(c)
    title2(c, 'Door A goes up.', '5 ranks. Intern to ED Director.', 356, size=112, sub_size=68)
    for i in range(5):
        x = 44 + i * 200; top = 1250 - i * 130; gold = i == 4
        rr(c, x, top, 192, 1500 - top, 16, grad(0, top, 0, 1500, [GOLD, '#c98d1f'] if gold else ['#1cb5a3', '#0e7f76']))
        text(c, RANKS[i], x + 96, top + 58, 28, INK if gold else '#ffffff', 900, 'c')
        text(c, str(i + 1), x + 96, top + 150, 84, INK if gold else '#ffffff', 900, 'c', a=70)
        if gold: c.drawCircle(x + 96, top - 120, 170, P(GOLD, 70, blur=50))
        doctor(c, x + 96, top + 2, .37, OUT[i], 1.0 + i, mood='tired' if i == 0 else 'happy', ra=-150 if gold else -12)
    door(c, 60, 560, 170, 250, DOORS[0], big=False)
    swipe_r(c)


def s_ask(c):
    corridor(c, floor=1300); brand_bar(c)
    title2(c, 'So, which door?', 'Comment A, B, C or D.', 356, size=118, sub_size=80)
    for i, d in enumerate(DOORS):
        x = 52 + i * 250; door(c, x, 590, 226, 700, d, big=False, ajar=.22 if i == 0 else 0)
        rr(c, x - 4, 1040, 234, 64, 16, P('#ffffff')); text(c, d[1], x + 113, 1084, fit(d[1], 36, 210), INK, 900, 'c')
    doctor(c, 540, 1560, .62, 'resident', 1.0, la=40, ra=-40, mood='happy')
    pill(c, 250, 1420, 'Dr John Smith', '#ffffff', INK, 36); pill(c, 836, 1420, 'picked A.', GOLD, INK, 36)


def s_end(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W, H, [NAVY, '#0e4b55']))
    c.drawCircle(540, 900, 520, P(TEAL, 40, blur=140)); scenes._ecg(c, 0, W, 1660, 1.0, TEAL, a=90, amp=60, w=6)
    brand_bar(c)
    title2(c, 'Every door is open.', '163 patients. 5 ranks. 4 ways to play.', 356, size=104, sub_size=58)
    for i, d in enumerate(DOORS): door(c, 80 + i * 240, 600, 200, 330, d, big=False)
    c.save(); c.translate(540, 1080); logo(c, -70, -70, 140); c.restore()
    text(c, 'Bedside Bay', 540, 1250, 100, '#ffffff', 900, 'c')
    rr(c, 250, 1312, 580, 132, 66, P('#000000', 80, blur=20)); rr(c, 250, 1300, 580, 132, 66, P(TEAL)); text(c, 'Play free', 540, 1388, 66, '#ffffff', 900, 'c')
    text(c, 'bedsidebay.com', 540, 1530, 60, '#ffffff', 800, 'c')


def slides():
    return [s_doors, s_patients, s_moves, s_career, s_ask, s_end]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
