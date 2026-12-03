"""Case photo set 09 — "Half an hour. Still bleeding." The hook is the time in the patient's own quote: slide 1 is a
wall clock with half an hour shaded red over the quote in a speech bubble. Slide 2 is the triage form on a clipboard:
everything the game gives you (name, age, problem, triage, level) with the diagnosis line left blank. Slide 3: rated
Beginner, so what is wrong? Dr John Smith thinks, the game hides it. Slide 4 is a poll: the four moves as A, B, C, D,
"Which one first?". Slide 5 is the end card. Everything about the patient is copied from cases.json.
Never reveals or hints at the diagnosis.
Usage: python3 case_photos_09_half_hour.py <case-id> <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-5.jpg"""
from common import *
import case
from case import bg, TRI, RED, TILES

GREY = '#5b7083'


def progress(c, n, x=60, y=1570):
    for i in range(4):
        rr(c, x + i * 64, y - 10, 50, 20, 10, P(GOLD if i < n else '#ffffff', 255 if i < n else 80))


def clock(c, cx, cy, r):
    c.drawCircle(cx, cy + 14, r + 20, P('#000000', 110, blur=30))
    c.drawCircle(cx, cy, r + 20, P('#33475b')); c.drawCircle(cx, cy, r, P('#ffffff'))
    w = skia.Path(); w.moveTo(cx, cy); w.arcTo(skia.Rect.MakeXYWH(cx - r + 14, cy - r + 14, 2 * r - 28, 2 * r - 28), -90, 180, False); w.close()
    c.drawPath(w, P(RED, 215))
    for i in range(60):
        a = i * math.pi / 30; big = i % 5 == 0; r0 = r - (44 if big else 26)
        c.drawLine(cx + math.sin(a) * r0, cy - math.cos(a) * r0, cx + math.sin(a) * (r - 14), cy - math.cos(a) * (r - 14), P(INK, 255 if big else 120, stroke=9 if big else 4))
    c.drawLine(cx, cy, cx, cy - r * .6, P(INK, 90, stroke=12))                       # where the minute hand started
    c.drawLine(cx, cy, cx, cy + r * .72, P(INK, stroke=14))                          # where it is now
    c.drawLine(cx, cy, cx - r * .34, cy - r * .3, P(INK, stroke=18))
    c.drawCircle(cx, cy, 20, P(INK)); c.drawCircle(cx, cy, 8, P(GOLD))
    pill(c, cx + r * .5, cy - 4, '30 MIN', '#ffffff', RED, 48)


def p_hook(K):
    def f(c, t=1.2):
        bg(c, t); brand_bar(c)
        title2(c, 'Half an hour.', 'Still bleeding.', 384, size=128, sub_size=104)
        clock(c, 540, 820, 250)
        x, y, w, h = 290, 1150, 730, 270
        rr(c, x, y + 14, w, h, 50, P('#000000', 100, blur=28))
        tl = skia.Path(); tl.moveTo(x + 6, y + 90); tl.lineTo(x + 6, y + 180); tl.lineTo(x - 60, y + 150); tl.close(); c.drawPath(tl, P('#ffffff'))
        rr(c, x, y, w, h, 50, P('#ffffff'))
        q = '“' + K['quote'] + '”'; size = 56; lines = wrap(q, size, 900, w - 90)
        while len(lines) > 3: size -= 2; lines = wrap(q, size, 900, w - 90)
        y0 = y + h / 2 - (len(lines) - 1) * size * 1.16 / 2 + size * .34
        for i, ln in enumerate(lines): text(c, ln, x + 46, y0 + i * size * 1.16, size, INK, 900)
        face(c, 150, 1290, 100, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, 'He just sat down in your ER.', 60, 1500, 42, '#ffffff', 900, shadow=.35)
        progress(c, 1); swipe(c, 720, 1530)
    return f


def p_form(K):
    def f(c, t=2.0):
        bg(c, t); brand_bar(c)
        title2(c, f"{K['name']}, {K['age']}.", 'Here’s everything you get.', 384, size=112, sub_size=76)
        rr(c, 70, 594, 940, 900, 40, P('#000000', 110, blur=30)); rr(c, 70, 580, 940, 900, 40, P('#8a5a2c')); rr(c, 70, 580, 940, 900, 40, P('#6f4620', stroke=6))
        rr(c, 112, 644, 856, 800, 14, P('#fdfbf5'))
        rr(c, 390, 548, 300, 108, 22, P('#aab7c3')); rr(c, 390, 548, 300, 108, 22, P('#7f93a3', stroke=6)); c.drawCircle(540, 584, 20, P('#33475b'))
        text(c, 'TRIAGE FORM', 156, 726, 38, GREY, 900)
        face(c, 812, 800, 112, K['skin'], K['hair'], K['style'], 'pain', t)
        n = K['triage']; Y0, DY = 786, 106
        rows = [('NAME', K['name']), ('AGE', K['age']), ('PROBLEM', K['problem']), ('TRIAGE', 'of 5'), ('CASE LEVEL', K['level'])]
        for i, (lab, val) in enumerate(rows):
            y = Y0 + i * DY
            text(c, lab, 156, y, 28, GREY, 900)
            if lab == 'TRIAGE':
                c.drawCircle(190, y + 40, 34, P(TRI[n])); text(c, str(n), 190, y + 56, 46, '#ffffff', 900, 'c'); text(c, val, 240, y + 62, 62, INK, 900)
            else: text(c, val, 156, y + 62, 62, INK, 900)
            c.drawLine(156, y + 80, 650 if i < 2 else 924, y + 80, P('#d8dfe6', stroke=3))
        y = Y0 + 5 * DY
        text(c, 'DIAGNOSIS', 156, y, 28, RED, 900)
        text(c, '?  ?  ?', 156, y + 72, 78, RED, 900)
        c.save(); c.rotate(-6, 720, y + 30); rr(c, 540, y - 22, 370, 96, 14, P(RED, stroke=8)); text(c, 'NOT GIVEN', 725, y + 46, 54, RED, 900, 'c'); c.restore()
        progress(c, 2); swipe(c, 720, 1530)
    return f


def p_think(K):
    def f(c, t=1.0):
        first = K['name'].split()[0]
        bg(c, t); brand_bar(c)
        title2(c, f"Rated {K['level']}.", f'So what’s wrong with {first}?', 384, size=120, sub_size=80)
        c.drawCircle(280, 1100, 260, P(TEAL, 50, blur=90))
        doctor(c, 280, 1436, .9, 'intern', t, la=8, ra=-150, mood='ok')
        for (bx, by, br) in ((470, 900, 16), (520, 850, 24), (580, 790, 34)): c.drawCircle(bx, by, br, P('#ffffff'))
        for (bx, by, br) in ((700, 640, 130), (840, 610, 110), (930, 690, 96), (800, 730, 130), (640, 720, 100)): c.drawCircle(bx, by + 10, br, P('#000000', 40, blur=16))
        for (bx, by, br) in ((700, 640, 130), (840, 610, 110), (930, 690, 96), (800, 730, 130), (640, 720, 100)): c.drawCircle(bx, by, br, P('#ffffff'))
        text(c, 'DIAGNOSIS', 780, 630, 40, GREY, 900, 'c'); text(c, '?  ?  ?', 780, 760, 130, RED, 900, 'c')
        x = 530
        text(c, 'Nobody tells you.', x, 1010, 58, '#ffffff', 900, shadow=.35)
        text(c, 'The game hides it.', x, 1082, 58, GOLD, 900, shadow=.35)
        rr(c, x, 1140 + 10, 490, 250, 36, P('#000000', 90, blur=20)); rr(c, x, 1140, 490, 250, 36, P('#ffffff'))
        face(c, x + 90, 1228, 62, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, K['name'], x + 172, 1218, 44, INK, 900); text(c, f"Age {K['age']} · {K['problem']}", x + 172, 1264, 32, GREY, 800)
        n = K['triage']; c.drawCircle(x + 62, 1338, 28, P(TRI[n])); text(c, str(n), x + 62, 1350, 36, '#ffffff', 900, 'c')
        text(c, f'Triage {n}', x + 104, 1352, 38, INK, 900); text(c, K['level'], x + 460, 1352, 38, TEAL_D, 900, 'r')
        text(c, 'You’re Dr John Smith. Find it.', 60, 1500, 42, '#ffffff', 900, shadow=.35)
        progress(c, 3); swipe(c, 720, 1530)
    return f


COLS = [TEAL, '#3a8fd6', '#8a63d2', RED]


def p_poll(K):
    def f(c, t=1.0):
        first = K['name'].split()[0]
        bg(c, t); brand_bar(c)
        title2(c, 'Four moves.', 'Which one first?', 384, size=128, sub_size=100)
        for i, (ic, lab, sub) in enumerate(TILES):
            y = 540 + i * 196
            rr(c, 60, y + 12, 960, 170, 44, P('#000000', 90, blur=20)); rr(c, 60, y, 960, 170, 44, P('#ffffff'))
            c.drawCircle(150, y + 85, 62, P(COLS[i])); text(c, 'ABCD'[i], 150, y + 113, 80, '#ffffff', 900, 'c')
            text(c, lab, 250, y + 86, 68, INK, 900); text(c, sub, 252, y + 136, 34, GREY, 800)
            c.drawCircle(930, y + 85, 50, P(COLS[i], 40)); icon(c, ic, 930, y + 85, 64, COLS[i])
        pill(c, 540, 1380, 'Comment A, B, C or D', GOLD, INK, 52)
        face(c, 112, 1500, 50, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, f'{first} is waiting.', 180, 1516, 42, '#ffffff', 900, shadow=.35)
        swipe(c, 720, 1530)
    return f


def slides(case_id):
    K = [k for k in case.json.load(open(os.path.join(KIT, 'cases.json'))) if k['id'] == case_id][0]
    first = K['name'].split()[0]
    end = cta2(f'{first} is still waiting.', 'Your move, Dr John Smith.')
    return K, [lambda c: p_hook(K)(c), lambda c: p_form(K)(c), lambda c: p_think(K)(c), lambda c: p_poll(K)(c), lambda c: end(c, 3.0)]


if __name__ == '__main__':
    K, fns = slides(sys.argv[1]); fr = save_slides(fns, sys.argv[2])
    if len(sys.argv) > 3: contact_sheet(fr, sys.argv[3], 5)
