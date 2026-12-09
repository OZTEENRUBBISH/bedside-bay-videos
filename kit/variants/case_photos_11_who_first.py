"""Case photo set 11 — "3 patients. All Triage 2. Who do you see first?" A question put to the viewer on slide 1 (the 7 Dec
review found photo sets that ask something do best): three real patients wait as numbered cards, all with the same
triage number, and the viewer comments 1, 2 or 3. No answer is given. Slide 2 follows the featured patient (the middle
card): name, age, problem, triage, level. Slide 3: the patient's own words, giant, on a gold slide. Slide 4: the other
two are still waiting, each with their own words, and nobody tells you the diagnosis for any of them. Slide 5: every
patient gets the same four moves. Slide 6 is the end card. Everything about the patients is copied from cases.json.
Never reveals or hints at a diagnosis.
Usage: python3 case_photos_11_who_first.py <featured-id> <other-id> <other-id> <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... -6.jpg"""
from common import *
import case
from case import bg, card, chip, TRI, RED, TILES

GREY = '#5b7083'
COLS = [TEAL, '#3a8fd6', '#8a63d2', RED]


def progress(c, n, x=60, y=1570):
    for i in range(5):
        rr(c, x + i * 64, y - 10, 50, 20, 10, P(GOLD if i < n else '#ffffff', 255 if i < n else 80))


def gold(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#ffd15c', '#f5a524']))
    for i in range(14):
        a = i * math.pi / 7 + .3; pth = skia.Path(); pth.moveTo(540, 900)
        pth.lineTo(540 + math.cos(a) * 2400, 900 + math.sin(a) * 2400); pth.lineTo(540 + math.cos(a + .11) * 2400, 900 + math.sin(a + .11) * 2400); pth.close()
        c.drawPath(pth, P('#ffffff', 26))


def num(c, x, y, n, r=52, on=False):
    c.drawCircle(x, y + 5, r, P('#000000', 60, blur=8)); c.drawCircle(x, y, r, P(GOLD if on else INK))
    text(c, str(n), x, y + r * .36, r * 1.1, INK if on else GOLD, 900, 'c')


def row(c, K, n, y, t, on=False, h=236):
    """One waiting patient: number, face, name and age, problem and triage chips."""
    card(c, 60, y, 960, h, 44)
    if on: rr(c, 60, y, 960, h, 44, P(GOLD, stroke=12))
    num(c, 140, y + h / 2, n, on=on)
    face(c, 300, y + h / 2, 86, K['skin'], K['hair'], K['style'], 'pain', t + n)
    nm = f"{K['name']}, {K['age']}"; text(c, nm, 420, y + 98, fit(nm, 58, 560), INK, 900)
    x = 420 + chip(c, 420, y + 128, K['problem'], '#e2f4f1', TEAL_D, 36) + 14
    chip(c, x, y + 128, f"Triage {K['triage']}", TRI[K['triage']], INK if K['triage'] == 3 else '#ffffff', 36)


def p_hook(P3):
    def f(c, t=1.2):
        bg(c, t); brand_bar(c)
        same = len({k['triage'] for k in P3}) == 1
        title2(c, f"3 patients. All Triage {P3[0]['triage']}." if same else '3 patients. 1 of you.', 'Who do you see first?', 372, size=92, sub_size=96)
        for i, K in enumerate(P3): row(c, K, i + 1, 560 + i * 262, t)
        pill(c, 540, 1420, 'Comment 1, 2 or 3', GOLD, INK, 56)
        text(c, 'You’re Dr John Smith.', 60, 1520, 40, '#ffffff', 900, shadow=.35)
        progress(c, 1); swipe(c, 720, 1540)
    return f


def p_meet(P3):
    K = P3[1]
    def f(c, t=2.0):
        bg(c, t); brand_bar(c); tc = TRI[K['triage']]
        title2(c, 'Say you pick number 2.', f"{K['name']}, {K['age']}.", 376, size=84, sub_size=104, top_col='#ffffff', col=GOLD)
        card(c, 60, 580, 960, 640, 48)
        num(c, 150, 670, 2, 56, on=True)
        c.drawCircle(540, 800, 196, P(tc, 90, stroke=10)); face(c, 540, 800, 170, K['skin'], K['hair'], K['style'], 'pain', t)
        labs = [(K['problem'], '#e2f4f1', TEAL_D), (f"Triage {K['triage']}", tc, INK if K['triage'] == 3 else '#ffffff'), (f"Level: {K['level']}", '#eef2f6', GREY)]
        tot = sum(tw(l, 44) + 44 for l, _, _ in labs) + 28; x = 540 - tot / 2
        for l, b, fg in labs: x += chip(c, x, 1050, l, b, fg, 44) + 14
        text(c, 'That’s everything on the card.', 540, 1180, 40, GREY, 800, 'c')
        doctor(c, 870, 1560, .5, 'resident', t, la=10, ra=-12, mood='ok', flip=True)
        text(c, 'So you ask what happened.', 60, 1330, 54, '#ffffff', 900, shadow=.35)
        text(c, 'Dr John Smith, on shift', 60, 1392, 38, '#bfe9e4', 800)
        progress(c, 2); swipe(c, 60, 1440)
    return f


def p_quote(P3):
    K = P3[1]; first = K['name'].split()[0]
    def f(c, t=1.0):
        gold(c); brand_bar(c)
        text(c, f'{first} says:', 76, 400, 80, INK, 900)
        q = '“' + K['quote'] + '”'; size = 150; lines = wrap(q, size, 900, 930)
        while len(lines) > 5 or max(tw(l, size, 900) for l in lines) > 930: size -= 4; lines = wrap(q, size, 900, 930)
        for i, ln in enumerate(lines): text(c, ln, 76, 560 + i * size * 1.08, size, INK, 900)
        y = 560 + (len(lines) - 1) * size * 1.08 + 90
        c.drawCircle(190, 1380, 130, P('#000000', 60, blur=16)); face(c, 190, 1370, 124, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, f"{K['name']}, {K['age']}", 346, 1360, 56, INK, 900); text(c, f"{K['problem']}  ·  Triage {K['triage']}", 348, 1416, 40, '#6b4a00', 800)
        for i in range(5): rr(c, 60 + i * 64, 1560, 50, 20, 10, P(INK, 255 if i < 3 else 60))
        rr(c, 720, 1540, 300, 76, 38, P(INK)); text(c, 'Swipe  >', 870, 1592, 40, '#ffffff', 900, 'c')
    return f


def p_waiting(P3):
    def f(c, t=1.6):
        bg(c, t); brand_bar(c)
        title2(c, 'Meanwhile, 1 and 3', 'are still waiting.', 376, size=100, sub_size=100, top_col='#ffffff', col=GOLD)
        for j, (n, K) in enumerate(((1, P3[0]), (3, P3[2]))):
            y = 580 + j * 350
            card(c, 60, y, 960, 320, 44); num(c, 140, y + 96, n, 46)
            face(c, 280, y + 96, 70, K['skin'], K['hair'], K['style'], 'pain', t + n)
            nm = f"{K['name']}, {K['age']}"; text(c, nm, 376, y + 86, fit(nm, 50, 400), INK, 900)
            text(c, f"{K['problem']}  ·  Triage {K['triage']}", 378, y + 134, 34, GREY, 800)
            q = '“' + K['quote'] + '”'; size = 44; lines = wrap(q, size, 800, 870)
            while len(lines) > 2: size -= 2; lines = wrap(q, size, 800, 870)
            for i, ln in enumerate(lines): text(c, ln, 104, y + 222 + i * size * 1.22, size, INK, 800)
        c.save(); c.rotate(-2, 540, 1380)
        rr(c, 90, 1296 + 10, 900, 176, 30, P('#000000', 90, blur=18)); rr(c, 90, 1296, 900, 176, 30, P('#ffffff')); rr(c, 104, 1310, 872, 148, 20, P(RED, stroke=8))
        text(c, 'DIAGNOSIS: NOT GIVEN', 540, 1378, 60, RED, 900, 'c'); text(c, 'for any of the three', 540, 1432, 40, INK, 800, 'c'); c.restore()
        progress(c, 4); swipe(c, 720, 1540)
    return f


def p_moves(P3):
    def f(c, t=1.0):
        bg(c, t); brand_bar(c)
        title2(c, 'Every patient gets', 'the same 4 moves.', 376, size=100, sub_size=100, top_col='#ffffff', col=GOLD)
        for i, (ic, lab, sub) in enumerate(TILES):
            y = 580 + i * 196
            rr(c, 60, y + 10, 700, 172, 40, P('#000000', 90, blur=18)); rr(c, 60, y, 700, 172, 40, P('#ffffff'))
            c.drawCircle(150, y + 86, 58, P(COLS[i])); icon(c, ic, 150, y + 86, 70, '#ffffff')
            text(c, lab, 236, y + 84, 62, INK, 900); text(c, sub, 238, y + 132, 32, GREY, 700)
            c.drawCircle(710, y + 44, 28, P(INK)); text(c, str(i + 1), 710, y + 57, 34, '#ffffff', 900, 'c')
        c.drawCircle(900, 1180, 220, P(TEAL, 40, blur=80))
        doctor(c, 900, 1370, .62, 'resident', t, la=10, ra=-150, mood='happy')
        text(c, 'Then the next one walks in.', 60, 1436, 52, '#ffffff', 900, shadow=.35)
        progress(c, 5); swipe(c, 720, 1540)
    return f


def slides(a, b, d):
    allk = {k['id']: k for k in case.json.load(open(os.path.join(KIT, 'cases.json')))}
    P3 = [allk[b], allk[a], allk[d]]                      # the featured patient is card 2
    end = cta2('All three are waiting.', 'Who’s first, Dr John Smith?')
    ps = [p(P3) for p in (p_hook, p_meet, p_quote, p_waiting, p_moves)]
    return P3, [(lambda c, p=p: p(c)) for p in ps] + [lambda c: end(c, 3.0)]


if __name__ == '__main__':
    P3, fns = slides(sys.argv[1], sys.argv[2], sys.argv[3]); fr = save_slides(fns, sys.argv[4])
    if len(sys.argv) > 5: contact_sheet(fr, sys.argv[5], 6)
