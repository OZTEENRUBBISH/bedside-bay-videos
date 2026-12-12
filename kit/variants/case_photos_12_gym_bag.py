"""Case photo set 12 — "Straight from the gym. Then he said this." Quote first, over a flat-lay, with a question for the
viewer (the 7 Dec review: photo sets that ask something or show a flat-lay of objects do best). Slide 1: the patient's
exact words on a big card above the things he walked in with, laid out top-down (they come from his own quote: he says
he was at the gym), and "What do you ask him first?". Slide 2: his chart on a clipboard: name, age, problem, triage,
level, and a padlocked Diagnosis row. Slide 3: he told you two things, numbered 1 and 2 in his own words: comment 1 or 2.
Slide 4: the four moves. Slide 5: he is still waiting, your move. Slide 6 is the end card.
Everything about the patient is copied from cases.json. Never reveals or hints at a diagnosis.
Usage: python3 case_photos_12_gym_bag.py <case-id> <split-word> <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... -6.jpg
(<split-word> is the word of the quote that starts part 2, e.g. "and")"""
from common import *
import case
from case import bg, card, chip, TRI, RED, TILES

GREY = '#5b7083'
COLS = [TEAL, '#3a8fd6', '#8a63d2', RED]


def progress(c, n, x=60, y=1570):
    for i in range(5):
        rr(c, x + i * 64, y - 10, 50, 20, 10, P(GOLD if i < n else '#ffffff', 255 if i < n else 80))


def quote_lines(q, size, maxw, maxl, wt=900):
    lines = wrap(q, size, wt, maxw)
    while len(lines) > maxl or max(tw(l, size, wt) for l in lines) > maxw: size -= 2; lines = wrap(q, size, wt, maxw)
    return size, lines


# ---------------------------------------------------------------- flat-lay objects (top-down)
def dumbbell(c, x, y, a=-18):
    c.save(); c.translate(x, y); c.rotate(a)
    rr(c, -110, -4, 220, 60, 20, P('#000000', 90, blur=14)); rr(c, -80, -14, 160, 28, 10, P('#c9d2da')); rr(c, -80, -4, 160, 8, 4, P('#ffffff', 120))
    for sx in (-1, 1):
        rr(c, sx * 96 - 34, -62, 68, 124, 18, P('#2f3b47')); rr(c, sx * 96 - 34, -62, 68, 30, 14, P('#4a5a6a')); rr(c, sx * 132 - 12, -44, 24, 88, 8, P('#232c36'))
    c.restore()


def trainer(c, x, y, a, col='#17b3a3'):
    c.save(); c.translate(x, y); c.rotate(a)
    rr(c, -52, -120 + 12, 112, 250, 54, P('#000000', 90, blur=14)); rr(c, -56, -124, 112, 250, 56, P('#f4f6f8')); rr(c, -46, -112, 92, 226, 46, P(col))
    c.drawOval(skia.Rect.MakeXYWH(-34, 20, 68, 88), P('#0e2a33')); rr(c, -40, -112, 80, 70, 36, P('#ffffff'))
    for j in range(4): c.drawLine(-26, -30 + j * 20, 26, -22 + j * 20, P('#ffffff', stroke=7))
    c.restore()


def towel(c, x, y, a=8):
    c.save(); c.translate(x, y); c.rotate(a)
    rr(c, -130, -66 + 12, 260, 140, 60, P('#000000', 90, blur=14)); rr(c, -130, -70, 260, 140, 62, P('#f1f5f8'))
    for j in (-1, 1): rr(c, -130 + 30, j * 40 - 8, 200, 16, 8, P('#3a8fd6'))
    c.drawCircle(-92, 0, 46, P('#dfe7ee')); c.drawCircle(-92, 0, 30, P('#f1f5f8')); c.drawCircle(-92, 0, 14, P('#dfe7ee'))
    c.restore()


def headphones(c, x, y, a=12):
    c.save(); c.translate(x, y); c.rotate(a)
    c.drawArc(skia.Rect.MakeXYWH(-92, -96 + 10, 184, 200), 180, 180, False, P('#000000', 80, stroke=24, blur=10))
    c.drawArc(skia.Rect.MakeXYWH(-92, -96, 184, 200), 180, 180, False, P('#c9d2da', stroke=24))
    for sx in (-1, 1): rr(c, sx * 92 - 34, -14, 68, 110, 30, P('#e5484d')); rr(c, sx * 92 - 20, 4, 40, 74, 18, P('#2f3b47'))
    c.restore()


def gym_card(c, K, x, y, a=-7):
    c.save(); c.translate(x, y); c.rotate(a)
    rr(c, -150, -90 + 10, 300, 190, 22, P('#000000', 90, blur=14)); rr(c, -150, -94, 300, 190, 22, P('#ffffff')); rr(c, -150, -94, 300, 56, 22, P(INK)); c.drawRect(skia.Rect.MakeXYWH(-150, -60, 300, 22), P(INK))
    text(c, 'GYM PASS', -130, -54, 30, GOLD, 900)
    face(c, -88, 34, 50, K['skin'], K['hair'], K['style'], 'ok', 1.0, gown=False)
    text(c, K['name'].upper(), -24, 26, fit(K['name'].upper(), 30, 160), INK, 900); rr(c, -24, 44, 130, 12, 6, P('#dfe7ee')); rr(c, -24, 66, 90, 12, 6, P('#dfe7ee'))
    c.restore()


def flatlay(c, K, y):
    """The things he walked in with, on a strip of gym-floor mat. y = top of the strip."""
    rr(c, 40, y + 10, 1000, 330, 40, P('#000000', 90, blur=20)); rr(c, 40, y, 1000, 330, 40, P('#22303f'))
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(40, y, 1000, 330), 40, 40), True)
    for j in range(-4, 16): c.drawLine(40 + j * 80, y + 330, 40 + j * 80 + 330, y, P('#ffffff', 10, stroke=3, cap=False))
    c.restore()
    towel(c, 196, y + 100); dumbbell(c, 200, y + 248); trainer(c, 410, y + 160, -12); trainer(c, 530, y + 176, 9)
    headphones(c, 710, y + 150); gym_card(c, K, 880, y + 200)


def padlock(c, x, y, s=1.0, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawArc(skia.Rect.MakeXYWH(-20, -46, 40, 50), 180, 180, False, P(col, stroke=10)); c.drawLine(-20, -21, -20, -8, P(col, stroke=10)); c.drawLine(20, -21, 20, -8, P(col, stroke=10))
    rr(c, -32, -10, 64, 50, 10, P(col)); c.drawCircle(0, 10, 7, P('#ffffff')); c.drawLine(0, 12, 0, 26, P('#ffffff', stroke=6))
    c.restore()


# ---------------------------------------------------------------- slides
def p_hook(K, parts):
    first = K['name'].split()[0]
    def f(c, t=1.2):
        bg(c, t); brand_bar(c)
        title2(c, 'Straight from the gym.', f"Then {first}, {K['age']}, said this:", 372, size=92, sub_size=78)
        card(c, 40, 530, 1000, 470, 48); rr(c, 40, 530, 1000, 470, 48, P(GOLD, stroke=10))
        size, lines = quote_lines('“' + K['quote'] + '”', 96, 900, 4)
        y0 = 530 + 235 - (len(lines) - 1) * size * .56 + size * .34
        for i, ln in enumerate(lines): text(c, ln, 540, y0 + i * size * 1.12, size, INK, 900, 'c')
        flatlay(c, K, 1040)
        pill(c, 540, 1436, 'What do you ask him first?', GOLD, INK, 58)
        text(c, 'You’re Dr John Smith.', 60, 1586, 40, '#ffffff', 900, shadow=.35)
        progress(c, 1, y=1520); swipe(c, 720, 1516)
    return f


def p_chart(K, parts):
    def f(c, t=2.0):
        bg(c, t); brand_bar(c); tc = TRI[K['triage']]
        title2(c, 'This is his chart.', 'One row is locked.', 376, size=100, sub_size=100, top_col='#ffffff', col=GOLD)
        c.save(); c.rotate(-1.5, 540, 1000)
        rr(c, 90, 560 + 14, 900, 880, 40, P('#000000', 110, blur=26)); rr(c, 90, 560, 900, 880, 40, P('#9a6a3c')); rr(c, 120, 600, 840, 810, 16, P('#ffffff'))
        rr(c, 400, 530, 280, 96, 24, P('#c9d2da')); rr(c, 450, 512, 180, 60, 30, P('#8a9bab')); c.drawCircle(540, 542, 14, P('#5b7083'))
        face(c, 250, 760, 96, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, 'PATIENT', 380, 716, 30, GREY, 900); nm = K['name']; text(c, nm, 380, 790, fit(nm, 76, 540), INK, 900); text(c, f"Age {K['age']}", 382, 846, 44, GREY, 800)
        rows = [('Problem', K['problem'], '#e2f4f1', TEAL_D), ('Triage', f"Triage {K['triage']}", tc, INK if K['triage'] == 3 else '#ffffff'), ('Level', K['level'], '#eef2f6', GREY)]
        for i, (lab, val, b, fg) in enumerate(rows):
            y = 910 + i * 112; c.drawLine(160, y, 920, y, P('#e4eaf0', stroke=3)); text(c, lab, 170, y + 72, 42, GREY, 800); chip(c, 430, y + 22, val, b, fg, 44)
        y = 910 + 3 * 112; c.drawLine(160, y, 920, y, P('#e4eaf0', stroke=3)); rr(c, 150, y + 14, 780, 96, 20, P('#fde8e8'))
        text(c, 'Diagnosis', 170, y + 78, 42, RED, 900); padlock(c, 470, y + 62, 1.0); text(c, 'Not given', 520, y + 78, 46, RED, 900)
        c.restore()
        text(c, 'Nobody tells you. You find it.', 60, 1520, 48, '#ffffff', 900, shadow=.35)
        progress(c, 2); swipe(c, 720, 1546)
    return f


def p_two(K, parts):
    first = K['name'].split()[0]
    def f(c, t=1.0):
        c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#ffd15c', '#f5a524']))
        for i in range(14):
            a = i * math.pi / 7 + .3; pth = skia.Path(); pth.moveTo(540, 900)
            pth.lineTo(540 + math.cos(a) * 2400, 900 + math.sin(a) * 2400); pth.lineTo(540 + math.cos(a + .11) * 2400, 900 + math.sin(a + .11) * 2400); pth.close()
            c.drawPath(pth, P('#ffffff', 26))
        brand_bar(c)
        text(c, f'{first} told you', 540, 392, 84, INK, 900, 'c'); text(c, 'two things.', 540, 492, 104, INK, 900, 'c')
        for j, part in enumerate(parts):
            y = 570 + j * 400; rot = (-2, 2)[j]
            c.save(); c.rotate(rot, 540, y + 180)
            rr(c, 60, y + 14, 960, 360, 48, P('#000000', 90, blur=22)); rr(c, 60, y, 960, 360, 48, P('#ffffff'))
            c.drawCircle(150, y + 180, 60, P(INK)); text(c, str(j + 1), 150, y + 206, 76, GOLD, 900, 'c')
            size, lines = quote_lines(('“' if j == 0 else '') + part + ('”' if j == 1 else ''), 84, 740, 3)
            y0 = y + 180 - (len(lines) - 1) * size * .56 + size * .34
            for i, ln in enumerate(lines): text(c, ln, 240, y0 + i * size * 1.12, size, INK, 900)
            c.restore()
        pill(c, 540, 1436, 'Which first? Comment 1 or 2', INK, '#ffffff', 54)
        for i in range(5): rr(c, 60 + i * 64, 1560, 50, 20, 10, P(INK, 255 if i < 3 else 60))
        rr(c, 720, 1540, 300, 76, 38, P(INK)); text(c, 'Swipe  >', 870, 1592, 40, '#ffffff', 900, 'c')
    return f


def p_moves(K, parts):
    def f(c, t=1.0):
        bg(c, t); brand_bar(c)
        title2(c, 'Then you get', '4 moves.', 366, size=92, sub_size=132, top_col='#ffffff', col=GOLD)
        for i, (ic, lab, sub) in enumerate(TILES):
            x = 60 + (i % 2) * 490; y = 590 + (i // 2) * 400
            rr(c, x, y + 12, 470, 370, 44, P('#000000', 90, blur=20)); rr(c, x, y, 470, 370, 44, P('#ffffff')); rr(c, x, y, 470, 16, 8, P(COLS[i]))
            c.drawCircle(x + 235, y + 132, 84, P(COLS[i])); icon(c, ic, x + 235, y + 132, 100, '#ffffff')
            c.drawCircle(x + 60, y + 66, 34, P(INK)); text(c, str(i + 1), x + 60, y + 81, 40, '#ffffff', 900, 'c')
            text(c, lab, x + 235, y + 284, 70, INK, 900, 'c'); text(c, sub, x + 235, y + 334, fit(sub, 32, 430, 700), GREY, 700, 'c')
        text(c, 'Where do you start with him?', 60, 1470, 50, '#ffffff', 900, shadow=.35)
        progress(c, 4); swipe(c, 720, 1540)
    return f


def p_wait(K, parts):
    first = K['name'].split()[0]
    def f(c, t=1.6):
        bg(c, t); brand_bar(c); tc = TRI[K['triage']]
        title2(c, f'{first} is still waiting.', 'Your move, doctor.', 376, size=100, sub_size=100, top_col='#ffffff', col=GOLD)
        c.drawCircle(330, 900, 330, P(tc, 50, blur=90)); c.drawCircle(330, 900, 262, P(tc, 120, stroke=12))
        face(c, 330, 900, 236, K['skin'], K['hair'], K['style'], 'pain', t)
        lab = f"{K['name']}, {K['age']}"; pill(c, 330, 1196, lab, '#ffffff', INK, 48)
        x = 100; x += chip(c, x, 1250, K['problem'], '#e2f4f1', TEAL_D, 38) + 14; chip(c, x, 1250, f"Triage {K['triage']}", tc, INK if K['triage'] == 3 else '#ffffff', 38)
        doctor(c, 870, 1400, .92, 'resident', t, la=10, ra=-150, mood='ok', flip=True)
        text(c, 'Talk? Examine? Tests? Treat?', 60, 1470, 54, '#ffffff', 900, shadow=.35)
        progress(c, 5); swipe(c, 720, 1540)
    return f


def slides(cid, split):
    K = {k['id']: k for k in case.json.load(open(os.path.join(KIT, 'cases.json')))}[cid]
    words = K['quote'].split(); i = words.index(split); parts = [' '.join(words[:i]), ' '.join(words[i:])]
    first = K['name'].split()[0]
    end = cta2(f'{first} is in your ER.', 'What do you ask first?')
    ps = [p(K, parts) for p in (p_hook, p_chart, p_two, p_moves, p_wait)]
    return K, [(lambda c, p=p: p(c)) for p in ps] + [lambda c: end(c, 3.0)]


if __name__ == '__main__':
    K, fns = slides(sys.argv[1], sys.argv[2]); fr = save_slides(fns, sys.argv[3])
    if len(sys.argv) > 4: contact_sheet(fr, sys.argv[4], 6)
