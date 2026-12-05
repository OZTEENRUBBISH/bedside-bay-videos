"""Case variant 14 — "They just called your name." The case arrives as an overhead announcement: a ceiling speaker in
the ER corridor rings out "Dr John Smith to Bay N" while he looks up; then the bay, the patient in the bed and the
quote read out word by word in a speech bubble; then everything the game gives you as a bedside chart (name, age,
problem, triage, level) with the diagnosis line stamped NOT GIVEN; then the four moves ("Your move."), and the end card.
Never reveals or hints at the diagnosis. Music: tense.
Video: python3 case_14_announcement.py <case-id> <out.mp4>      Preview: python3 case_14_announcement.py <case-id> preview <sheet.jpg>
One frame: python3 case_14_announcement.py <case-id> frame <scene> <t> <out.jpg>"""
from common import *
import json
from case import card, chip, TRI, RED, TILES

BAY = 2
CASES = {k['id']: k for k in json.load(open(os.path.join(KIT, 'cases.json')))}


def corridor(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#0b1a2b', '#103846']))
    cl = skia.Path(); cl.moveTo(0, 520); cl.lineTo(W, 520); cl.lineTo(W, 640); cl.lineTo(840, 760); cl.lineTo(240, 760); cl.lineTo(0, 640); cl.close()   # ceiling
    c.drawPath(cl, P('#16293c'))
    for x0, x1 in ((240, 0), (840, W)): c.drawLine(x0, 760, x1, 640, P('#27425c', stroke=6))
    c.drawRect(skia.Rect.MakeXYWH(240, 760, 600, 640), grad(0, 760, 0, 1400, ['#0e2233', '#123244']))                                              # far wall
    fl = skia.Path(); fl.moveTo(240, 1400); fl.lineTo(840, 1400); fl.lineTo(W, 1640); fl.lineTo(W, H); fl.lineTo(0, H); fl.lineTo(0, 1640); fl.close()
    c.drawPath(fl, grad(0, 1400, 0, H, ['#1b3a4a', '#0d1c28']))
    for x0, x1 in ((240, 0), (840, W)): c.drawLine(x0, 1400, x1, 1640, P('#27425c', stroke=6))
    rr(c, 440, 1010, 200, 390, 8, P('#1d3d55')); c.drawLine(540, 1010, 540, 1400, P('#0b1a2b', stroke=6)); rr(c, 470, 950, 140, 44, 8, P(TEAL)); text(c, 'BAYS', 540, 983, 28, '#ffffff', 900, 'c')
    for lx in (300, 780): rr(c, lx - 60, 560, 120, 26, 10, P('#dff4fb', 200)); c.drawCircle(lx, 600, 150, P('#dff4fb', 22, blur=60))                 # strip lights


def speaker(c, t, ring):
    cx, cy = 540, 760
    for j in range(4):                                                                               # sound waves
        d = (t * 1.3 + j / 4) % 1
        if ring: c.drawArc(skia.Rect.MakeXYWH(cx - 150 - d * 330, cy - 120 - d * 250, 300 + d * 660, 240 + d * 500), 20, 140, False, P(GOLD, 230 * (1 - d), stroke=12))
    sh = math.sin(t * 50) * 3 if ring else 0
    c.drawOval(skia.Rect.MakeXYWH(cx - 150 + sh, cy - 62, 300, 124), P('#000000', 90, blur=14))
    c.drawOval(skia.Rect.MakeXYWH(cx - 150 + sh, cy - 70, 300, 124), P('#e9edf1')); c.drawOval(skia.Rect.MakeXYWH(cx - 122 + sh, cy - 54, 244, 92), P('#33475b'))
    for j in range(5): c.drawLine(cx - 100 + j * 50 + sh, cy - 38, cx - 100 + j * 50 + sh, cy + 22, P('#0b1622', stroke=10))
    c.drawCircle(cx + 118 + sh, cy - 46, 9, P(RED if (t * 4) % 1 < .5 or not ring else '#ffffff'))


def k_call(K):
    def f(c, t):
        corridor(c, t); ring = t > .25
        title2(c, 'They just called your name.', f'“Dr John Smith to Bay {BAY}.”', 372, size=96, sub_size=78)
        speaker(c, t, ring); brand_bar(c)
        doctor(c, 540, 1620, .78, 'intern', t, la=10, ra=-12 if t < 1.5 else -150 + math.sin(t * 7) * 8, mood='ok')
        if t > .6: pill(c, 220, 1010, 'OVERHEAD CALL', '#ffffff', INK, 32, pop((t - .6) / .3))
        if t > 1.5:
            k = pop((t - 1.5) / .35); pill(c, 850, 1120, f'BAY {BAY}. NOW.', TRI[K['triage']], '#ffffff', 44, k)
    return f


def bay(c, K, t, mood='pain'):
    """Curtained bay: wall, rail, curtains, the bed and the patient."""
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, 1400, ['#d9eef0', '#b7dcdf']))
    c.drawRect(skia.Rect.MakeXYWH(0, 1400, W, H - 1400), grad(0, 1400, 0, H, ['#8fb5b8', '#6f9a9e'])); c.drawRect(skia.Rect.MakeXYWH(0, 1400, W, 10), P('#000000', 40))
    c.drawRect(skia.Rect.MakeXYWH(0, 540, W, 16), P('#5b7083'))
    for side in (0, 1):                                                                              # curtains pulled back
        for j in range(3):
            x = j * 52 if side == 0 else W - 52 - j * 52
            rr(c, x, 556, 52, 850, 20, grad(x, 0, x + 52, 0, ['#17b3a3', '#0f8f84'] if j % 2 == 0 else ['#12a394', '#0c7a70']))
            c.drawCircle(x + 26, 548, 12, P('#33475b'))
    rr(c, 700, 964, 190, 86, 14, P(INK)); text(c, f'BAY {BAY}', 795, 1024, 50, '#ffffff', 900, 'c')
    rr(c, 190, 1010, 60, 400, 16, P('#9fb2c2')); rr(c, 850, 1190, 50, 230, 14, P('#9fb2c2'))            # bed ends
    rr(c, 220, 1250, 660, 110, 24, P('#000000', 60, blur=12)); rr(c, 220, 1230, 660, 110, 24, P('#f4f8fb')); rr(c, 220, 1230, 660, 110, 24, P('#c6d6e0', stroke=5))
    for lx in (250, 830): rr(c, lx, 1340, 26, 80, 8, P('#5b7083')); c.drawCircle(lx + 13, 1432, 18, P('#33475b'))
    rr(c, 250, 1060, 250, 180, 50, P('#ffffff')); rr(c, 250, 1060, 250, 180, 50, P('#c6d6e0', stroke=5))                       # pillow
    b = skia.Path(); b.moveTo(430, 1200); b.cubicTo(560, 1150, 760, 1170, 880, 1200); b.lineTo(880, 1330); b.lineTo(430, 1330); b.close()
    c.drawPath(b, P('#8ec6ea')); c.drawPath(b, P('#6aa9d2', stroke=6))
    for j in range(4): c.drawLine(520 + j * 90, 1190, 510 + j * 90, 1322, P('#ffffff', 70, stroke=8))
    face(c, 400, 1120, 128, K['skin'], K['hair'], K['style'], mood, t)


def k_quote(K):
    first = K['name'].split()[0]; q = K['quote']; words = q.split(); lines = wrap(q, 60, 800, 860)
    def f(c, t):
        bay(c, K, t)
        k0 = ease(t / .3)
        title2(c, f'Bay {BAY}.', f'{first} says one thing:', 372, INK, TEAL_D, a=255 * k0, dy=(1 - k0) * 24, shadow=0, size=108, sub_size=80)
        brand_bar(c)
        k = pop((t - .25) / .4) if t > .25 else 0
        if k:
            bh = 96 + len(lines) * 78
            c.save(); c.translate(540, 600 + bh / 2); c.scale(k, k); c.translate(-540, -(600 + bh / 2))
            card(c, 60, 600, 960, bh, 46)
            tl = skia.Path(); tl.moveTo(330, 600 + bh - 4); tl.lineTo(390, 600 + bh + 90); tl.lineTo(460, 600 + bh - 4); tl.close(); c.drawPath(tl, P('#ffffff'))
            n = int(clamp((t - .6) / 3.2) * len(words) + .999) if t > .6 else 0; seen = 0
            for i, ln in enumerate(lines):
                x = 110
                for w in ln.split():
                    if seen < n:
                        last = seen == n - 1 and n < len(words)
                        text(c, w, x, 690 + i * 78, 60, TEAL_D if last else INK, 800)
                    x += tw(w + ' ', 60, 800); seen += 1
            c.restore()
        if t > 3.9: pill(c, 740, 1130, f'{K["name"]}, {K["age"]}', INK, '#ffffff', 40, pop((t - 3.9) / .3))
    return f


def k_given(K):
    rows = [('NAME', K['name']), ('AGE', K['age']), ('PROBLEM', K['problem']), ('TRIAGE', str(K['triage'])), ('CASE LEVEL', K['level']), ('DIAGNOSIS', '')]
    def f(c, t):
        bay(c, K, t, 'ok'); c.drawRect(skia.Rect.MakeWH(W, H), P('#0b1a2b', 195))
        k0 = ease(t / .3)
        title2(c, 'Here’s everything you get.', 'One line is missing.', 372, a=255 * k0, dy=(1 - k0) * 24, size=92, sub_size=84)
        brand_bar(c)
        card(c, 90, 590, 900, 890, 40); rr(c, 440, 566, 200, 60, 16, P('#8a9bab')); rr(c, 470, 578, 140, 22, 10, P('#5b6672'))    # chart on a clip
        face(c, 200, 720, 70, K['skin'], K['hair'], K['style'], 'pain', t); text(c, f'BAY {BAY} CHART', 300, 708, 40, '#5b7083', 900); text(c, 'Bedside Bay case', 300, 756, 34, TEAL_D, 800)
        for i, (lab, val) in enumerate(rows):
            a0 = .3 + i * .28
            if t < a0: continue
            a = 255 * ease((t - a0) / .25); y = 860 + i * 104; dx = (1 - ease((t - a0) / .25)) * 40
            c.drawLine(140, y + 28, 940, y + 28, P('#e4eaf0', a, stroke=3))
            text(c, lab, 140 + dx, y, 32, '#5b7083', 900, a=a)
            if lab == 'TRIAGE':
                c.drawCircle(470 + dx, y - 14, 32, P(TRI[K['triage']], a)); text(c, val, 470 + dx, y + 2, 44, '#ffffff', 900, 'c', a=a); text(c, 'of 5', 520 + dx, y, 44, INK, 900, a=a)
            elif val: text(c, val, 440 + dx, y, 50, INK, 900, a=a)
        ts = .3 + 5 * .28 + .35
        if t > ts:                                                                                    # the stamp
            k = pop((t - ts) / .3); y = 860 + 5 * 104 - 16
            c.save(); c.translate(690, y); c.rotate(-5); c.scale(k * (1 + .03 * math.sin(t * 7)), k)
            rr(c, -230, -50, 460, 100, 14, P('#ffffff')); rr(c, -230, -50, 460, 100, 14, P(RED, stroke=9)); text(c, 'NOT GIVEN', 0, 22, 64, RED, 900, 'c'); c.restore()
    return f


def k_move(K):
    first = K['name'].split()[0]
    def f(c, t):
        bay(c, K, t); c.drawRect(skia.Rect.MakeWH(W, H), P('#0b1a2b', 190))
        k0 = ease(t / .3)
        title2(c, 'Your move, Dr John Smith.', f'{first} is waiting.', 372, a=255 * k0, dy=(1 - k0) * 24, size=92, sub_size=84)
        brand_bar(c)
        active = int(max(0, t - 1.5) / .36) % 4 if t > 1.5 else -1
        for i, (ic, lab, sub) in enumerate(TILES):
            a0 = .25 + i * .26
            if t < a0: continue
            k = pop((t - a0) / .35); on = i == active; y = 600 + i * 212; col = [TEAL, '#3a8fd6', '#8a63d2', RED][i]
            c.save(); c.translate(540 + (1 - ease((t - a0) / .3)) * (500 if i % 2 else -500), y + 92); s = 1.04 if on else 1; c.scale(s, s)
            if on: rr(c, -466, -98, 932, 196, 46, P(GOLD, 200, blur=18))
            rr(c, -460, -84, 920, 184, 42, P('#000000', 80, blur=14)); rr(c, -460, -92, 920, 184, 42, P('#ffffff'))
            c.drawCircle(-360, 0, 70, P(col)); icon(c, ic, -360, 0, 84)
            text(c, lab, -260, 6, 68, INK, 900); text(c, sub, -258, 54, 34, '#5b7083', 800)
            c.drawCircle(390, 0, 34, P(GOLD if on else '#eef2f6')); text(c, 'ABCD'[i], 390, 16, 44, INK, 900, 'c')
            c.restore()
        if t > 1.5: pill(c, 540, 1500, 'Which one first?', GOLD, INK, 46, pop((t - 1.5) / .35))
    return f


def build(K):
    first = K['name'].split()[0]
    SC = [(k_call(K), 3.3), (k_quote(K), 4.9), (k_given(K), 3.7), (k_move(K), 3.1), (cta2(f'{first} is waiting in Bay {BAY}.', 'Your move, doctor.'), 3.4)]
    T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]
    return SC, T


def voice(K, T):
    return [(0.3, f'They just called your name. Doctor John Smith to bay {["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"][BAY]}.', 2.6),
            (T[1] + .55, K['quote'], 4.2),
            (T[2] + .2, f'Age {K["age"]}. Triage {K["triage"]}. The diagnosis? Not given.', 3.2),
            (T[3] + .2, 'Four moves. Which one first?', 2.7),
            (T[4] + .3, 'Bedside Bay. Play free.', 2.9)]


def soundtrack(K, T, wav):
    import sound
    cues = [(.25, 'beep'), (.45, 'beep'), (.6, 'pop'), (1.5, 'impact'), (T[1] - .25, 'whoosh'), (T[1] + .25, 'pop'), (T[1] + 3.9, 'ding'), (T[2] - .25, 'whoosh')]
    cues += [(T[2] + .3 + i * .28, 'tick') for i in range(6)] + [(T[2] + 2.05, 'impact'), (T[3] - .25, 'whoosh')]
    cues += [(T[3] + .25 + i * .26, 'pop') for i in range(4)] + [(T[3] + 1.5 + i * .36, 'tick') for i in range(4)] + [(T[4] - 1.2, 'riser'), (T[4], 'impact')]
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
        pts = [(0, 0.0), (0, 1.0), (0, 2.8), (1, 0.5), (1, 2.2), (1, 4.7), (2, 1.2), (2, 3.3), (3, 1.0), (3, 2.9), (4, 3.0)]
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
