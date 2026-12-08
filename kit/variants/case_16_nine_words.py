"""Case variant 16 — "Count the words." Quote first, and nothing else: on a bright gold screen the patient's exact words
slam in one at a time in giant type from the very first frame while a counter ticks up with each word ("9 WORDS").
"That's all you get." Then the patient's card (name, age, problem, triage and level from cases.json), then the count
goes down: N words, 4 moves (Talk, Examine, Tests, Treat) with Dr John Smith, and a gold scoreboard: N words, 4 moves,
0 hints, diagnosis not given. Never reveals the diagnosis. The word count is taken from the quote itself.
Music: tense.
Video: python3 case_16_nine_words.py <case-id> <out.mp4>      Preview: python3 case_16_nine_words.py <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>           Voice check: ... <case-id> phonemes"""
from common import *
import case
from case import card, chip, TRI

D0, D1, D2, D3, D4 = 4.5, 3.9, 4.1, 3.6, 3.3
W0, WSTEP = .1, .33       # first word, then one word every WSTEP seconds (matches the voice)
RED = '#e5484d'
NUM = ['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen']


def gold(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#ffd15c', '#f5a524']))
    for i in range(14):  # slow sun rays turning behind everything
        a = i * math.pi / 7 + t * .18; pth = skia.Path(); pth.moveTo(540, 900)
        pth.lineTo(540 + math.cos(a) * 2400, 900 + math.sin(a) * 2400); pth.lineTo(540 + math.cos(a + .11) * 2400, 900 + math.sin(a + .11) * 2400); pth.close()
        c.drawPath(pth, P('#ffffff', 26))


def k_words(K):
    words = ('“' + K['quote'] + '”').split(); N = len(words); first = K['name'].split()[0]; size = 128
    lines = wrap(' '.join(words), size, 900, 900)
    while len(lines) > 5: size -= 6; lines = wrap(' '.join(words), size, 900, 900)
    ASK = W0 + N * WSTEP + .25
    def f(c, t):
        gold(c, t); brand_bar(c)
        text(c, f'{first}, {K["age"]}, just said:', 540, 356, 56, INK, 900, 'c')
        n = min(N, 1 + int(max(0, t - W0) / WSTEP)); y0 = 520; lh = size * 1.1; i = 0
        for li, ln in enumerate(lines):
            x = 76
            for w in ln.split():
                if i < n:
                    tt = t - W0 - i * WSTEP if i else 1; s = lerp(1.5, 1, ease(tt / .12)); new = i == n - 1 and t < ASK
                    ww = tw(w, size, 900)
                    c.save(); c.translate(x + ww / 2, y0 + li * lh - size * .32); c.scale(s, s)
                    if new: rr(c, -ww / 2 - 14, -size * .52, ww + 28, size * 1.04, 18, P(INK))
                    text(c, w, 0, size * .32, size, '#ffffff' if new else INK, 900, 'c'); c.restore()
                x += tw(w + ' ', size, 900); i += 1
        by = y0 + len(lines) * lh + 40                      # the counter
        bump = 1 + .16 * clamp(1 - ((t - W0) % WSTEP) / .14) if t < ASK else 1
        c.save(); c.translate(250, by + 120); c.scale(bump, bump)
        c.drawCircle(0, 10, 124, P('#000000', 70, blur=18)); c.drawCircle(0, 0, 120, P(INK)); c.drawCircle(0, 0, 120, P('#ffffff', stroke=8))
        text(c, str(n), 0, 56, 160, GOLD, 900, 'c'); c.restore()
        text(c, 'WORDS' if n != 1 else 'WORD', 410, by + 110, 92, INK, 900)
        text(c, 'so far' if n < N else 'in total', 414, by + 172, 50, '#6b4a00', 800)
        c.drawCircle(880, by + 330, 210, P('#ffffff', 70, blur=70))
        doctor(c, 880, by + 520, .6, 'resident', t, la=10, ra=-12, mood='ok')
        pill(c, 860, by + 566, 'Dr John Smith', '#ffffff', INK, 32)
        if t > ASK: pill(c, 350, by + 360, 'That’s all you get.', INK, '#ffffff', 54, pop((t - ASK) / .3))
    return f


def k_card(K):
    N = len(K['quote'].split()); q = '“' + K['quote'] + '”'; nm = f"{K['name']}, {K['age']}"; tc = TRI[K['triage']]
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, f'{N} words from', nm + '.', 356, a=255 * ease((t + .1) / .3), size=84, sub_size=100, top_col='#ffffff', col=GOLD)
        kk = pop(t / .45); c.save(); c.translate(540, 980); c.scale(kk, kk); c.translate(-540, -980)
        card(c, 60, 560, 900, 800, 48)
        ring = (t * .9) % 1
        c.drawCircle(510, 780, 150 + ring * 50, P(tc, 150 * (1 - ring), stroke=8))
        face(c, 510, 780, 150, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, nm, 510, 1020, fit(nm, 80, 820), INK, 900, 'c')
        labs = [(K['problem'], '#e2f4f1', TEAL_D), (f"Triage {K['triage']}", tc, INK if K['triage'] == 3 else '#ffffff'), (K['level'], '#eef2f6', '#5b7083')]
        tot = sum(tw(l, 34) + 44 for l, _, _ in labs) + 28; x = 510 - tot / 2
        for j, (l, b, fg) in enumerate(labs):
            if t > .35 + j * .15: chip(c, x, 1054, l, b, fg, 34)
            x += tw(l, 34) + 44 + 14
        c.drawLine(110, 1150, 910, 1150, P('#e4eaf0', stroke=3))
        size = 44; lines = wrap(q, size, 700, 800)
        for i, ln in enumerate(lines[:3]): text(c, ln, 510, 1216 + i * 58, size, '#33475b', 700, 'c', a=255 * ease((t - .6) / .4))
        c.restore()
        if t > 1.5:
            k2 = pop((t - 1.5) / .4); lab = 'DR JOHN SMITH  ·  YOUR PATIENT NOW'; w = tw(lab, 30) + 74
            c.save(); c.translate(510, 1440); c.scale(k2, k2); chip(c, -w / 2, -28, lab, INK, '#ffffff', 30, dot=TEAL); c.restore()
    return f


def k_moves(K):
    N = len(K['quote'].split())
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, f'{N} words.', '4 moves.', 368, a=255 * ease((t + .1) / .3), size=120, sub_size=120, top_col='#9fb8c8', col=GOLD)
        c.drawCircle(850, 1150, 260, P(TEAL, 40, blur=80))
        doctor(c, 850, 1520, .8, 'resident', t, la=10, ra=-150 + math.sin(t * 6) * 12 if t > 2.9 else -12, mood='happy')
        for i, (ic, lab, sub) in enumerate(case.TILES):
            k = ease((t - .5 - i * .6) / .3)
            if k <= 0: continue
            y = 610 + i * 196; now = int((t - .5) / .6) == i and t < 2.9
            c.save(); c.translate((1 - k) * -700, 0)
            rr(c, 60, y + 10, 640, 170, 40, P('#000000', 90, blur=18)); rr(c, 60, y, 640, 170, 40, P('#ffffff'))
            if now: rr(c, 60, y, 640, 170, 40, P(GOLD, stroke=10))
            c.drawCircle(150, y + 85, 58, P(TEAL)); icon(c, ic, 150, y + 85, 70, '#ffffff')
            text(c, lab, 236, y + 84, 62, INK, 900); text(c, sub, 238, y + 132, 30, '#5b7083', 700)
            c.drawCircle(660, y + 40, 26, P(INK)); text(c, str(i + 1), 660, y + 52, 32, '#ffffff', 900, 'c')
            c.restore()
    return f


def k_score(K):
    N = len(K['quote'].split()); first = K['name'].split()[0]
    rows = [(str(N), f'words from {first}', INK, '#ffffff'), ('4', 'moves for you', INK, '#ffffff'), ('0', 'hints', RED, '#ffffff')]
    def f(c, t):
        gold(c, t); brand_bar(c)
        text(c, 'The score so far:', 540, 372, 72, INK, 900, 'c')
        for i, (num, lab, bgc, fg) in enumerate(rows):
            k = pop((t - .15 - i * .55) / .3)
            if k <= 0: continue
            y = 470 + i * 250
            c.save(); c.translate(540, y + 105); c.scale(k, k)
            rr(c, -480, -105 + 12, 960, 210, 50, P('#000000', 80, blur=20)); rr(c, -480, -105, 960, 210, 50, P(bgc))
            text(c, num, -330, 62, 180, GOLD if i < 2 else '#ffffff', 900, 'c'); text(c, lab, -200, 34, fit(lab, 76, 640), fg, 900)
            c.restore()
        if t > 2.0:
            k = pop((t - 2.0) / .3)
            c.save(); c.translate(540, 1330); c.scale(k, k); c.rotate(-3)
            rr(c, -400, -70 + 10, 800, 140, 30, P('#000000', 70, blur=16)); rr(c, -400, -70, 800, 140, 30, P('#ffffff')); rr(c, -388, -58, 776, 116, 22, P(RED, stroke=8))
            text(c, 'DIAGNOSIS: NOT GIVEN', 0, 22, 60, RED, 900, 'c'); c.restore()
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_words(K), D0), (k_card(K), D1), (k_moves(K), D2), (k_score(K), D3), (cta2(f'{first} is waiting.', 'Take the case.'), D4)]


def script(K):
    first = K['name'].split()[0]; n = NUM[len(K['quote'].split())]; a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    return [(W0, K['quote'], 3.1), (W0 + 3.25, 'That is all you get.', 1.1), (a + .2, f"{K['name']}, {K['age']}. {K['problem']}. Triage {K['triage']}.", D1 - .5),
            (b + .15, f'{n} words. Four moves. Talk. Examine. Tests. Treat.', D2 - .4), (c_ + .2, 'Hints? Zero. Nobody tells you the diagnosis.', D3 - .4),
            (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D4 - .3)]


def soundtrack(K, SC, wav):
    import sound
    a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3; n = len(K['quote'].split())
    cues = [(W0 + i * WSTEP, 'pop') for i in range(n)] + [(W0 + n * WSTEP + .25, 'ding'), (a - .5, 'riser'), (a, 'impact'), (a + 1.5, 'pop')]
    cues += [(b - .2, 'whoosh')] + [(b + .5 + i * .6, f'step:{i + 1}') for i in range(4)]
    cues += [(c_, 'whoosh')] + [(c_ + .15 + i * .55, 'impact') for i in range(3)] + [(c_ + 2.0, 'beep'), (e - .7, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


def comp(SC, i):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, 1.2), (0, 2.6), (0, 4.3), (1, 0.2), (1, 3.5), (2, 1.2), (2, 3.9), (3, 0.9), (3, 3.4), (4, 3.0)]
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
