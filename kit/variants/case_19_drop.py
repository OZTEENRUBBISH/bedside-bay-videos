"""Case variant 19 — "Paul, 58, just dropped this on you." Quote first, and it lands: from the very first frame the
patient's exact words fall from the top of the screen one at a time as coloured blocks, each landing with a bounce in
its place while the voice reads the quote, until the whole sentence is stacked. Then the patient's card drops in (name,
age, problem, triage and level from cases.json), then a chart whose last row, Diagnosis, is padlocked ("Nobody tells
you. You find it."), then the four moves (Talk, Examine, Tests, Treat) fall into a numbered stack, and the end card.
Never reveals or hints at the diagnosis. Music: tense.
Video: python3 case_19_drop.py <case-id> <out.mp4>      Preview: python3 case_19_drop.py <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from common import *
import case
from case import card, chip, TRI

D0, D1, D2, D3, D4 = 6.0, 3.4, 3.6, 3.5, 3.2
T0, STEP, FALL = -.2, .32, .22          # first word starts falling, gap between words, fall time
COLS = [('#ffffff', INK), (GOLD, INK), ('#17b3a3', '#ffffff'), ('#ff7a59', '#ffffff'), ('#8a63d2', '#ffffff'), ('#3a8fd6', '#ffffff')]
TILE_BG = [['#0f8f84', '#0a4f4a'], ['#2f7fc4', '#143a66'], ['#7650c0', '#33205e'], ['#d5444a', '#6a1a20']]
HE = {'paul-morgan': ('he', 'him'), 'tom-silva': ('he', 'him')}


def back(c, t, cols=('#17103a', '#3a1c5c')):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .5, H, list(cols)))
    c.drawCircle(900, 420, 520, P('#8a63d2', 40, blur=140)); c.drawCircle(140, 1500, 460, P(TEAL, 30, blur=140))
    for i in range(14):                                               # slow falling specks, always moving
        x = (i * 173) % W; y = ((i * 311 + t * (90 + i * 9)) % (H + 80)) - 40
        rr(c, x, y, 10, 34, 5, P('#ffffff', 22))


def layout(K, size, maxw=980, y0=612, lh=150):
    """[(word, cx, cy, w)] with each line centred, and the line count."""
    ws = K['quote'].split(); ws[0] = '“' + ws[0]; ws[-1] += '”'
    pad, gap = 44, 14; lines, cur, cw = [], [], 0
    for w in ws:
        bw = tw(w, size, 900) + pad
        if cur and cw + gap + bw > maxw: lines.append((cur, cw)); cur, cw = [], 0
        cw += (gap if cur else 0) + bw; cur.append((w, bw))
    lines.append((cur, cw)); out = []
    for li, (ln, lw) in enumerate(lines):
        x = (W - lw) / 2
        for w, bw in ln: out.append((w, x + bw / 2, y0 + li * lh, bw)); x += bw + gap
    return out, len(lines)


def k_drop(K):
    first = K['name'].split()[0]; size = 96
    words, nl = layout(K, size)
    while nl > 5: size -= 4; words, nl = layout(K, size)
    n = len(words); done = T0 + (n - 1) * STEP + FALL; bh = size * 1.32
    def f(c, t):
        back(c, t); brand_bar(c)
        landed = [T0 + i * STEP + FALL for i in range(n) if t >= T0 + i * STEP + FALL]
        shake = 9 * math.exp(-(t - landed[-1]) * 22) if landed else 0
        title2(c, f'{first}, {K["age"]},', 'just dropped this on you:', 356, size=112, sub_size=68, shadow=.4)
        c.save(); c.translate(0, shake)
        for i, (w, cx, cy, bw) in enumerate(words):
            st = T0 + i * STEP
            if t < st: continue
            p = clamp((t - st) / FALL); dt = t - st - FALL
            y = lerp(cy - 1100, cy, p * p); rot = ((i * 37) % 7 - 3) * .7 + (1 - p) * (14 if i % 2 else -14)
            sq = 1 - .2 * math.exp(-dt * 16) * math.cos(dt * 34) if dt >= 0 else 1.06
            bgc, fg = COLS[i % len(COLS)]
            c.save(); c.translate(cx, y + bh / 2); c.rotate(rot); c.scale(2 - sq if dt >= 0 else .96, sq); c.translate(0, -bh / 2)
            rr(c, -bw / 2 + 4, -bh / 2 + 10, bw, bh, 26, P('#000000', 110, blur=12)); rr(c, -bw / 2, -bh / 2, bw, bh, 26, P(bgc))
            text(c, w, 0, size * .35, size, fg, 900, 'c'); c.restore()
        c.restore()
        ybot = 612 + (nl - 1) * 150 + bh / 2
        doctor(c, 890, 1600, .46, 'resident', t, la=10, ra=-12 if t < done else -150 + math.sin(t * 7) * 10, mood='ok')
        if t > done + .1:
            k = pop((t - done - .1) / .3)
            c.save(); c.translate(400, ybot + 130); c.scale(k, k); c.rotate(-2)
            rr(c, -330, -58 + 8, 660, 116, 58, P('#000000', 90, blur=14)); rr(c, -330, -58, 660, 116, 58, P('#ffffff'))
            text(c, f"That's all {HE.get(K['id'], ('they',))[0]} said.", 0, 20, 58, INK, 900, 'c'); c.restore()
        else:
            got = sum(1 for i in range(n) if t >= T0 + i * STEP + FALL)
            pill(c, 400, ybot + 130, f'{got} of {n} words', '#ffffff', INK, 44)
    return f


def k_card(K):
    q = '“' + K['quote'] + '”'; nm = f"{K['name']}, {K['age']}"; tc = TRI[K['triage']]
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, 'Meet your patient.', nm + '.', 356, a=255 * ease((t + .1) / .3), size=84, sub_size=100, top_col='#ffffff', col=GOLD)
        p = clamp(t / .28); dt = t - .28
        dy = lerp(-1500, 0, p * p) - (46 * math.exp(-dt * 9) * abs(math.sin(dt * 13)) if dt > 0 else 0)
        c.save(); c.translate(0, dy); c.rotate(2 - 4 * p, 540, 980)
        card(c, 90, 560, 900, 790, 48)
        rr(c, 90, 560, 900, 26, 13, P(tc))
        ring = (t * .9) % 1
        c.drawCircle(540, 800, 150 + ring * 50, P(tc, 150 * (1 - ring), stroke=8))
        face(c, 540, 800, 150, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, nm, 540, 1040, fit(nm, 80, 820), INK, 900, 'c')
        labs = [(K['problem'], '#d9f0ec', TEAL_D), (f"Triage {K['triage']}", tc, INK if K['triage'] == 3 else '#ffffff'), (f"Level: {K['level']}", '#e6ebf0', '#5b7083')]
        tot = sum(tw(l, 34) + 44 for l, _, _ in labs) + 28; x = 540 - tot / 2
        for j, (l, b, fg) in enumerate(labs):
            if t > .5 + j * .15: chip(c, x, 1074, l, b, fg, 34)
            x += tw(l, 34) + 44 + 14
        c.drawLine(140, 1170, 940, 1170, P('#dfe7ee', stroke=3))
        lines = wrap(q, 42, 700, 780)
        for i, ln in enumerate(lines[:3]): text(c, ln, 540, 1232 + i * 56, 42, '#33475b', 700, 'c', a=255 * ease((t - .7) / .4))
        c.restore()
        if t > 1.6:
            k2 = pop((t - 1.6) / .4); lab = 'DR JOHN SMITH  ·  YOUR PATIENT NOW'; w = tw(lab, 30) + 74
            c.save(); c.translate(540, 1450); c.scale(k2, k2); chip(c, -w / 2, -28, lab, '#ffffff', INK, 30, dot=TEAL); c.restore()
    return f


def padlock(c, x, y, s=1.0, col=GOLD):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawArc(skia.Rect.MakeXYWH(-24, -62, 48, 64), 180, 180, False, P('#dfe7ee', stroke=12))
    rr(c, -40, -30, 80, 64, 12, P(col)); c.drawCircle(0, -4, 10, P(INK)); rr(c, -4, -2, 8, 22, 4, P(INK)); c.restore()


def k_lock(K):
    rows = [('NAME', K['name']), ('AGE', K['age']), ('PROBLEM', K['problem']), ('TRIAGE', str(K['triage'])), ('DIAGNOSIS', None)]
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, 'The diagnosis?', 'Nobody tells you.', 368, a=255 * ease((t + .1) / .3), size=112, sub_size=84)
        card(c, 90, 540, 900, 150 + len(rows) * 132, 44)
        rr(c, 90, 540, 900, 110, 44, P(INK)); c.drawRect(skia.Rect.MakeXYWH(90, 600, 900, 50), P(INK))
        text(c, 'PATIENT CHART', 140, 616, 44, '#ffffff', 900); face(c, 910, 596, 44, K['skin'], K['hair'], K['style'], 'pain', t)
        for i, (lab, val) in enumerate(rows):
            st = .25 + i * .28
            if t < st: continue
            p = clamp((t - st) / .2); y = 690 + i * 132; dy = lerp(-700, 0, p * p); dt = t - st - .2
            if dt > 0: dy -= 16 * math.exp(-dt * 12) * abs(math.sin(dt * 20))
            c.save(); c.translate(0, dy)
            if val is None:
                wob = math.sin(t * 22) * 5 * clamp(1.9 - t, 0, 1) if t > st + .2 else 0
                rr(c, 120 + wob, y, 840, 112, 26, P('#2a1030')); rr(c, 120 + wob, y, 840, 112, 26, P(case.RED, stroke=6))
                text(c, lab, 150 + wob, y + 70, 36, '#ffffff', 900)
                for j in range(5): rr(c, 430 + j * 74 + wob, y + 30, 58, 52, 12, P('#ffffff', 60))
                padlock(c, 880 + wob, y + 66, 1.0)
            else:
                rr(c, 120, y, 840, 112, 26, P('#f1f5f8'))
                text(c, lab, 150, y + 70, 34, '#5b7083', 900); text(c, val, 930, y + 74, fit(val, 54, 520), INK, 900, 'r')
            c.restore()
        if t > 2.0:
            k = pop((t - 2.0) / .28)
            c.save(); c.translate(600, 1456); c.rotate(-6); c.scale(2.2 - 1.2 * min(k, 1) if k < 1 else 1, 2.2 - 1.2 * min(k, 1) if k < 1 else 1)
            rr(c, -260, -62, 520, 124, 18, P('#ffffff', 235)); rr(c, -260, -62, 520, 124, 18, P(case.RED, stroke=10))
            text(c, 'YOU FIND IT.', 0, 28, 78, case.RED, 900, 'c'); c.restore()
        doctor(c, 150, 1620, .42, 'resident', t, la=10, ra=-12, mood='ok')
    return f


def k_moves(K):
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        a = 255 * ease((t + .1) / .3)
        text(c, 'You get', 540, 340, 80, '#ffffff', 900, 'c', a=a, shadow=.35); text(c, '4 moves.', 540, 480, 140, GOLD, 900, 'c', a=a, shadow=.35)
        c.drawCircle(900, 1200, 240, P(TEAL, 40, blur=80))
        doctor(c, 900, 1500, .62, 'resident', t, la=10, ra=-150 + math.sin(t * 6) * 12 if t > 2.5 else -12, mood='happy')
        for i, (ic, lab, sub) in enumerate(case.TILES):                # blocks fall and stack from the bottom up; 1 is Talk
            st = .3 + i * .5
            if t < st: continue
            p = clamp((t - st) / .22); dt = t - st - .22; yc = 1358 - i * 204          # 1 (Talk) lands first, at the bottom
            y = lerp(yc - 1300, yc, p * p); sq = 1 - .16 * math.exp(-dt * 16) * math.cos(dt * 34) if dt >= 0 else 1
            c.save(); c.translate(390, y + 92); c.scale(2 - sq, sq); c.translate(0, -92)
            rr(c, -330 + 6, -92 + 12, 660, 184, 40, P('#000000', 110, blur=16)); rr(c, -330, -92, 660, 184, 40, grad(-330, -92, 330, 92, TILE_BG[i]))
            rr(c, -330, -92, 660, 184, 40, P('#ffffff', 200, stroke=6))
            c.drawCircle(-232, 0, 62, P('#ffffff', 46)); icon(c, ic, -232, 0, 80)
            text(c, lab, -150, 4, 72, '#ffffff', 900); text(c, sub, -148, 54, fit(sub, 32, 440, 800), '#ffffff', 800, a=225)
            c.drawCircle(280, -48, 30, P(GOLD)); text(c, str(i + 1), 280, -34, 38, INK, 900, 'c')
            c.restore()
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_drop(K), D0), (k_card(K), D1), (k_lock(K), D2), (k_moves(K), D3), (cta2(f'{first} said everything.', 'Your turn, doctor.'), D4)]


def script(K):
    a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    return [(.12, K['quote'], D0 - .7), (a + .2, f"{K['name']}, {K['age']}. {K['problem']}. Triage {K['triage']}.", D1 - .4),
            (b + .15, 'The diagnosis? Nobody tells you. You find it.', D2 - .4), (c_ + .15, 'You get four moves. Talk. Examine. Tests. Treat.', D3 - .3),
            (e + .15, 'Your turn, doctor. Bedside Bay. Play free.', D4 - .3)]


def soundtrack(K, SC, wav):
    import sound
    a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3; n = len(K['quote'].split())
    cues = [(T0 + i * STEP + FALL, 'pop' if i % 3 == 0 else 'tick') for i in range(n)] + [(T0 + (n - 1) * STEP + FALL + .1, 'impact'), (a - .6, 'riser')]
    cues += [(a + .28, 'impact'), (a + 1.6, 'pop'), (b, 'whoosh')] + [(b + .45 + i * .28, 'tick') for i in range(5)] + [(b + 2.0, 'impact')]
    cues += [(c_, 'whoosh')] + [(c_ + .52 + i * .5, f'step:{i + 1}') for i in range(4)] + [(e - .6, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


def comp(SC, i):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, .5), (0, 2.4), (0, 4.6), (0, 5.8), (1, 0.2), (1, 3.2), (2, 1.0), (2, 3.4), (3, 1.0), (3, 3.3), (4, 3.0)]
        contact_sheet([frame(comp(SC, i), t) for i, t in pts], sys.argv[3], 6)
    elif sys.argv[2] == 'frame':
        save_jpg(frame(comp(SC, int(sys.argv[3])), float(sys.argv[4])), sys.argv[5])
    elif sys.argv[2] == 'phonemes':
        import sound
        for _, l, _ in script(K): print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[2]; wav = out[:-4] + '.wav'
        for r in soundtrack(K, SC, wav): print(r)
        render_video([(comp(SC, i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
