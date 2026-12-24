"""Case photo set 15 — "<Name>, <age>, just said this. Easiest case in the ER?" A dare put to the viewer: slide 1 the
patient's exact words in a speech bubble under the question; slide 2 "On paper: yes." (the card from cases.json with the
five triage numbers and the level badge); slide 3 "But nobody tells you the diagnosis." (a blank diagnosis row);
slide 4 "You still make all 4 moves."; slide 5 "First try? Comment YES or NO." with Dr John Smith; slide 6 end card.
Never states or hints at the diagnosis.
Usage: python3 case_photos_15_easy.py <case-id> <prefix> [sheet.jpg]"""
from case_parts import *

GREY = '#5b7083'


def bgp(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#1e6fd0', '#0a2a66']))
    c.drawCircle(900, 380, 520, P('#7fd0f2', 60, blur=140)); c.drawCircle(120, 1500, 460, P(GOLD, 30, blur=150))
    for i in range(7):      # soft diagonal bands
        c.drawLine(-200 + i * 260, 0, 200 + i * 260, H, P('#ffffff', 10, stroke=80, cap=False))


def progress(c, n, tot=6):
    for i in range(tot): rr(c, 60 + i * 66, 1556, 54, 14, 7, P(GOLD if i < n else '#ffffff', 255 if i < n else 70))


def p_hook(K):
    first = K['name'].split()[0]
    def f(c):
        bgp(c); brand_bar(c)
        title2(c, f'{first}, {K["age"]}, just said this.', 'Easiest case in the ER?', 356, size=80, sub_size=92, top_col='#ffffff', col=GOLD)
        q = '“' + K['quote'] + '”'; size = 76; lines = wrap(q, size, 900, 800)
        while len(lines) > 4: size -= 4; lines = wrap(q, size, 900, 800)
        h = len(lines) * size * 1.16 + 90
        rr(c, 80, 560 + 14, 920, h, 50, P('#000000', 90, blur=22)); rr(c, 80, 560, 920, h, 50, P('#ffffff'))
        tail = skia.Path(); tail.moveTo(210, 560 + h - 4); tail.lineTo(240, 560 + h + 90); tail.lineTo(330, 560 + h - 4); tail.close(); c.drawPath(tail, P('#ffffff'))
        for i, ln in enumerate(lines): text(c, ln, 540, 560 + 100 + i * size * 1.16, size, INK, 900, 'c')
        fy = 560 + h + 250
        c.drawCircle(230, fy, 166, P('#ffffff', 60, blur=30)); face(c, 230, fy, 150, K['skin'], K['hair'], K['style'], 'pain', 1.0)
        pill(c, 230, fy + 190, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 36)
        c.save(); c.rotate(-4, 700, fy)
        rr(c, 470, fy - 110, 480, 220, 36, P('#000000', 80, blur=18)); rr(c, 470, fy - 120, 480, 220, 36, P(GOLD))
        text(c, f'Triage {K["triage"]}.', 710, fy - 26, 72, INK, 900, 'c'); text(c, f'{K["level"]}.', 710, fy + 58, 72, INK, 900, 'c'); c.restore()
        progress(c, 1); swipe(c, 720, 1540)
    return f


def p_paper(K):
    tc = TRI[K['triage']]
    def f(c):
        bgp(c); brand_bar(c)
        title2(c, 'On paper:', 'yes.', 356, size=96, sub_size=120, top_col='#ffffff', col=GOLD)
        pcard(c, K, 1.0, 560, quote=False, ring=False)
        rr(c, 90, 1150 + 10, 900, 300, 40, P('#000000', 90, blur=18)); rr(c, 90, 1150, 900, 300, 40, P('#ffffff'))
        text(c, 'TRIAGE', 140, 1216, 34, GREY, 900); text(c, 'LEVEL', 940, 1216, 34, GREY, 900, 'r')
        for i in range(1, 6):
            on = i == K['triage']; x = 140 + (i - 1) * 104
            rr(c, x, 1246, 90, 90, 22, P(TRI[i], 255 if on else 60))
            if on: rr(c, x - 7, 1239, 104, 104, 28, P(INK, stroke=7))
            text(c, str(i), x + 45, 1312, 60, '#ffffff', 900, 'c', a=255 if on else 200)
        lw = tw(K['level'], 50, 900) + 60; rr(c, 940 - lw, 1250, lw, 84, 42, P('#e2f4f1')); text(c, K['level'], 940 - lw / 2, 1310, 50, TEAL_D, 900, 'c')
        text(c, f'Triage {K["triage"]}. {K["level"]} level. Looks simple.', 540, 1410, 40, INK, 800, 'c')
        progress(c, 2); swipe(c, 720, 1540)
    return f


def p_but(K):
    first = K['name'].split()[0]
    def f(c):
        bgp(c); brand_bar(c)
        title2(c, 'But nobody tells you', 'the diagnosis.', 356, size=88, sub_size=104, top_col='#ffffff', col=GOLD)
        card(c, 90, 580, 900, 760, 48)
        rr(c, 90, 580, 900, 120, 48, P(TEAL_D)); c.drawRect(skia.Rect.MakeXYWH(90, 650, 900, 50), P(TEAL_D)); text(c, f"{first.upper()}'S CHART", 540, 662, 50, '#ffffff', 900, 'c')
        rows = [('Name', K['name']), ('Age', K['age']), ('Problem', K['problem']), ('Triage', str(K['triage'])), ('Level', K['level'])]
        for i, (a, b) in enumerate(rows):
            y = 780 + i * 86; text(c, a, 140, y, 44, GREY, 800); text(c, b, 940, y, 46, INK, 900, 'r'); c.drawLine(140, y + 26, 940, y + 26, P('#e4eaf0', stroke=3, cap=False))
        y = 780 + 5 * 86 + 30; text(c, 'Diagnosis', 140, y + 6, 54, RED, 900)
        rr(c, 480, y - 62, 460, 110, 22, P('#fff3d1')); rr(c, 480, y - 62, 460, 110, 22, P('#d99a1f', stroke=6)); text(c, '?', 710, y + 28, 96, '#d99a1f', 900, 'c')
        text(c, 'That part is your job.', 540, 1450, 60, '#ffffff', 900, 'c', shadow=.35)
        progress(c, 3); swipe(c, 720, 1540)
    return f


def p_moves(K):
    def f(c):
        bgp(c); brand_bar(c)
        title2(c, 'Easy or not:', 'you make all 4 moves.', 356, size=96, sub_size=84, top_col=GOLD, col='#ffffff')
        for i in range(4): tile(c, i, 90, 570 + i * 208, 900, 184, 1.0)
        text(c, 'Skip one and you are guessing.', 540, 1470, 52, '#ffffff', 900, 'c', shadow=.35)
        progress(c, 4); swipe(c, 720, 1540)
    return f


def p_dare(K):
    first = K['name'].split()[0]
    def f(c):
        bgp(c); brand_bar(c)
        title2(c, f'Would you get {first} right', 'first try?', 356, size=80, sub_size=96, top_col='#ffffff', col=GOLD)
        for j, (lab, col) in enumerate((('YES', '#1f9d63'), ('NO', RED))):
            x = 90 + j * 470; c.save(); c.rotate(-3 if j == 0 else 3, x + 215, 760)
            rr(c, x, 600 + 12, 430, 300, 50, P('#000000', 90, blur=20)); rr(c, x, 600, 430, 300, 50, P('#ffffff')); rr(c, x + 14, 614, 402, 272, 38, P(col, stroke=10))
            text(c, lab, x + 215, 800, 150, col, 900, 'c'); c.restore()
        pill(c, 540, 1000, 'Comment YES or NO', GOLD, INK, 60)
        face(c, 250, 1270, 130, K['skin'], K['hair'], K['style'], 'pain', 1.0)
        pill(c, 250, 1440, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 34)
        doctor(c, 800, 1500, .7, 'resident', 1.0, la=10, ra=-140, mood='happy')
        progress(c, 5); swipe(c, 720, 1540)
    return f


def slides(cid):
    K, _ = case.build(cid); first = K['name'].split()[0]
    end = cta2(f'Take {first}’s case yourself.', 'Nobody tells you the diagnosis.')
    return K, [p(K) for p in (p_hook, p_paper, p_but, p_moves, p_dare)] + [lambda c: end(c, 3.0)]


if __name__ == '__main__':
    K, fns = slides(sys.argv[1]); fr = save_slides(fns, sys.argv[2])
    if len(sys.argv) > 3: contact_sheet(fr, sys.argv[3], 6)
