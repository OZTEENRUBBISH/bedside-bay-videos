"""Full Game photo set 24 — "Which doctor are you? Pick your first move." The game's four moves as a pick-one question.
Slide 1: four big cards lettered A to D (Talk, Examine, Tests, Treat) and "Comment A, B, C or D". Slides 2-5: one
full-colour slide per pick with a playful nickname (The Listener, The Detective, The Scientist, The Fixer), Dr John
Smith one rank higher on each slide. Slide 6: the twist, every patient needs all four, with the rest of the game:
163 patients, 5 ranks from Intern to ED Director, 4 ways to play starting with Career, and Play free at bedsidebay.com.
The nicknames and his speech bubbles are a playful frame, not game features. Only facts listed in CLAUDE.md.
Usage: python3 fullgame_24_which_doctor_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from case import RED, TILES

COL = [TEAL, '#3a8fd6', '#8a63d2', RED]
BG = [['#0f8f84', '#0a4f4a'], ['#2f7fc4', '#143a66'], ['#7650c0', '#33205e'], ['#d5444a', '#6a1a20']]
NICK = ['The Listener.', 'The Detective.', 'The Scientist.', 'The Fixer.']
SUB = ['You ask before you act.', 'You trust what you find.', 'You want proof.', 'You act first.']
SAY = ['So, what happened?', 'Let me take a look.', 'Let’s run some tests.', 'On it. Right now.']
OUT = ['intern', 'resident', 'surgeon', 'consultant']


def swipe_w(c, x=640):
    rr(c, x, 1524, 300, 76, 38, P('#000000', 80, blur=12)); swipe(c, x, 1516)


def badge(c, x, y, r, letter):
    c.drawCircle(x + 4, y + 8, r, P('#000000', 90, blur=14)); c.drawCircle(x, y, r, P(GOLD)); c.drawCircle(x, y, r - 9, P('#ffffff', 110, stroke=4))
    text(c, letter, x, y + r * .42, r * 1.2, INK, 900, 'c')


def s_pick(c, t=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#0d1f36', '#0e4b55']))
    c.drawCircle(540, 960, 560, P(TEAL, 30, blur=140))
    brand_bar(c)
    title2(c, 'Which doctor are you?', 'Pick your first move.', 356, size=100, sub_size=84)
    pill(c, 540, 588, 'A patient just rolled in. You go first.', '#ffffff', INK, 38)
    for i, (ic, lab, sub) in enumerate(TILES):
        x = 60 + (i % 2) * 500; y = 670 + (i // 2) * 320
        rr(c, x + 6, y + 14, 460, 290, 44, P('#000000', 100, blur=18)); rr(c, x, y, 460, 290, 44, grad(x, y, x + 460, y + 290, BG[i])); rr(c, x, y, 460, 290, 44, P('#ffffff', 200, stroke=6))
        badge(c, x + 84, y + 90, 60, 'ABCD'[i])
        c.drawCircle(x + 356, y + 96, 74, P('#ffffff', 46)); icon(c, ic, x + 356, y + 96, 96)
        text(c, lab, x + 34, y + 216, 76, '#ffffff', 900); text(c, sub, x + 36, y + 260, fit(sub, 32, 400, 800), '#ffffff', 800, a=225)
    doctor(c, 880, 1740, .62, 'intern', t, la=10, ra=-150, mood='ok', flip=True)
    pill(c, 360, 1420, 'Comment A, B, C or D', GOLD, INK, 48)
    swipe_w(c, 110)


def s_type(i):
    ic, lab, sub = TILES[i]
    def f(c, t=1.0):
        c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, BG[i]))
        for j in range(9):
            a = j * math.pi / 4.5 + .3; p = skia.Path(); p.moveTo(300, 860)
            p.lineTo(300 + math.cos(a) * 1700, 860 + math.sin(a) * 1700); p.lineTo(300 + math.cos(a + .2) * 1700, 860 + math.sin(a + .2) * 1700); p.close(); c.drawPath(p, P('#ffffff', 12))
        c.drawRect(skia.Rect.MakeLTRB(0, 1300, W, H), P('#000000', 60))
        brand_bar(c); badge(c, 150, 404, 84, 'ABCD'[i])
        text(c, f'YOU PICKED {lab.upper()}. YOU’RE:', 264, 328, 30, '#ffffff', 900, a=225)
        text(c, NICK[i], 262, 412, fit(NICK[i], 92, 760), GOLD, 900, shadow=.35); text(c, SUB[i], 262, 482, fit(SUB[i], 58, 760), '#ffffff', 900, shadow=.35)
        c.drawCircle(300, 860, 300, P('#ffffff', 40, blur=60))
        c.drawCircle(306, 874, 216, P('#000000', 90, blur=18)); c.drawCircle(300, 860, 216, P('#ffffff')); c.drawCircle(300, 860, 190, P(COL[i])); icon(c, ic, 300, 852, 220)
        pill(c, 300, 1130, f'{i + 1} of 4 moves', INK, '#ffffff', 40)
        doctor(c, 800, 1310, .92, OUT[i], t, la=10, ra=-150 if i == 3 else -24, mood='happy', flip=True)
        bw = tw(SAY[i], 44, 900) + 70; bx = min(W - 40 - bw, 800 - bw / 2)                                   # what he says
        rr(c, bx + 4, 598, bw, 96, 48, P('#000000', 80, blur=12)); rr(c, bx, 590, bw, 96, 48, P('#ffffff'))
        tl = skia.Path(); tl.moveTo(770, 682); tl.lineTo(800, 730); tl.lineTo(840, 682); tl.close(); c.drawPath(tl, P('#ffffff'))
        text(c, SAY[i], bx + bw / 2, 654, 44, INK, 900, 'c')
        rr(c, 66, 1362, 948, 120, 36, P('#000000', 90, blur=16)); rr(c, 60, 1350, 960, 120, 36, P('#ffffff'))
        s = f'{lab}: {sub.lower()}.'; text(c, s, 540, 1428, fit(s, 54, 880), INK, 900, 'c')
        swipe_w(c)
    return f


def s_twist(c, t=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W, H, [NAVY, '#0e4b55']))
    c.drawCircle(540, 700, 520, P(TEAL, 34, blur=120)); scenes._ecg(c, 0, W, 1640, t, TEAL, a=90, amp=60, w=6)
    brand_bar(c)
    title2(c, 'Plot twist:', 'every patient needs all four.', 356, size=104, sub_size=84)
    for i, (ic, lab, sub) in enumerate(TILES):
        x = 150 + i * 260
        c.drawCircle(x + 3, 696, 96, P('#000000', 90, blur=12)); c.drawCircle(x, 690, 96, P('#ffffff')); c.drawCircle(x, 690, 82, P(COL[i])); icon(c, ic, x, 686, 96)
        c.drawCircle(x - 70, 620, 30, P(GOLD)); text(c, 'ABCD'[i], x - 70, 634, 38, INK, 900, 'c')
        text(c, lab, x, 836, 40, '#ffffff', 900, 'c')
    rows = [('163', 'patients to work out'), ('5', 'ranks: Intern to ED Director'), ('4', 'ways to play. Start with Career.')]
    for j, (n, lab) in enumerate(rows):
        y = 890 + j * 128
        rr(c, 66, y + 10, 948, 108, 30, P('#000000', 80, blur=14)); rr(c, 60, y, 960, 108, 30, P('#ffffff'))
        rr(c, 60, y, 200, 108, 30, P(GOLD)); c.drawRect(skia.Rect.MakeXYWH(230, y, 30, 108), P(GOLD)); text(c, n, 160, y + 78, 72, INK, 900, 'c')
        text(c, lab, 290, y + 70, fit(lab, 46, 700), INK, 900)
    rr(c, 250, 1322, 580, 132, 66, P('#000000', 80, blur=20)); rr(c, 250, 1310, 580, 132, 66, P(TEAL)); text(c, 'Play free', 540, 1398, 66, '#ffffff', 900, 'c')
    text(c, 'bedsidebay.com', 540, 1540, 60, '#ffffff', 800, 'c')


def slides():
    return [s_pick] + [s_type(i) for i in range(4)] + [s_twist]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
