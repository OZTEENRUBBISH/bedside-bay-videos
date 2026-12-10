"""Full Game photo set 27 — "5 badges on the table. Which one would you reach?" A question put to the viewer over a
top-down flat-lay: five staff ID badges on lanyards, one per rank (Intern, Resident, Registrar, Consultant, ED Director),
each with Dr John Smith's photo, numbered 1 to 5. "Be honest. Comment 1 to 5." Slides 2-5 walk through the game badge
in hand: everyone starts as badge 1 with 163 patients waiting; each patient is 4 moves and nobody tells you the
diagnosis; 5 ranks to climb; 4 ways to play, starting with Career. Slide 6: the gold badge and the question again.
The badges are an illustration of the five ranks, not a game feature. Only facts listed in CLAUDE.md.
Usage: python3 fullgame_27_badges_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from case import RED, TILES
import json

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
BAND = ['#8fbdb6', '#17a394', '#2f7fc4', '#7650c0', GOLD]
CASES = json.load(open(os.path.join(KIT, 'cases.json')))
MODES = [('career', 'Career'), ('shift', 'Quick shift'), ('practice', 'Case practice'), ('firstaid', 'First aid')]
TILE_BG = [['#0f8f84', '#0a4f4a'], ['#2f7fc4', '#143a66'], ['#7650c0', '#33205e'], ['#d5444a', '#6a1a20']]


def table(c, tint=TEAL):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#0d1f36', '#0e4b55']))
    for i in range(-6, 12): c.drawLine(i * 160, 0, i * 160 + 700, H, P('#ffffff', 6, stroke=60, cap=False))
    c.drawCircle(540, 980, 600, P(tint, 30, blur=150))


def badge(c, cx, cy, w, i, rot=0, t=1.0, lanyard=True):
    """A staff ID badge for rank i, centred on (cx, cy), width w."""
    h = w * 1.34; s = w / 300.0; gold = i == 4
    c.save(); c.translate(cx, cy); c.rotate(rot)
    if lanyard:
        lp = skia.Path(); lp.moveTo(-26 * s, -h / 2 - 110 * s); lp.quadTo(-50 * s, -h / 2 - 50 * s, -10 * s, -h / 2 - 6 * s)
        c.drawPath(lp, P(BAND[i], stroke=22 * s, cap=False))
        lp = skia.Path(); lp.moveTo(60 * s, -h / 2 - 110 * s); lp.quadTo(60 * s, -h / 2 - 50 * s, 10 * s, -h / 2 - 6 * s)
        c.drawPath(lp, P(BAND[i], stroke=22 * s, cap=False))
        rr(c, -20 * s, -h / 2 - 30 * s, 40 * s, 52 * s, 10 * s, P('#c9d2da'))
    rr(c, -w / 2 + 6 * s, -h / 2 + 14 * s, w, h, 26 * s, P('#000000', 110, blur=18 * s))
    rr(c, -w / 2, -h / 2, w, h, 26 * s, P('#fff6d8' if gold else '#ffffff'))
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 26 * s, 26 * s), True)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, 78 * s), P(BAND[i]))
    c.restore()
    rr(c, -34 * s, -h / 2 + 12 * s, 68 * s, 16 * s, 8 * s, P('#0d1f36', 150))
    text(c, 'BEDSIDE BAY', 0, -h / 2 + 62 * s, 24 * s, INK if gold else '#ffffff', 900, 'c')
    px, py, pw, ph = -92 * s, -h / 2 + 98 * s, 184 * s, 170 * s                              # the photo
    rr(c, px, py, pw, ph, 16 * s, P('#dfeef0'))
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px, py, pw, ph), 16 * s, 16 * s), True)
    doctor(c, 0, py + ph + 250 * s, .78 * s, OUT[i], t + i, la=8, ra=-8, mood='tired' if i == 0 else 'happy')
    c.restore()
    rr(c, px, py, pw, ph, 16 * s, P(BAND[i], stroke=5 * s))
    text(c, 'Dr John Smith', 0, h / 2 - 84 * s, 30 * s, INK, 900, 'c')
    rk = RANKS[i].upper(); bw = tw(rk, 26 * s, 900) + 36 * s
    rr(c, -bw / 2, h / 2 - 66 * s, bw, 44 * s, 22 * s, P(BAND[i])); text(c, rk, 0, h / 2 - 35 * s, 26 * s, INK if i in (0, 4) else '#ffffff', 900, 'c')
    c.drawCircle(-w / 2 + 8 * s, -h / 2 + 8 * s, 40 * s, P('#000000', 90, blur=8 * s)); c.drawCircle(-w / 2 + 4 * s, -h / 2 + 2 * s, 40 * s, P(INK)); c.drawCircle(-w / 2 + 4 * s, -h / 2 + 2 * s, 40 * s, P('#ffffff', stroke=5 * s))
    text(c, str(i + 1), -w / 2 + 4 * s, -h / 2 + 20 * s, 50 * s, GOLD, 900, 'c')
    c.restore()


def swipe_c(c): rr(c, 390, 1524, 300, 76, 38, P('#000000', 80, blur=12)); swipe(c, 390, 1516)


def s_table(c, t=1.0):
    table(c); brand_bar(c)
    title2(c, '5 badges on the table.', 'Which one would you reach?', 356, size=96, sub_size=80)
    pos = [(200, 782, -5), (540, 772, 3), (880, 787, -3), (370, 1205, 4), (710, 1200, -4)]
    for i, (x, y, r) in enumerate(pos): badge(c, x, y, 272, i, r, t, lanyard=False)
    pill(c, 540, 1462, 'Be honest. Comment 1 to 5.', GOLD, INK, 50)
    swipe_c(c)


def s_start(c, t=1.0):
    table(c, '#8fbdb6'); brand_bar(c)
    title2(c, 'Everyone starts with badge 1.', '163 patients are already waiting.', 356, size=84, sub_size=64)
    badge(c, 300, 900, 380, 0, -5, t)
    for n in range(12):
        K = CASES[(n * 5 + 2) % len(CASES)]; x = 620 + (n % 3) * 150; y = 680 + (n // 3) * 150
        c.drawCircle(x, y + 6, 64, P('#000000', 80, blur=10)); face(c, x, y, 62, K['skin'], K['hair'], K['style'], 'pain' if n % 3 else 'ok', n * .7)
    pill(c, 770, 1290, '+ 151 more', GOLD, INK, 44)
    rr(c, 66, 1362, 948, 120, 36, P('#000000', 90, blur=16)); rr(c, 60, 1350, 960, 120, 36, P('#ffffff'))
    text(c, 'Day 1. You’re the Intern.', 540, 1430, 58, INK, 900, 'c')
    swipe_c(c)


def s_moves(c, t=1.0):
    table(c, '#3a8fd6'); brand_bar(c)
    title2(c, 'Each patient: 4 moves.', 'Nobody tells you the diagnosis.', 356, size=96, sub_size=66)
    for i, (ic, lab, sub) in enumerate(TILES):
        x = 60 + (i % 2) * 500; y = 560 + (i // 2) * 320
        rr(c, x + 6, y + 14, 460, 290, 44, P('#000000', 100, blur=18)); rr(c, x, y, 460, 290, 44, grad(x, y, x + 460, y + 290, TILE_BG[i])); rr(c, x, y, 460, 290, 44, P('#ffffff', 200, stroke=6))
        c.drawCircle(x + 230, y + 100, 76, P('#ffffff', 46)); icon(c, ic, x + 230, y + 100, 98)
        text(c, lab, x + 230, y + 226, 70, '#ffffff', 900, 'c'); text(c, sub, x + 230, y + 266, fit(sub, 30, 400, 800), '#ffffff', 800, 'c', a=225)
        c.drawCircle(x + 56, y + 56, 32, P(GOLD)); text(c, str(i + 1), x + 56, y + 70, 40, INK, 900, 'c')
    badge(c, 190, 1420, 200, 0, -6, t, lanyard=False)
    rr(c, 346, 1322, 668, 120, 36, P('#000000', 90, blur=16)); rr(c, 340, 1310, 674, 120, 36, P('#ffffff'))
    text(c, 'Talk. Examine. Tests. Treat.', 677, 1386, 46, INK, 900, 'c')
    rr(c, 640, 1524, 300, 76, 38, P('#000000', 80, blur=12)); swipe(c, 640, 1516)


def s_climb(c, t=1.0):
    table(c, '#7650c0'); brand_bar(c)
    title2(c, 'Then you climb.', '5 ranks. 5 badges.', 356, size=104, sub_size=84)
    for i in range(5):
        x = 132 + i * 204; y = 1240 - i * 130
        rr(c, x - 96, y + 150, 192, 1500 - y - 150, 14, P(BAND[i], 255 if i == 4 else 200))
        if i == 4: c.drawCircle(x, y, 190, P(GOLD, 70, blur=50))
        badge(c, x, y, 176, i, 0, t, lanyard=False)
    rr(c, 66, 1422, 948, 76, 30, P('#000000', 90, blur=14)); rr(c, 60, 1414, 960, 76, 30, P('#ffffff'))
    text(c, 'Intern  >  Resident  >  Registrar  >  Consultant  >  ED Director', 540, 1464, fit('Intern  >  Resident  >  Registrar  >  Consultant  >  ED Director', 36, 900), INK, 900, 'c')
    swipe_c(c)


def s_modes(c, t=1.0):
    table(c); brand_bar(c)
    title2(c, '4 ways to play.', 'Start with Career.', 356, size=104, sub_size=84)
    for i, (ic, lab) in enumerate(MODES):
        y = 590 + i * 180; first = i == 0
        rr(c, 70, y + 10, 940, 152, 40, P('#000000', 90, blur=20)); rr(c, 70, y, 940, 152, 40, P(GOLD if first else '#ffffff'))
        c.drawCircle(160, y + 76, 54, P(INK if first else TEAL)); icon(c, ic, 160, y + 76, 66, GOLD if first else '#ffffff')
        text(c, lab, 244, y + 100, 72, INK, 900)
        if first: pill(c, 836, y + 76, 'START HERE', INK, GOLD, 34)
    badge(c, 200, 1400, 190, 0, -6, t, lanyard=False)
    rr(c, 346, 1342, 668, 120, 36, P('#000000', 90, blur=16)); rr(c, 340, 1330, 674, 120, 36, P('#ffffff'))
    text(c, 'Career is where you climb.', 677, 1406, 48, INK, 900, 'c')
    rr(c, 640, 1524, 300, 76, 38, P('#000000', 80, blur=12)); swipe(c, 640, 1516)


def s_end(c, t=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W, H, [NAVY, '#0e4b55']))
    c.drawCircle(540, 900, 520, P(GOLD, 40, blur=140)); scenes._ecg(c, 0, W, 1660, t, TEAL, a=90, amp=60, w=6)
    brand_bar(c)
    title2(c, 'So, which badge is yours?', 'Comment your number.', 356, size=92, sub_size=80)
    for i, (x, y, r) in enumerate([(150, 800, -8), (930, 800, 8), (170, 1090, 6), (910, 1090, -6)]): badge(c, x, y, 150, i, r, t, lanyard=False)
    badge(c, 540, 930, 400, 4, -2, t)
    rr(c, 250, 1322, 580, 132, 66, P('#000000', 80, blur=20)); rr(c, 250, 1310, 580, 132, 66, P(TEAL)); text(c, 'Play free', 540, 1398, 66, '#ffffff', 900, 'c')
    text(c, 'bedsidebay.com', 540, 1540, 60, '#ffffff', 800, 'c')


def slides():
    return [s_table, s_start, s_moves, s_climb, s_modes, s_end]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
