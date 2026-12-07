"""Case variant 15 — "She just skipped the whole line." The case arrives through the waiting room: four patients wait
in line with their triage numbers, then this patient flies over all of them to the front with a red TRIAGE badge while
Dr John Smith waves them in. Then a close-up with the quote read word by word in a speech bubble; then what the game
gives you as four tiles (age, problem, triage, case level) and a fifth, locked: DIAGNOSIS; then the four moves as four
round buttons round the patient ("Which one first?"), and the end card.
Made for a Triage 1 or 2 patient. Never reveals or hints at the diagnosis. Music: tense.
Video: python3 case_15_skip_line.py <case-id> <out.mp4>      Preview: python3 case_15_skip_line.py <case-id> preview <sheet.jpg>
One frame: python3 case_15_skip_line.py <case-id> frame <scene> <t> <out.jpg>"""
from common import *
import json
from case import card, TRI, RED, TILES

ALL = json.load(open(os.path.join(KIT, 'cases.json')))
CASES = {k['id']: k for k in ALL}
LINE = ['rita-alvarez', 'mark-ellis', 'lucy-grant', 'bob-harris']          # the people still waiting (their real triage numbers)
COL = [TEAL, '#3a8fd6', '#8a63d2', RED]


def pron(K):
    return ('She', 'she') if K['style'] in ('long', 'bob') else ('He', 'he')


def tdot(c, x, y, n, r=30):
    c.drawCircle(x, y, r + 5, P('#ffffff')); c.drawCircle(x, y, r, P(TRI[n])); text(c, str(n), x, y + r * .42, r * 1.25, '#ffffff', 900, 'c')


def room(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, 1240, ['#0d1f36', '#17406a']))
    c.drawRect(skia.Rect.MakeLTRB(0, 1240, W, H), grad(0, 1240, 0, H, ['#0e2a44', '#081421'])); c.drawRect(skia.Rect.MakeXYWH(0, 1240, W, 10), P('#000000', 60))
    for i in range(8): c.drawLine(i * 160 - 40, 1250, i * 200 - 240, H, P('#ffffff', 10, stroke=4))
    rr(c, 620, 580, 400, 84, 16, P('#12a394')); text(c, 'WAITING ROOM', 820, 636, 38, '#ffffff', 900, 'c')
    rr(c, 60, 580, 250, 84, 16, P(RED)); text(c, 'ER  >', 185, 638, 44, '#ffffff', 900, 'c')


def k_line(K):
    He, he = pron(K); Q = [CASES[i] for i in LINE]
    def f(c, t):
        room(c, t)
        title2(c, f'{He} just skipped the whole line.', f'Triage {K["triage"]}.', 372, size=96, sub_size=100)
        brand_bar(c)
        land = clamp((t - .35) / .75); u = eio(land)
        # rope along the line
        for x in (330, 1010): rr(c, x - 9, 1150, 18, 100, 6, P('#c9a15a')); c.drawCircle(x, 1146, 16, P(GOLD))
        rp = skia.Path(); rp.moveTo(330, 1160); rp.quadTo(670, 1215, 1010, 1160); c.drawPath(rp, P('#b0343a', stroke=10))
        for j, q in enumerate(Q):
            x = 410 + j * 172 + (18 * math.sin(clamp((t - .9 - j * .06) / .3) * math.pi) if t > .9 else 0); y = 1050
            rr(c, x - 46, y + 62, 92, 110, 30, P('#cfe6f2'))
            face(c, x, y, 72, q['skin'], q['hair'], q['style'], 'ok', t + j)
            tdot(c, x + 54, y - 54, q['triage'], 24)
            if 1.0 < t < 2.4: text(c, '?!' if j % 2 else '!', x - 10, y - 96 - 8 * math.sin(t * 9 + j), 54, GOLD, 900, 'c', a=255 * clamp((t - 1.0) / .2))
        # the patient flies over the line to the front
        px = lerp(1230, 190, u); py = 1040 - math.sin(u * math.pi) * 330 + (1 - u) * -60
        if 0 < land < 1:
            for s in range(1, 6): c.drawCircle(px + s * 46, py - s * 6 + math.sin(u * math.pi) * s * 4, 100 - s * 12, P(RED, 70 - s * 12))
        if land >= 1:
            pr = (t * 1.2) % 1; c.drawCircle(190, 1040, 112 + pr * 70, P(TRI[K['triage']], 200 * (1 - pr), stroke=10))
        if t > .35:
            rr(c, px - 64, py + 88, 128, 150, 40, P('#cfe6f2'))
            face(c, px, py, 108, K['skin'], K['hair'], K['style'], 'pain', t); tdot(c, px + 82, py - 82, K['triage'], 38)
        doctor(c, 560, 1700, .66, 'intern', t, la=10 if t < 1.2 else 96 + math.sin(t * 8) * 10, ra=-12, mood='ok')
        if t > 1.35: pill(c, 220, 1420, f'TRIAGE {K["triage"]}', TRI[K['triage']], '#ffffff', 48, pop((t - 1.35) / .3))
        if t > 1.9: pill(c, 850, 1420, 'The line waits.', '#ffffff', INK, 38, pop((t - 1.9) / .3))
    return f


def k_quote(K):
    first = K['name'].split()[0]; He, he = pron(K); q = K['quote']; words = q.split(); lines = wrap(q, 62, 800, 850)
    def f(c, t):
        c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#4a1218', '#12263f']))
        for j in range(3):
            pr = (t * .7 + j / 3) % 1; c.drawCircle(540, 1300, 190 + pr * 420, P(RED, 120 * (1 - pr), stroke=10))
        k0 = ease(t / .3)
        title2(c, f'{K["name"]}, {K["age"]}.', f'All {he} says:', 372, a=255 * k0, dy=(1 - k0) * 24, size=104, sub_size=80)
        brand_bar(c)
        rr(c, 440, 1420, 200, 300, 70, P('#cfe6f2'))
        face(c, 540, 1300, 190, K['skin'], K['hair'], K['style'], 'pain', t); tdot(c, 690, 1150, K['triage'], 44)
        k = pop((t - .25) / .4) if t > .25 else 0
        if k:
            bh = 100 + len(lines) * 80
            c.save(); c.translate(540, 590 + bh / 2); c.scale(k, k); c.translate(-540, -(590 + bh / 2))
            card(c, 60, 590, 960, bh, 46)
            tl = skia.Path(); tl.moveTo(470, 590 + bh - 4); tl.lineTo(530, 590 + bh + 90); tl.lineTo(610, 590 + bh - 4); tl.close(); c.drawPath(tl, P('#ffffff'))
            n = int(clamp((t - .6) / 3.2) * len(words) + .999) if t > .6 else 0; seen = 0
            for i, ln in enumerate(lines):
                x = 110
                for w in ln.split():
                    if seen < n: text(c, w, x, 684 + i * 80, 62, RED if (seen == n - 1 and n < len(words)) else INK, 800)
                    x += tw(w + ' ', 62, 800); seen += 1
            c.restore()
        if t > 3.9: pill(c, 540, 1600, K['problem'], '#ffffff', INK, 44, pop((t - 3.9) / .3))
    return f


def lock(c, x, y, s, t, shake=0.0):
    c.save(); c.translate(x + math.sin(t * 40) * 10 * shake, y); c.scale(s, s)
    c.drawArc(skia.Rect.MakeXYWH(-42, -112, 84, 110), 180, 180, False, P('#8a9bab', stroke=20, cap=False))
    c.drawLine(-42, -57, -42, -10, P('#8a9bab', stroke=20, cap=False)); c.drawLine(42, -57, 42, -10, P('#8a9bab', stroke=20, cap=False))
    rr(c, -76, -24, 152, 124, 22, P(GOLD)); rr(c, -76, 40, 152, 60, 22, P('#d99a22', 120))
    c.drawCircle(0, 26, 17, P(INK)); rr(c, -7, 30, 14, 40, 5, P(INK)); c.restore()


def k_given(K):
    tiles = [('AGE', K['age'], None), ('PROBLEM', K['problem'], None), ('TRIAGE', f'{K["triage"]} of 5', TRI[K['triage']]), ('CASE LEVEL', K['level'], None)]
    def f(c, t):
        c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#0d1f36', '#0e4b55']))
        c.drawCircle(540, 1250, 420, P(GOLD, 26, blur=120))
        k0 = ease(t / .3)
        title2(c, 'The game gives you four things.', 'The fifth is locked.', 372, a=255 * k0, dy=(1 - k0) * 24, size=92, sub_size=88)
        brand_bar(c)
        for i, (lab, val, col) in enumerate(tiles):
            a0 = .25 + i * .26
            if t < a0: continue
            k = pop((t - a0) / .35); x = 60 + (i % 2) * 495; y = 590 + (i // 2) * 250
            c.save(); c.translate(x + 232, y + 110); c.scale(k, k)
            rr(c, -232, -100, 465, 220, 36, P('#000000', 80, blur=16)); rr(c, -232, -110, 465, 220, 36, P('#ffffff'))
            c.drawCircle(-182, -58, 30, P(INK)); text(c, str(i + 1), -182, -44, 38, '#ffffff', 900, 'c'); text(c, lab, -138, -46, 32, '#5b7083', 900)
            if col:
                c.drawCircle(-160, 40, 46, P(col)); text(c, str(K['triage']), -160, 62, 62, '#ffffff', 900, 'c'); text(c, 'of 5', -96, 62, 62, INK, 900)
            else: text(c, val, -200, 62, fit(val, 68, 400), INK, 900)
            c.restore()
        a0 = .25 + 4 * .26 + .25
        if t > a0:
            k = pop((t - a0) / .35); sh = clamp(1 - (t - a0 - .35) / .7) if t > a0 + .35 else 0
            c.save(); c.translate(540, 1230); c.scale(k, k)
            rr(c, -480, -130, 960, 280, 40, P('#000000', 90, blur=18)); rr(c, -480, -140, 960, 280, 40, P(INK)); rr(c, -480, -140, 960, 280, 40, P(GOLD, stroke=8))
            c.drawCircle(-420, -80, 30, P(GOLD)); text(c, '5', -420, -66, 38, INK, 900, 'c'); text(c, 'DIAGNOSIS', -376, -68, 34, GOLD, 900)
            text(c, '? ? ?', -420, 70, 120, '#ffffff', 900); c.restore()
            lock(c, 830, 1240, k * 1.1, t, sh)
            if t > a0 + .5: pill(c, 540, 1440, 'Nobody tells you. You work it out.', GOLD, INK, 42, pop((t - a0 - .5) / .3))
    return f


def k_move(K):
    first = K['name'].split()[0]; pos = [(250, 790), (830, 790), (250, 1190), (830, 1190)]
    def f(c, t):
        c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#12263f', '#3a1420']))
        k0 = ease(t / .3)
        title2(c, 'Four moves.', 'Which one first?', 372, a=255 * k0, dy=(1 - k0) * 24, size=116, sub_size=96)
        brand_bar(c)
        active = int(max(0, t - 1.4) / .36) % 4 if t > 1.4 else -1
        for (x, y) in pos: c.drawLine(540, 990, x, y, P('#ffffff', 50, stroke=8))
        pr = (t * 1.2) % 1; c.drawCircle(540, 990, 100 + pr * 60, P(TRI[K['triage']], 200 * (1 - pr), stroke=8))
        face(c, 540, 990, 96, K['skin'], K['hair'], K['style'], 'pain', t); tdot(c, 616, 914, K['triage'], 28)
        for i, ((ic, lab, sub), (x, y)) in enumerate(zip(TILES, pos)):
            a0 = .2 + i * .24
            if t < a0: continue
            on = i == active; k = pop((t - a0) / .35) * (1.08 if on else 1)
            c.save(); c.translate(x, y); c.scale(k, k)
            if on: c.drawCircle(0, 0, 176, P(GOLD, 220, blur=20))
            c.drawCircle(4, 10, 150, P('#000000', 90, blur=14)); c.drawCircle(0, 0, 150, P('#ffffff')); c.drawCircle(0, 0, 130, P(COL[i])); icon(c, ic, 0, -8, 140)
            c.drawCircle(-112, -112, 40, P(GOLD)); text(c, 'ABCD'[i], -112, -94, 50, INK, 900, 'c')
            c.restore()
            pill(c, x, y + 186, lab, GOLD if on else '#ffffff', INK, 50, min(k, 1))
        if t > 1.4: pill(c, 540, 1530, 'Comment A, B, C or D', '#ffffff', INK, 44, pop((t - 1.4) / .35))
    return f


def build(K):
    first = K['name'].split()[0]
    SC = [(k_line(K), 3.2), (k_quote(K), 4.9), (k_given(K), 3.7), (k_move(K), 3.2), (cta2(f'{first} is waiting.', f'Triage {K["triage"]}. Your move, doctor.'), 3.4)]
    T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]
    return SC, T


NUM = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five'}
AGES = {'28': 'twenty eight'}


def voice(K, T):
    He, he = pron(K)
    return [(0.3, f'{He} just skipped the whole line. Triage {NUM[K["triage"]]}.', 2.7),
            (T[1] + .55, K['quote'], 4.2),
            (T[2] + .2, 'You get four things. The diagnosis? Locked.', 3.3),
            (T[3] + .2, 'Four moves. Which one first?', 2.8),
            (T[4] + .3, 'Bedside Bay. Play free.', 2.9)]


def soundtrack(K, T, wav):
    import sound
    cues = [(.05, 'tick'), (.35, 'whoosh'), (1.1, 'impact'), (1.35, 'pop'), (1.9, 'pop'), (T[1] - .25, 'whoosh'), (T[1] + .25, 'pop'), (T[1] + 3.9, 'ding'), (T[2] - .25, 'whoosh')]
    cues += [(T[2] + .25 + i * .26, 'pop') for i in range(4)] + [(T[2] + 1.54, 'impact'), (T[2] + 1.95, 'tick'), (T[2] + 2.1, 'tick'), (T[2] + 2.25, 'tick'), (T[3] - .25, 'whoosh')]
    cues += [(T[3] + .2 + i * .24, 'pop') for i in range(4)] + [(T[3] + 1.4 + i * .36, 'tick') for i in range(5)] + [(T[4] - 1.2, 'riser'), (T[4], 'impact')]
    return sound.build(wav, T[5], 'tense', drop=T[1], lift=T[3], cta=T[4], cues=cues, voice=voice(K, T))


if __name__ == '__main__':
    K = CASES[sys.argv[1]]; SC, T = build(K)
    def compose(i):
        fn = SC[i][0]
        def f(c, t):
            fn(c, t)
            if i > 0: flash(c, t, .14)
        return f
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, 0.7), (0, 1.2), (0, 3.0), (1, 0.5), (1, 2.4), (1, 4.7), (2, 1.0), (2, 3.5), (3, 1.0), (3, 3.0), (4, 3.0)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[3], 6)
    elif sys.argv[2] == 'frame':
        save_jpg(frame(compose(int(sys.argv[3])), float(sys.argv[4])), sys.argv[5])
    elif sys.argv[2] == 'phonemes':
        import sound
        for _, l, _ in voice(K, T): print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[2]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(K, T, wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
