"""Full Game photo set 21 — "5 things nobody tells you before Day 1 in the ER." The whole game as a five-item list,
one illustrated place per slide with Dr John Smith in it and a big n/5 marker. 1: the waiting room (163 patients are
waiting). 2: a curtained bay with the chart board (nobody tells you the diagnosis). 3: Dr John Smith with the four
moves round him (Talk, Examine, Tests, Treat). 4: a ladder with five rungs (you start as an Intern, five ranks to
ED Director). 5: a signpost with four arrows (four ways to play, start with Career). End card.
Only facts listed in CLAUDE.md.
Usage: python3 fullgame_21_five_things_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
import json
from case import RED

CASES = json.load(open(os.path.join(KIT, 'cases.json')))


def marker(c, n, x, y, r=84):
    c.drawCircle(x + 4, y + 8, r, P('#000000', 90, blur=14)); c.drawCircle(x, y, r, P(GOLD)); c.drawCircle(x, y, r - 10, P('#ffffff', 110, stroke=4))
    wn = tw(str(n), r * 1.15, 900); ws = tw('/5', r * .62, 900); x0 = x - (wn + ws) / 2
    text(c, str(n), x0, y + r * .4, r * 1.15, INK, 900); text(c, '/5', x0 + wn, y + r * .4, r * .62, INK, 900)


def head(c, n, l1, l2):
    """Slides 2-5: n/5 marker, the small lead-in and the two-line thing."""
    brand_bar(c); marker(c, n, 150, 404)
    text(c, 'NOBODY TELLS YOU:', 264, 328, 30, '#ffffff', 900, a=210)
    text(c, l1, 262, 408, fit(l1, 84, 740), GOLD, 900, shadow=.35); text(c, l2, 262, 478, fit(l2, 58, 740), '#ffffff', 900, shadow=.35)


def backdrop(c, cols, floor, fy=1300):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, fy, cols))
    c.drawRect(skia.Rect.MakeLTRB(0, fy, W, H), P(floor)); c.drawRect(skia.Rect.MakeXYWH(0, fy, W, 12), P('#000000', 50))


def swipe_w(c):
    rr(c, 640, 1524, 300, 76, 38, P('#000000', 80, blur=12)); swipe(c, 640, 1516)


# ---------------------------------------------------------------- 1: hook + the waiting room
def s_wait(c, t=1.0):
    backdrop(c, ['#0d1f36', '#14365a'], '#0b1826', 1290)
    brand_bar(c)
    title2(c, '5 things nobody tells you', 'before Day 1 in the ER.', 356, size=92, sub_size=84)
    marker(c, 1, 140, 612, 70)
    s = '163 patients are waiting.'; text(c, s, 236, 636, fit(s, 68, 800), '#ffffff', 900, shadow=.35)
    rr(c, 70, 730, 520, 150, 22, P('#05090e')); rr(c, 70, 730, 520, 150, 22, P('#33475b', stroke=6))                    # the waiting-room display
    text(c, 'NOW WAITING', 100, 786, 34, '#ff7a70', 900); text(c, '163', 560, 856, 110, '#ff5a50', 900, 'r')
    text(c, 'patients', 100, 850, 44, '#ffffff', 800)
    rr(c, 660, 730, 350, 96, 16, P('#12a394')); text(c, 'WAITING ROOM', 835, 792, 38, '#ffffff', 900, 'c')
    n = 0
    for r in range(2):
        for q in range(5):
            cx = 122 + q * 148 + r * 30; cy = 1010 + r * 176
            rr(c, cx - 66, cy + 34, 132, 50, 16, P('#33506e')); rr(c, cx - 58, cy + 80, 14, 40, 4, P('#22384f')); rr(c, cx + 44, cy + 80, 14, 40, 4, P('#22384f'))
            K = CASES[(n * 7 + 3) % len(CASES)]; face(c, cx, cy, 64, K['skin'], K['hair'], K['style'], 'pain' if n % 3 == 0 else 'ok', t + n); n += 1
    pill(c, 330, 1372, f'+{163 - n} more behind them', GOLD, INK, 42)
    doctor(c, 922, 1470, .66, 'intern', t, la=10, ra=-12, mood='tired')
    bx, by = 810, 950
    rr(c, bx, by, 230, 84, 42, P('#ffffff')); tl = skia.Path(); tl.moveTo(bx + 90, by + 80); tl.lineTo(bx + 110, by + 116); tl.lineTo(bx + 140, by + 80); tl.close(); c.drawPath(tl, P('#ffffff'))
    text(c, 'All mine?', bx + 115, by + 56, 40, INK, 900, 'c')
    swipe_w(c)


# ---------------------------------------------------------------- 2: the bay
def s_dx(c, t=1.0):
    backdrop(c, ['#0b3b3f', '#0f5a58'], '#0a2a2e', 1250)
    for i in range(12):                                                                                                 # bay curtain
        x = i * 92; c.drawRect(skia.Rect.MakeXYWH(x, 600, 92, 650), grad(x, 0, x + 92, 0, ['#178f88', '#1fb3a6', '#178f88']))
    c.drawRect(skia.Rect.MakeXYWH(0, 584, W, 20), P('#c9d2da'))
    for i in range(12): c.drawCircle(46 + i * 92, 606, 12, P('#e9edf1'))
    head(c, 2, 'the diagnosis.', 'You have to find it yourself.')
    bx, by, bw, bh = 300, 660, 440, 330                                                                                 # chart board over the bed
    rr(c, bx + 6, by + 12, bw, bh, 22, P('#000000', 90, blur=16)); rr(c, bx, by, bw, bh, 22, P('#ffffff')); rr(c, bx, by, bw, 64, 22, P(INK)); c.drawRect(skia.Rect.MakeXYWH(bx, by + 40, bw, 24), P(INK))
    text(c, 'BAY 3', bx + 24, by + 46, 34, '#ffffff', 900)
    for j, (lab, ok) in enumerate((('Name', 1), ('Age', 1), ('Problem', 1), ('Diagnosis', 0))):
        y = by + 112 + j * 62
        if not ok: rr(c, bx + 12, y - 44, bw - 24, 60, 12, P('#fde3e4'))
        text(c, lab, bx + 28, y, 40, INK if ok else RED, 900)
        if ok: c.drawCircle(bx + bw - 50, y - 14, 22, P('#3aa76d')); check(c, bx + bw - 50, y - 13, 11, '#ffffff', 6)
        else: text(c, '? ? ?', bx + bw - 28, y, 44, RED, 900, 'r')
    rr(c, 50, 1010, 60, 250, 14, P('#c9d2da'))                                                                          # bed
    rr(c, 70, 1120, 640, 110, 24, P('#ffffff')); rr(c, 70, 1120, 640, 110, 24, P('#9fb2c2', stroke=5))
    rr(c, 96, 1066, 200, 80, 30, P('#eef2f6')); rr(c, 290, 1082, 420, 120, 30, P('#8ec6ea')); rr(c, 290, 1082, 420, 34, 16, P('#b9dcf2'))
    for lx in (110, 660): rr(c, lx, 1230, 26, 70, 6, P('#8a9bab'))
    K = CASES[5]; face(c, 196, 1040, 92, K['skin'], K['hair'], K['style'], 'pain', t)
    doctor(c, 890, 1440, .74, 'intern', t, la=10, ra=-12, mood='ok', flip=True)
    c.drawCircle(820, 950, 16, P('#ffffff')); c.drawCircle(846, 900, 24, P('#ffffff'))                                 # thought bubble
    c.drawOval(skia.Rect.MakeXYWH(756, 690, 280, 180), P('#ffffff')); text(c, '???', 896, 812, 96, RED, 900, 'c')
    pill(c, 330, 1400, 'The game hides it.', GOLD, INK, 44)
    swipe_w(c)


# ---------------------------------------------------------------- 3: the four moves
MOVES = [('talk', 'Talk', TEAL), ('examine', 'Examine', '#3a8fd6'), ('tests', 'Tests', '#8a63d2'), ('treat', 'Treat', RED)]


def s_moves(c, t=1.0):
    backdrop(c, ['#12305c', '#1c4f8c'], '#0d2244', 1420)
    c.drawCircle(540, 1040, 330, P('#ffffff', 26, blur=90))
    head(c, 3, 'you get four moves.', 'Talk. Examine. Tests. Treat.')
    pos = [(200, 760), (880, 760), (200, 1090), (880, 1090)]
    for (x, y) in pos: c.drawLine(540, 1060, x, y, P('#ffffff', 70, stroke=8))
    doctor(c, 540, 1420, .98, 'intern', t, la=44, ra=-44, mood='happy')
    for i, ((ic, lab, col), (x, y)) in enumerate(zip(MOVES, pos)):
        c.drawCircle(x + 4, y + 10, 112, P('#000000', 90, blur=14)); c.drawCircle(x, y, 112, P('#ffffff')); c.drawCircle(x, y, 96, P(col)); icon(c, ic, x, y, 112)
        c.drawCircle(x - 84, y - 84, 34, P(GOLD)); text(c, str(i + 1), x - 84, y - 68, 44, INK, 900, 'c')
        pill(c, x, y + 150, lab, '#ffffff', INK, 44)
    pill(c, 540, 640, 'EVERY PATIENT', GOLD, INK, 40)
    swipe_w(c)


# ---------------------------------------------------------------- 4: the ladder
OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']


def s_ranks(c, t=1.0):
    backdrop(c, ['#2a1c5e', '#4a2f8f'], '#1c1340', 1440)
    head(c, 4, 'you start as an Intern.', 'Five ranks to ED Director.')
    for x in (120, 590): rr(c, x, 580, 30, 870, 12, P('#c9a15a')); rr(c, x + 4, 580, 8, 870, 4, P('#ffffff', 70))
    c.drawCircle(370, 664, 250, P(GOLD, 70, blur=70))
    for i in range(5):
        y = 1340 - i * 170; top = i == 4; me = i == 0
        if me: rr(c, 92, y - 62, 556, 124, 26, P(TEAL, 220, blur=18))
        rr(c, 104, y - 44, 532, 100, 20, P('#000000', 70)); rr(c, 104, y - 50, 532, 100, 20, P(GOLD if top else '#ffffff'))
        c.drawCircle(164, y, 34, P(INK)); text(c, str(i + 1), 164, y + 15, 42, GOLD if top else '#ffffff', 900, 'c')
        text(c, RANKS[i], 216, y + 18, 52, INK, 900)
        if me: w = tw('DAY 1', 28, 900) + 36; rr(c, 620 - w, y - 26, w, 52, 26, P(TEAL_D)); text(c, 'DAY 1', 620 - w / 2, y + 10, 28, '#ffffff', 900, 'c')
    for j in range(6):
        a = j * math.pi / 3 + .4; sparkle(c, 370 + math.cos(a) * 300, 660 + math.sin(a) * 96, 24 + 8 * (j % 2), 255, '#fff6d8')
    doctor(c, 850, 1440, .86, 'intern', t, la=10, ra=-158, mood='ok', flip=True)
    pill(c, 850, 870, 'YOU', RED, '#ffffff', 44)
    ar = skia.Path(); ar.moveTo(720, 1340); ar.lineTo(664, 1340); ar.moveTo(664, 1340); ar.lineTo(688, 1318); ar.moveTo(664, 1340); ar.lineTo(688, 1362)
    c.drawPath(ar, P('#ffffff', stroke=10))
    swipe_w(c)


# ---------------------------------------------------------------- 5: the signpost
SIGNS = [('career', 'Career', GOLD, INK, 640, 170), ('shift', 'Quick shift', TEAL, '#ffffff', 540, 124), ('practice', 'Case practice', '#3a8fd6', '#ffffff', 500, 124),
         ('firstaid', 'First aid', RED, '#ffffff', 440, 124)]


def s_modes(c, t=1.0):
    backdrop(c, ['#0f4a44', '#167a6c'], '#0b322e', 1440)
    c.drawCircle(860, 700, 300, P('#ffe7a0', 40, blur=90))
    head(c, 5, 'there are 4 ways to play.', 'Start with Career.')
    rr(c, 96, 580, 36, 880, 10, P('#8a9bab')); rr(c, 102, 580, 10, 880, 4, P('#ffffff', 90)); c.drawOval(skia.Rect.MakeXYWH(40, 1424, 150, 34), P('#000000', 80, blur=8))
    y = 620
    for i, (ic, lab, col, fg, ln, h) in enumerate(SIGNS):
        p = skia.Path(); p.moveTo(70, y); p.lineTo(70 + ln, y); p.lineTo(70 + ln + h * .45, y + h / 2); p.lineTo(70 + ln, y + h); p.lineTo(70, y + h); p.close()
        c.save(); c.translate(6, 12); c.drawPath(p, P('#000000', 90, blur=12)); c.restore(); c.drawPath(p, P(col)); c.drawPath(p, P('#ffffff', 150, stroke=5))
        r = h * .36; c.drawCircle(70 + 30 + r, y + h / 2, r, P(INK if i == 0 else '#ffffff', 255 if i == 0 else 60)); icon(c, ic, 70 + 30 + r, y + h / 2, r * 1.25, GOLD if i == 0 else '#ffffff')
        sz = 92 if i == 0 else fit(lab, 58, ln - r * 2 - 70)
        text(c, lab, 70 + 54 + r * 2, y + h / 2 + sz * .34, sz, fg, 900)
        c.drawCircle(84, y + h / 2, 9, P('#33475b'));
        if i == 0: pill(c, 640, y - 4, 'START HERE', INK, '#ffffff', 34)
        y += h + (56 if i == 0 else 44)
    doctor(c, 900, 1440, .7, 'intern', t, la=10, ra=-150, mood='happy', flip=True)
    swipe_w(c)


def slides():
    return [s_wait, s_dx, s_moves, s_ranks, s_modes, lambda c: cta2('Now you know.', 'Day 1 starts when you do.')(c, 2.5)]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
