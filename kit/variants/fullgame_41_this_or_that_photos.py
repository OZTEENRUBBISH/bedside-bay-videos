"""Full Game photo set 41 — "This or that. ER edition." A game put to the viewer, one choice per slide on a split
screen (A on teal, B on purple, a gold OR between them): slide 1 the cover (4 rounds, comment your picks);
round 1: Career or Quick shift; round 2: Case practice or First aid (the 4 modes); round 3: Talk first or Examine
first; round 4: Tests or Treat (the 4 moves); slide 6: comment your 4 picks, 163 patients, 5 ranks, Play free at
bedsidebay.com. Only facts listed in CLAUDE.md.
Usage: python3 fullgame_41_this_or_that_photos.py <prefix> [sheet.jpg]"""
from common import *

A_COL, B_COL = ['#1cc7b5', '#0c6f68'], ['#9a6df0', '#4a2a9a']
PY, PH = 610, 850


def back(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#10294a', '#070f24']))
    c.drawCircle(200, 1000, 520, P('#17b3a3', 40, blur=160)); c.drawCircle(900, 1000, 520, P('#8a63d2', 46, blur=160))
    for i in range(12):
        sparkle(c, (i * 277 + 90) % 1000 + 40, (i * 419 + 300) % 1500 + 60, 10 + (i % 3) * 6, 70)


def dots(c, n):
    for i in range(6): rr(c, 60 + i * 66, 1556, 54, 14, 7, P(GOLD if i < n else '#ffffff', 255 if i < n else 70))


def panel(c, side, label, sub, kind=None, draw=None):
    x = 50 if side == 0 else 555; w = 475; cols = A_COL if side == 0 else B_COL
    c.save(); c.rotate(-1.5 if side == 0 else 1.5, x + w / 2, PY + PH / 2)
    rr(c, x + 6, PY + 16, w, PH, 48, P('#000000', 110, blur=24)); rr(c, x, PY, w, PH, 48, grad(x, PY, x + w, PY + PH, cols)); rr(c, x + 7, PY + 7, w - 14, PH - 14, 42, P('#ffffff', 70, stroke=5))
    cx = x + w / 2
    c.drawCircle(x + 78, PY + 82, 50, P('#ffffff')); text(c, 'AB'[side], x + 78, PY + 104, 62, cols[1], 900, 'c')
    if draw: draw(c, cx, PY + 360)
    else:
        c.drawCircle(cx, PY + 340, 150, P('#000000', 60, blur=16)); c.drawCircle(cx, PY + 332, 150, P('#ffffff')); icon(c, kind, cx, PY + 332, 170, cols[1])
    ls = wrap(label, fit(max(label.split(), key=len), 84, w - 70), 900, w - 60); size = fit(max(ls, key=lambda s: tw(s, 84, 900)), 84, w - 60)
    y0 = PY + 600 - (len(ls) - 1) * size * .5
    for i, ln in enumerate(ls): text(c, ln, cx, y0 + i * size * 1.04, size, '#ffffff', 900, 'c', shadow=.3)
    for i, ln in enumerate(wrap(sub, 38, 800, w - 70)): text(c, ln, cx, PY + 728 + i * 48, 38, '#ffffff', 800, 'c', a=225)
    c.restore()


def orb(c):
    c.drawCircle(540, PY + PH / 2 + 8, 82, P('#000000', 110, blur=16)); c.drawCircle(540, PY + PH / 2, 82, P('#ffffff')); c.drawCircle(540, PY + PH / 2, 70, P(GOLD))
    text(c, 'OR', 540, PY + PH / 2 + 22, 62, INK, 900, 'c')


def s_cover(c):
    back(c); brand_bar(c)
    title2(c, 'This or that.', 'ER edition.', 372, size=136, sub_size=110)
    def q(col):
        return lambda c, cx, cy: text(c, '?', cx, cy + 110, 360, '#ffffff', 900, 'c', a=235, shadow=.25)
    panel(c, 0, 'THIS', '4 rounds.', draw=q(0)); panel(c, 1, 'THAT', 'Comment your picks.', draw=q(1)); orb(c)
    dots(c, 1); swipe(c, 720, 1540)


def rnd(n, a, b):
    def f(c):
        back(c); brand_bar(c)
        title2(c, 'This or that.', f'Round {n} of 4.', 366, size=104, sub_size=92, top_col='#ffffff', col=GOLD)
        panel(c, 0, *a); panel(c, 1, *b); orb(c)
        dots(c, n + 1); swipe(c, 720, 1540)
    return f


def s_end(c):
    back(c); brand_bar(c)
    title2(c, 'Comment your 4 picks.', 'A or B, four times.', 366, size=100, sub_size=84)
    rr(c, 66, PY + 16, 960, 550, 48, P('#000000', 110, blur=24)); rr(c, 60, PY, 960, 550, 48, P('#ffffff'))
    text(c, 'MY PICKS', 540, PY + 76, 40, '#5b7083', 900, 'c')
    for i, ch in enumerate('ABBA'):
        x = 120 + i * 215; cols = A_COL if ch == 'A' else B_COL
        rr(c, x, PY + 104, 195, 210, 36, grad(x, PY + 104, x + 195, PY + 314, cols)); text(c, ch, x + 97, PY + 262, 150, '#ffffff', 900, 'c')
        text(c, str(i + 1), x + 97, PY + 362, 38, '#8a9bab', 900, 'c')
    text(c, 'Then play it for real:', 540, PY + 438, 44, '#33475b', 800, 'c')
    text(c, '163 patients. 4 modes. 5 ranks.', 540, PY + 506, 58, INK, 900, 'c')
    doctor(c, 200, 1476, .5, 'intern', 1.0, la=10, ra=-150, mood='happy'); doctor(c, 880, 1476, .5, 'director', 1.0, la=10, ra=-12)
    text(c, 'Dr John Smith', 540, 1290, 46, '#ffffff', 900, 'c')
    text(c, 'Intern', 392, 1368, 40, '#bfe9e4', 900, 'c'); text(c, 'ED Director', 690, 1368, 40, GOLD, 900, 'c')
    c.drawLine(470, 1354, 540, 1354, P('#ffffff', stroke=7)); c.drawLine(520, 1338, 542, 1354, P('#ffffff', stroke=7)); c.drawLine(520, 1370, 542, 1354, P('#ffffff', stroke=7))
    rr(c, 60, 1500 + 8, 960, 110, 55, P('#000000', 80, blur=16)); rr(c, 60, 1500, 960, 110, 55, P(TEAL)); text(c, 'Play free at bedsidebay.com', 540, 1574, 56, '#ffffff', 900, 'c')


def slides():
    return [s_cover,
            rnd(1, ('Career', 'Intern to ED Director.', 'career'), ('Quick shift', 'In and out.', 'shift')),
            rnd(2, ('Case practice', 'Mode 3 of 4.', 'practice'), ('First aid', 'Mode 4 of 4.', 'firstaid')),
            rnd(3, ('Talk first', 'Take the history.', 'talk'), ('Examine first', 'Find the signs.', 'examine')),
            rnd(4, ('Tests', 'Order what matters.', 'tests'), ('Treat', 'Act before it gets worse.', 'treat')), s_end]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
