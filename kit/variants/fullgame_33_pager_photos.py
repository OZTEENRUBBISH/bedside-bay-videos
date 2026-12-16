"""Full Game photo set 33 — "Day 1. Your pager won't stop." The whole game arrives as four pages on a chunky hospital
pager, one per slide, each with a picture of what the page means underneath:
1 cover (Dr John Smith, report to the ER, 4 new pages), 2 "163 patients waiting" (a waiting room of faces),
3 "4 moves per patient" (Talk, Examine, Tests, Treat; nobody tells you the diagnosis), 4 "5 ranks to climb"
(Dr John Smith on five steps, Intern to ED Director), 5 "4 ways to play" (Career, Quick shift, Case practice,
First aid; which one first? Comment 1 to 4), 6 end card (Answer the page).
The pager is an illustration, not a game feature. Only facts listed in CLAUDE.md.
Usage: python3 fullgame_33_pager_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from case import TILES
import json

CASES = json.load(open(os.path.join(KIT, 'cases.json')))
OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
MODES = [('Career', 'career', '#17a394', '#0c6a60'), ('Quick shift', 'shift', '#2f7fc4', '#17487a'), ('Case practice', 'practice', '#7650c0', '#3d2678'), ('First aid', 'firstaid', '#d5444a', '#7d1f25')]
TILE_BG = [['#0f8f84', '#0a4f4a'], ['#2f7fc4', '#143a66'], ['#7650c0', '#33205e'], ['#d5444a', '#6a1a20']]
LCD, LCD_D = '#b9e86a', '#1d3312'


def room(c, tint=TEAL, cols=('#0b1730', '#123a52')):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .35, H, list(cols)))
    c.drawCircle(540, 800, 620, P(tint, 46, blur=170))
    for i in range(1, 9): c.drawLine(i * 120, 0, i * 120, H, P('#ffffff', 6, stroke=2, cap=False))
    for i in range(1, 16): c.drawLine(0, i * 120, W, i * 120, P('#ffffff', 6, stroke=2, cap=False))


def pager(c, cx, cy, lines, n, rot=-4, s=1.0, total=4):
    """A chunky pager centred on (cx, cy): 860 x 400 at s = 1. lines = up to 3 screen lines; n = page number (0 = none)."""
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(s, s)
    for sg in (-1, 1):                                                                               # buzzing
        for k in range(2):
            r = 90 + k * 38; c.drawArc(skia.Rect.MakeXYWH(sg * 372 - r, -r, 2 * r, 2 * r), -32 if sg > 0 else 148, 64, False, P('#ffffff', 170 - k * 70, stroke=12))
    rr(c, -430, -188, 860, 400, 64, P('#000000', 120, blur=30))
    rr(c, -300, -236, 240, 60, 20, P('#1b2530'))                                                     # belt clip
    rr(c, -430, -200, 860, 400, 64, grad(0, -200, 0, 200, ['#3b4a5a', '#1c2733'])); rr(c, -430, -200, 860, 400, 64, P('#5d7184', stroke=6))
    rr(c, -400, -172, 800, 12, 6, P('#ffffff', 40))
    rr(c, -384, -150, 768, 232, 26, P('#0c1218')); rr(c, -368, -134, 736, 200, 16, grad(0, -134, 0, 66, ['#c9f07e', '#a4d658']))
    for y in range(-130, 66, 8): c.drawLine(-368, y, 368, y, P('#000000', 10, stroke=2, cap=False))          # LCD rows
    hdr = f'PAGE {n} OF {total}' if n else 'NEW PAGES: 4'
    text(c, hdr, -344, -94, 30, LCD_D, 900, a=190); text(c, 'ER', 344, -94, 30, LCD_D, 900, 'r', a=190)
    c.drawLine(-344, -80, 344, -80, P(LCD_D, 120, stroke=3, cap=False))
    big = len(lines) == 1; y0 = 26 if big else (-14 if len(lines) == 2 else -30); lh = 0 if big else (62 if len(lines) == 2 else 46)
    for i, ln in enumerate(lines):
        sz = fit(ln, 96 if big else (58 if len(lines) == 2 else 42), 690)
        text(c, ln, 0, y0 + i * lh, sz, LCD_D, 900, 'c')
    for i, col in enumerate(('#17b3a3', '#5d7184', '#5d7184')):                                       # buttons
        rr(c, -384 + i * 150, 110, 126, 56, 28, P('#0c1218')); rr(c, -378 + i * 150, 114, 114, 44, 22, P(col))
    c.drawCircle(330, 138, 46, P('#ff4d4f', 90, blur=22)); c.drawCircle(330, 138, 22, P('#ff4d4f')); c.drawCircle(323, 131, 7, P('#ffffff', 200))   # light
    text(c, 'BEDSIDE BAY ER', 110, 150, 26, '#9fb2c2', 900, 'c')
    c.restore()


def swipe_r(c): rr(c, 646, 1524, 300, 76, 38, P('#000000', 80, blur=12)); swipe(c, 640, 1516)


def s_cover(c):
    room(c); brand_bar(c)
    title2(c, 'Day 1. Your pager', 'won’t stop.', 356, size=112, sub_size=112)
    pager(c, 540, 800, ['DR JOHN SMITH', 'REPORT TO THE ER'], 0, rot=-6)
    c.drawCircle(300, 1330, 250, P(TEAL, 46, blur=80)); doctor(c, 300, 1610, .78, 'intern', 1.0, la=10, ra=-60, mood='tired')
    pill(c, 300, 1650, 'Dr John Smith, Intern', '#ffffff', INK, 36)
    for i in range(4):
        x = 600 + (i % 2) * 190; y = 1150 + (i // 2) * 150
        rr(c, x, y + 8, 170, 120, 28, P('#000000', 90, blur=12)); rr(c, x, y, 170, 120, 28, P(GOLD)); text(c, str(i + 1), x + 85, y + 86, 80, INK, 900, 'c')
    text(c, '4 pages. Read them all.', 780, 1480, 40, '#ffffff', 900, 'c')
    swipe_r(c)


def s_patients(c):
    room(c, '#f5b83d'); brand_bar(c)
    title2(c, 'Page 1:', '163 patients waiting.', 356, size=96, sub_size=96, top_col='#ffffff', col=GOLD)
    pager(c, 540, 770, ['163 WAITING'], 1, rot=3, s=.92)
    rr(c, 60, 1040, 960, 440, 44, P('#000000', 90, blur=20)); rr(c, 60, 1030, 960, 440, 44, grad(0, 1030, 0, 1470, ['#fff6d2', '#ffe19a']))
    for n in range(12):
        K = CASES[(n * 5 + 1) % len(CASES)]; fx = 150 + (n % 6) * 156; fy = 1140 + (n // 6) * 200
        c.drawCircle(fx, fy + 6, 68, P('#000000', 50, blur=10)); face(c, fx, fy, 66, K['skin'], K['hair'], K['style'], 'pain' if n % 3 else 'ok', n * .7)
    pill(c, 370, 1556, 'All of them yours.', '#ffffff', INK, 44)
    swipe_r(c)


def s_moves(c):
    room(c, '#3a8fd6'); brand_bar(c)
    title2(c, 'Page 2:', '4 moves per patient.', 356, size=96, sub_size=96, top_col='#ffffff', col=GOLD)
    pager(c, 540, 770, ['TALK. EXAMINE.', 'TESTS. TREAT.'], 2, rot=-3, s=.92)
    for i, (ic, lab, sub) in enumerate(TILES):
        x = 60 + (i % 2) * 490; y = 1030 + (i // 2) * 200
        rr(c, x, y + 10, 470, 180, 36, P('#000000', 110, blur=14)); rr(c, x, y, 470, 180, 36, grad(x, y, x + 470, y + 180, TILE_BG[i])); rr(c, x, y, 470, 180, 36, P('#ffffff', 200, stroke=5))
        c.drawCircle(x + 92, y + 90, 60, P('#ffffff', 46)); icon(c, ic, x + 92, y + 90, 78)
        text(c, lab, x + 176, y + 92, fit(lab, 62, 270), '#ffffff', 900); text(c, sub, x + 178, y + 134, 22, '#ffffff', 800, a=225)
        c.drawCircle(x + 40, y + 36, 28, P(GOLD)); text(c, str(i + 1), x + 40, y + 49, 36, INK, 900, 'c')
    pill(c, 350, 1486, 'Nobody tells you the diagnosis.', GOLD, INK, 36)
    swipe_r(c)


def s_ranks(c):
    room(c, '#17a394'); brand_bar(c)
    title2(c, 'Page 3:', '5 ranks to climb.', 356, size=96, sub_size=96, top_col='#ffffff', col=GOLD)
    pager(c, 540, 770, ['INTERN TO', 'ED DIRECTOR'], 3, rot=3, s=.92)
    for i in range(5):
        x = 44 + i * 200; top = 1380 - i * 34; gold = i == 4
        rr(c, x, top, 192, 1500 - top, 14, grad(0, top, 0, 1500, [GOLD, '#c98d1f'] if gold else ['#1cb5a3', '#0e7f76']))
        text(c, RANKS[i], x + 96, top + 46, 27, INK if gold else '#ffffff', 900, 'c')
        if gold: c.drawCircle(x + 96, top - 120, 150, P(GOLD, 70, blur=50))
        doctor(c, x + 96, top + 2, .36, OUT[i], 1.0 + i, mood='tired' if i == 0 else 'happy', ra=-150 if gold else -12)
    pill(c, 330, 1556, 'You start at the bottom.', '#ffffff', INK, 40)
    swipe_r(c)


def s_modes(c):
    room(c, '#7650c0', ('#140f33', '#2b1a5e')); brand_bar(c)
    title2(c, 'Page 4:', '4 ways to play.', 356, size=96, sub_size=96, top_col='#ffffff', col=GOLD)
    pager(c, 540, 770, ['WHICH ONE FIRST?'], 4, rot=-3, s=.92)
    for i, (lab, ic, c1, c2) in enumerate(MODES):
        x = 60 + (i % 2) * 490; y = 1030 + (i // 2) * 200
        rr(c, x, y + 10, 470, 180, 36, P('#000000', 110, blur=14)); rr(c, x, y, 470, 180, 36, grad(x, y, x + 470, y + 180, [c1, c2])); rr(c, x, y, 470, 180, 36, P('#ffffff', 200, stroke=5))
        c.drawCircle(x + 92, y + 90, 60, P(GOLD)); text(c, str(i + 1), x + 92, y + 116, 76, INK, 900, 'c')
        text(c, lab, x + 176, y + 110, fit(lab, 54, 268), '#ffffff', 900)
    pill(c, 330, 1556, 'Comment 1, 2, 3 or 4.', GOLD, INK, 44)
    swipe_r(c)


def s_end(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W, H, [NAVY, '#0e4b55']))
    c.drawCircle(540, 900, 520, P(TEAL, 40, blur=140)); scenes._ecg(c, 0, W, 1690, 1.0, TEAL, a=90, amp=60, w=6)
    brand_bar(c)
    title2(c, 'Answer the page.', '163 patients. 5 ranks. 4 ways to play.', 356, size=112, sub_size=58)
    pager(c, 540, 760, ['PLAY FREE'], 0, rot=-4, s=.86)
    c.save(); c.translate(540, 1100); logo(c, -70, -70, 140); c.restore()
    text(c, 'Bedside Bay', 540, 1270, 100, '#ffffff', 900, 'c')
    rr(c, 250, 1332, 580, 132, 66, P('#000000', 80, blur=20)); rr(c, 250, 1320, 580, 132, 66, P(TEAL)); text(c, 'Play free', 540, 1408, 66, '#ffffff', 900, 'c')
    text(c, 'bedsidebay.com', 540, 1550, 60, '#ffffff', 800, 'c')


def slides():
    return [s_cover, s_patients, s_moves, s_ranks, s_modes, s_end]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
