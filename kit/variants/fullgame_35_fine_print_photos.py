"""Full Game photo set 35 — "Read the fine print before you run an ER." The game as an employment contract for
Dr John Smith, one clause per slide on a paper page with a picture: slide 1 the cover page (4 clauses, swipe);
clause 1: you will see 163 patients; clause 2: you get 4 moves per patient (Talk, Examine, Tests, Treat); clause 3:
nobody will tell you the diagnosis; clause 4: you start as an Intern, 5 ranks to ED Director; slide 6: sign here,
comment "I accept", Play free at bedsidebay.com. Only facts listed in CLAUDE.md.
Usage: python3 fullgame_35_fine_print_photos.py <prefix> [sheet.jpg]"""
from common import *
import json, case
from case_parts import COLS
from fullgame_02 import OUT

CASES = json.load(open(os.path.join(KIT, 'cases.json')))
PX, PY, PW, PH = 80, 590, 920, 860
RED, GREY = '#b3261e', '#6b7a88'


def desk(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#5a3a22', '#2a1a0e']))
    for i in range(14): c.drawLine(0, 40 + i * 150, W, 90 + i * 150, P('#000000', 26, stroke=5, cap=False))
    c.drawCircle(540, 900, 700, P('#ffd98a', 40, blur=160))


def paper(c, n=None, rot=-1.5):
    c.rotate(rot, 540, 1000)
    rr(c, PX + 10, PY + 18, PW, PH, 10, P('#000000', 110, blur=24)); rr(c, PX, PY, PW, PH, 10, P('#fffbe9'))
    c.drawRect(skia.Rect.MakeXYWH(PX, PY, PW, 14), P(TEAL_D))
    text(c, 'EMPLOYMENT CONTRACT  ·  DR JOHN SMITH', PX + 50, PY + 78, 30, GREY, 800)
    c.drawLine(PX + 50, PY + 104, PX + PW - 50, PY + 104, P('#d8cfb4', stroke=3, cap=False))
    if n: text(c, f'CLAUSE {n} OF 4', PX + 50, PY + 172, 44, RED, 900)
    c.drawLine(PX + 50, PY + PH - 130, PX + PW - 50, PY + PH - 130, P('#d8cfb4', stroke=3, cap=False))
    text(c, 'Initial here:', PX + 50, PY + PH - 56, 36, GREY, 800)
    c.drawLine(PX + 280, PY + PH - 46, PX + 520, PY + PH - 46, P(INK, stroke=3, cap=False))
    if n:
        c.save(); c.translate(PX + 400, PY + PH - 60); c.skew(-.3, 0); c.rotate(-6); text(c, 'J.S.', 0, 0, 70, '#2747a6', 700, 'c'); c.restore()


def dots(c, n):
    for i in range(6): rr(c, 60 + i * 66, 1556, 54, 14, 7, P(GOLD if i < n else '#ffffff', 255 if i < n else 70))


def s_cover(c):
    desk(c); brand_bar(c)
    title2(c, 'Read the fine print', 'before you run an ER.', 356, size=100, sub_size=92)
    c.save(); paper(c)
    text(c, 'This contract is between', PX + PW / 2, PY + 230, 44, GREY, 700, 'c')
    text(c, 'YOU', PX + PW / 2, PY + 400, 190, INK, 900, 'c'); text(c, 'and one emergency room.', PX + PW / 2, PY + 480, 50, INK, 800, 'c')
    rr(c, PX + 230, PY + 540, 460, 110, 55, P(RED)); text(c, '4 clauses', PX + PW / 2, PY + 616, 64, '#ffffff', 900, 'c')
    for i in range(3): c.drawLine(PX + 90, PY + 690 + i * 14 * 0 + i * 12, PX + PW - 90 - i * 120, PY + 690 + i * 12, P('#b9b29a', stroke=4, cap=False))
    c.restore()
    doctor(c, 930, 1486, .5, 'intern', 1.0, mood='tired')
    dots(c, 1); swipe(c, 720, 1540)


def clause(n, big, line, art):
    def f(c):
        desk(c); brand_bar(c)
        title2(c, 'The fine print.', f'Clause {n}.', 356, size=92, sub_size=100, top_col='#ffffff', col=GOLD)
        c.save(); paper(c, n)
        text(c, big, PX + 50, PY + 300, fit(big, 120, PW - 100), INK, 900)
        for i, ln in enumerate(wrap(line, 46, 800, PW - 100)): text(c, ln, PX + 50, PY + 370 + i * 58, 46, '#33475b', 800)
        art(c); c.restore()
        dots(c, n + 1); swipe(c, 720, 1540)
    return f


def a_patients(c):
    for i in range(12):
        K = CASES[i]; x = PX + 110 + (i % 6) * 140; y = PY + 500 + (i // 6) * 112
        face(c, x, y, 50, K['skin'], K['hair'], K['style'], 'pain', i * .7)
    text(c, '+ 151 more', PX + PW - 60, PY + 716, 34, RED, 900, 'r')


def a_moves(c):
    for i, (ic, lab, _) in enumerate(case.TILES):
        x = PX + 150 + i * 206; c.drawCircle(x, PY + 540, 78, P(COLS[i])); icon(c, ic, x, PY + 540, 92, '#ffffff'); text(c, lab, x, PY + 670, 42, INK, 900, 'c')


def a_none(c):
    rr(c, PX + 50, PY + 470, PW - 100, 200, 26, P('#fff3d1')); rr(c, PX + 50, PY + 470, PW - 100, 200, 26, P('#d99a1f', stroke=8))
    text(c, 'Diagnosis:', PX + 90, PY + 596, 64, RED, 900); text(c, '?  ?  ?', PX + 620, PY + 606, 100, '#d99a1f', 900, 'c')


def a_ranks(c):
    for i in range(5):
        x = PX + 60 + i * 164; top = PY + 660 - i * 34
        rr(c, x, top, 150, PY + 716 - top, 8, P(GOLD if i == 4 else TEAL)); text(c, RANKS[i], x + 75, top + 34, 21, INK if i == 4 else '#ffffff', 900, 'c')
        doctor(c, x + 75, top + 2, .25, OUT[i], 1.0 + i, mood='tired' if i == 0 else 'happy', ra=-150 if i == 4 else -12)


def s_sign(c):
    desk(c); brand_bar(c)
    title2(c, 'Still want the job?', 'Sign here.', 356, size=96, sub_size=120, top_col='#ffffff', col=GOLD)
    c.save(); paper(c)
    for i, ln in enumerate(['163 patients.', '4 moves each.', 'No diagnosis given.', '5 ranks to climb.']):
        c.drawCircle(PX + 84, PY + 190 + i * 84, 24, P(TEAL)); check(c, PX + 84, PY + 190 + i * 84, 12, '#ffffff', 6); text(c, ln, PX + 130, PY + 208 + i * 84, 54, INK, 900)
    text(c, 'x', PX + 60, PY + 596, 80, RED, 900); c.drawLine(PX + 130, PY + 600, PX + PW - 60, PY + 600, P(INK, stroke=4, cap=False))
    rr(c, PX + 150, PY + 500, 560, 80, 12, P('#ffe97a', 200)); text(c, 'Comment “I accept”', PX + 430, PY + 558, 52, INK, 900, 'c')
    c.restore()
    rr(c, 60, 1500 + 8, 960, 110, 55, P('#000000', 80, blur=16)); rr(c, 60, 1500, 960, 110, 55, P(TEAL)); text(c, 'Play free at bedsidebay.com', 540, 1574, 56, '#ffffff', 900, 'c')


def slides():
    return [s_cover, clause(1, '163 patients.', 'You will see every one of them. They are already waiting.', a_patients),
            clause(2, '4 moves per patient.', 'Talk, Examine, Tests and Treat. That is all you get.', a_moves),
            clause(3, 'No hints.', 'Nobody will tell you the diagnosis. That part is your job.', a_none),
            clause(4, '5 ranks.', 'Start as an Intern. End as ED Director.', a_ranks), s_sign]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
