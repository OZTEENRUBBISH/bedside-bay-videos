"""Case photo set 14 — "<Name>, <age>, just said this. You get ONE question." A question put to the viewer: slide 1 the
patient's exact words in a speech bubble with "What do you ask?"; slide 2 everything you know (the card from cases.json,
diagnosis blank); slide 3 the four moves with Talk marked as the one where you ask; slide 4 Dr John Smith's notepad
with one empty line: "Comment your one question."; slide 5 end card. Never states or hints at the diagnosis.
Usage: python3 case_photos_14_one_question.py <case-id> <prefix> [sheet.jpg]"""
from case_parts import *

GREY = '#5b7083'


def bgp(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#2b2f77', '#0e1033']))
    c.drawCircle(880, 420, 520, P('#8a63d2', 50, blur=140)); c.drawCircle(140, 1480, 460, P(TEAL, 36, blur=140))
    for i in range(9):
        for j in range(16): c.drawCircle(60 + i * 120, 60 + j * 120, 4, P('#ffffff', 26))


def progress(c, n, tot=5):
    for i in range(tot): rr(c, 60 + i * 66, 1556, 54, 14, 7, P(GOLD if i < n else '#ffffff', 255 if i < n else 70))


def p_hook(K):
    first = K['name'].split()[0]
    def f(c):
        bgp(c); brand_bar(c)
        title2(c, f'{first}, {K["age"]}, just said this.', 'You get ONE question.', 356, size=80, sub_size=92, top_col='#ffffff', col=GOLD)
        q = '“' + K['quote'] + '”'; size = 76; lines = wrap(q, size, 900, 800)
        while len(lines) > 4: size -= 4; lines = wrap(q, size, 900, 800)
        h = len(lines) * size * 1.16 + 90
        rr(c, 80, 560 + 14, 920, h, 50, P('#000000', 90, blur=22)); rr(c, 80, 560, 920, h, 50, P('#ffffff'))
        tail = skia.Path(); tail.moveTo(210, 560 + h - 4); tail.lineTo(240, 560 + h + 90); tail.lineTo(330, 560 + h - 4); tail.close(); c.drawPath(tail, P('#ffffff'))
        for i, ln in enumerate(lines): text(c, ln, 540, 560 + 100 + i * size * 1.16, size, INK, 900, 'c')
        fy = 560 + h + 250
        c.drawCircle(230, fy, 166, P('#ffffff', 60, blur=30)); face(c, 230, fy, 150, K['skin'], K['hair'], K['style'], 'pain', 1.0)
        pill(c, 230, fy + 190, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 36)
        text(c, 'What do', 700, fy - 30, 84, GOLD, 900, 'c', shadow=.35); text(c, 'you ask?', 700, fy + 70, 84, GOLD, 900, 'c', shadow=.35)
        progress(c, 1); swipe(c, 720, 1540)
    return f


def p_card(K):
    def f(c):
        bgp(c); brand_bar(c)
        title2(c, 'Here is everything', 'you know so far.', 356, size=84, sub_size=96, top_col='#ffffff', col=GOLD)
        pcard(c, K, 1.0, 560, quote=False, ring=False)
        rr(c, 90, 1150 + 10, 900, 170, 40, P('#000000', 90, blur=18)); rr(c, 90, 1150, 900, 170, 40, P('#ffffff')); text(c, 'Diagnosis', 140, 1256, 60, RED, 900)
        rr(c, 480, 1180, 460, 110, 22, P('#fff3d1')); rr(c, 480, 1180, 460, 110, 22, P('#d99a1f', stroke=6)); text(c, '?', 710, 1270, 96, '#d99a1f', 900, 'c')
        text(c, 'Nobody tells you. One question first.', 60, 1440, 46, '#ffffff', 900, shadow=.35)
        progress(c, 2); swipe(c, 720, 1540)
    return f


def p_moves(K):
    def f(c):
        bgp(c); brand_bar(c)
        title2(c, 'You get 4 moves.', 'Talk is where you ask.', 356, size=104, sub_size=80, top_col=GOLD, col='#ffffff')
        for i in range(4): tile(c, i, 90, 570 + i * 208, 900, 184, 1.0, hot=i == 0)
        pill(c, 640, 566, 'YOUR ONE QUESTION', GOLD, INK, 30)
        progress(c, 3); swipe(c, 720, 1540)
    return f


def p_pad(K):
    first = K['name'].split()[0]
    def f(c):
        bgp(c); brand_bar(c)
        title2(c, 'Comment your', 'ONE question.', 356, size=96, sub_size=120, top_col='#ffffff', col=GOLD)
        c.save(); c.rotate(-3, 400, 1000)
        rr(c, 80, 590 + 14, 640, 800, 20, P('#000000', 90, blur=22)); rr(c, 80, 590, 640, 800, 20, P('#fffbe9')); rr(c, 80, 590, 640, 96, 20, P(TEAL_D))
        for i in range(9): c.drawCircle(130 + i * 68, 600, 16, P('#0a1220'));
        text(c, 'DR JOHN SMITH', 400, 660, 38, '#ffffff', 900, 'c')
        text(c, f'Patient: {K["name"]}, {K["age"]}', 120, 770, 38, INK, 800); text(c, f'{K["problem"]}  ·  Triage {K["triage"]}', 120, 826, 34, GREY, 700)
        text(c, 'My one question:', 120, 930, 44, RED, 900)
        for i in range(4): c.drawLine(120, 1030 + i * 90, 680, 1030 + i * 90, P('#b9c6d1', stroke=4, cap=False))
        text(c, '?', 400, 1220, 240, '#d99a1f', 900, 'c', a=120)
        c.restore()
        doctor(c, 880, 1420, .72, 'resident', 1.0, la=10, ra=-140, mood='ok')
        text(c, f'{first} is waiting for it.', 60, 1500, 46, '#ffffff', 900, shadow=.35)
        progress(c, 4); swipe(c, 720, 1540)
    return f


def slides(cid):
    K, _ = case.build(cid); first = K['name'].split()[0]
    end = cta2(f'Ask {first} yourself.', 'Nobody tells you the diagnosis.')
    return K, [p(K) for p in (p_hook, p_card, p_moves, p_pad)] + [lambda c: end(c, 3.0)]


if __name__ == '__main__':
    K, fns = slides(sys.argv[1]); fr = save_slides(fns, sys.argv[2])
    if len(sys.argv) > 3: contact_sheet(fr, sys.argv[3], 5)
