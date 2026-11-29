"""Case photo set 08 — "How urgent is this?" A guessing game on the game's Triage 1-5 scale. Quote first: slide 1 is
the patient's own words in a big speech bubble with five triage buttons marked 1 to 5 ("Guess before you swipe").
Slide 2 is who said it (name, age, problem), slide 3 reveals the triage number and the difficulty, slide 4 turns it
round: triage was the easy part, the diagnosis is locked and Dr John Smith gets four moves. Slide 5 is the end card.
Everything about the patient is copied from cases.json. Never reveals or hints at the diagnosis.
Usage: python3 case_photos_08_triage_guess.py <case-id> <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-5.jpg"""
from common import *
import case
from case import bg, TRI

GREY = '#5b7083'
MOVES = [('talk', 'Talk'), ('examine', 'Examine'), ('tests', 'Tests'), ('treat', 'Treat')]


def buttons(c, y, r=74, lit=None, q=True):
    """The five triage buttons. lit = the revealed number (others fade); q = show them as open guesses."""
    for i in range(5):
        n = i + 1; x = 140 + i * 200; on = lit is None or lit == n
        if lit == n: c.drawCircle(x, y, r + 26, P(TRI[n], 110, blur=26)); c.drawCircle(x, y, r + 14, P('#ffffff'))
        c.drawCircle(x, y + 8, r, P('#000000', 70, blur=12)); c.drawCircle(x, y, r, P(TRI[n], 255 if on else 70))
        text(c, str(n), x, y + r * .42, r * 1.2, INK if n == 3 and on else '#ffffff', 900, 'c', a=255 if on else 120)


def bubble(c, x, y, w, h, tail_x):
    rr(c, x, y + 14, w, h, 56, P('#000000', 100, blur=28))
    t = skia.Path(); t.moveTo(tail_x - 50, y + h - 6); t.lineTo(tail_x + 50, y + h - 6); t.lineTo(tail_x - 40, y + h + 84); t.close(); c.drawPath(t, P('#ffffff'))
    rr(c, x, y, w, h, 56, P('#ffffff'))


def progress(c, n, x=60, y=1556):
    for i in range(4):
        rr(c, x + i * 64, y - 10, 50, 20, 10, P(GOLD if i < n else '#ffffff', 255 if i < n else 80))


def p_hook(K):
    def f(c, t=1.2):
        bg(c, t); brand_bar(c)
        title2(c, 'How urgent is this?', 'Triage 1 to 5. Guess.', 384, size=112, sub_size=84)
        x, y, w, h = 60, 520, 960, 500
        bubble(c, x, y, w, h, 250)
        q = '“' + K['quote'] + '”'; size = 78; lines = wrap(q, size, 900, w - 120)
        while len(lines) > 4: size -= 4; lines = wrap(q, size, 900, w - 120)
        y0 = y + h / 2 - (len(lines) - 1) * size * 1.14 / 2 + size * .34
        for i, ln in enumerate(lines): text(c, ln, x + 60, y0 + i * size * 1.14, size, INK, 900)
        face(c, 170, 1190, 96, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, 'A patient just said this.', 296, 1180, 46, '#ffffff', 900, shadow=.35)
        text(c, 'Who? Swipe to meet them.', 296, 1234, 38, '#bfe9e4', 800)
        buttons(c, 1400)
        text(c, '1 = most urgent', 66, 1500, 30, '#ffffff', 800, a=220); text(c, '5 = least urgent', 1014, 1500, 30, '#ffffff', 800, 'r', a=220)
        progress(c, 1, 60, 1570); swipe(c, 720, 1530)
    return f


def p_who(K):
    def f(c, t=2.0):
        bg(c, t); brand_bar(c)
        title2(c, 'Meet the patient.', 'Changing your guess?', 384, size=112, sub_size=84)
        x, y, w, h = 90, 540, 900, 740
        rr(c, x, y + 14, w, h, 50, P('#000000', 100, blur=28)); rr(c, x, y, w, h, 50, P('#ffffff'))
        rr(c, x, y, w, 20, 10, P(TEAL))
        c.drawCircle(x + w / 2, y + 220, 172, P(TEAL, 60, blur=30))
        face(c, x + w / 2, y + 220, 150, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, K['name'], x + w / 2, y + 478, fit(K['name'], 96, w - 120), INK, 900, 'c')
        text(c, f"Age {K['age']}", x + w / 2, y + 548, 56, GREY, 800, 'c')
        text(c, 'PROBLEM', x + w / 2, y + 614, 28, GREY, 800, 'c')
        ps = fit(K['problem'], 60, w - 320); pw = tw(K['problem'], ps, 900) + 80
        rr(c, x + w / 2 - pw / 2, y + 632, pw, 92, 46, P('#e2f4f1')); text(c, K['problem'], x + w / 2, y + 678 + ps * .34, ps, TEAL_D, 900, 'c')
        buttons(c, 1400, r=60)
        text(c, 'Last chance. Lock it in.', 540, 1500, 34, '#ffffff', 800, 'c', a=230)
        progress(c, 2, 60, 1570); swipe(c, 720, 1530)
    return f


def p_reveal(K):
    def f(c, t=2.6):
        n = K['triage']; col = TRI[n]
        bg(c, t); brand_bar(c)
        title2(c, 'The answer:', f'Triage {n}.', 384, size=112, sub_size=112, top_col='#ffffff', col=GOLD)
        c.drawCircle(540, 800, 290, P(col, 90, blur=60)); c.drawCircle(540, 800, 236, P('#ffffff')); c.drawCircle(540, 800, 212, P(col))
        text(c, str(n), 540, 930, 370, INK if n == 3 else '#ffffff', 900, 'c')
        for j in range(8):
            a = j * math.pi / 4 + .3; sparkle(c, 540 + math.cos(a) * 330, 800 + math.sin(a) * 300, 22 + (j % 3) * 10, 255, '#fff6d8')
        buttons(c, 1180, r=60, lit=n)
        first = K['name'].split()[0]
        rr(c, 60, 1292 + 10, 960, 150, 40, P('#000000', 90, blur=20)); rr(c, 60, 1292, 960, 150, 40, P('#ffffff'))
        face(c, 150, 1367, 56, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, 'Did you get it?', 230, 1356, 52, INK, 900)
        text(c, f"{first}’s case is rated {K['level']}.", 230, 1410, 38, GREY, 800)
        text(c, 'That was the easy part.', 60, 1512, 40, '#ffffff', 900, shadow=.35)
        progress(c, 3, 60, 1570); swipe(c, 720, 1530)
    return f


def p_hard(K):
    def f(c, t=1.0):
        bg(c, t); brand_bar(c)
        title2(c, 'Now the hard part.', 'What’s actually wrong?', 384, size=112, sub_size=84)
        x, y, w, h = 60, 530, 960, 230
        rr(c, x, y + 14, w, h, 44, P('#000000', 100, blur=28)); rr(c, x, y, w, h, 44, P(INK)); rr(c, x + 8, y + 8, w - 16, h - 16, 38, P(GOLD, stroke=5))
        text(c, 'DIAGNOSIS', x + 60, y + 78, 36, '#bfe9e4', 900)
        text(c, '?  ?  ?', x + 60, y + 188, 120, GOLD, 900)
        lx, ly = x + w - 150, y + 126
        c.drawArc(skia.Rect.MakeXYWH(lx - 40, ly - 88, 80, 100), 180, 180, False, P(GOLD, stroke=16))
        rr(c, lx - 62, ly - 38, 124, 104, 20, P(GOLD)); c.drawCircle(lx, ly + 6, 14, P(INK)); rr(c, lx - 5, ly + 8, 10, 30, 4, P(INK))
        text(c, 'Nobody tells you. You get four moves:', 60, 846, 44, '#ffffff', 900, shadow=.35)
        for i, (ic, lab) in enumerate(MOVES):
            tx, ty = 60 + (i % 2) * 500, 880 + (i // 2) * 232
            rr(c, tx, ty + 10, 460, 200, 40, P('#000000', 90, blur=18)); rr(c, tx, ty, 460, 200, 40, P('#ffffff'))
            c.drawCircle(tx + 100, ty + 100, 62, P(TEAL)); icon(c, ic, tx + 100, ty + 100, 76, '#ffffff')
            text(c, lab, tx + 184, ty + 122, fit(lab, 62, 250), INK, 900)
            text(c, str(i + 1), tx + 420, ty + 50, 34, '#c3cfd9', 900, 'c')
        # Dr John Smith, head and shoulders in a round badge
        cx, cy, r = 170, 1470, 112
        c.drawCircle(cx, cy + 8, r + 8, P('#000000', 90, blur=18))
        clip = skia.Path(); clip.addCircle(cx, cy, r); c.save(); c.clipPath(clip, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), grad(0, cy - r, 0, cy + r, ['#dff1f4', '#9fd4cf']))
        doctor(c, cx, cy + 520, 1.0, 'resident', 1.0, la=8, ra=-8, mood='happy'); c.restore()
        c.drawCircle(cx, cy, r, P('#ffffff', stroke=10))
        text(c, 'Your call, Dr John Smith.', 310, 1452, 42, '#ffffff', 900, shadow=.35)
        swipe(c, 310, 1486)
    return f


def slides(case_id):
    K = [k for k in case.json.load(open(os.path.join(KIT, 'cases.json'))) if k['id'] == case_id][0]
    end = cta2('Triage was the easy part.', 'Now find what’s wrong.')
    return K, [lambda c: p_hook(K)(c), lambda c: p_who(K)(c), lambda c: p_reveal(K)(c), lambda c: p_hard(K)(c), lambda c: end(c, 3.0)]


if __name__ == '__main__':
    K, fns = slides(sys.argv[1]); fr = save_slides(fns, sys.argv[2])
    if len(sys.argv) > 3: contact_sheet(fr, sys.argv[3], 5)
