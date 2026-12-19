"""Case variant 23 — "Just said this. Now read it again." Planned extra from the 14 Dec review, in the style of
"9 words. That's all you get." and "She just skipped the whole line.": the patient's exact words fill the screen from
the very first frame with one plain framing line. Here they sit in big ink on a cream page; a yellow marker runs
through them in time with the voice (read 1), then a NOW READ IT AGAIN stamp lands and a second, teal marker runs
through faster in silence (read 2). Then the patient's card (name, age, problem, triage and level from cases.json),
the four moves, and "The diagnosis? Not given." Never reveals or hints at the diagnosis: every word gets the same marker.
Music: tense.
Video: python3 case_23_read_twice.py <case-id> <out.mp4>      Preview: ... <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>           Voice check: ... <case-id> phonemes"""
from case_parts import *

D0, D1, D2, D3, D4 = 5.7, 3.6, 3.9, 3.0, 3.6
R1, R1D, R2, R2D = .15, 3.4, 4.3, 1.1        # when each read starts and how long the marker takes


def page(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#fff8e6', '#f4e6c3']))
    for i in range(12): c.drawLine(0, 470 + i * 120 + math.sin(t + i) * 2, W, 470 + i * 120, P('#b9a36a', 50, stroke=3, cap=False))
    c.drawLine(64, 0, 64, H, P('#e5484d', 70, stroke=4, cap=False))


def k_words(K):
    first = K['name'].split()[0]; q = '“' + K['quote'] + '”'; words = q.split(); N = len(words); size = 112
    lines = wrap(q, size, 900, 930)
    while len(lines) > 5: size -= 6; lines = wrap(q, size, 900, 930)
    lh = size * 1.16; y0 = 540; pos = []
    for li, ln in enumerate(lines):
        x = 80
        for w in ln.split(): pos.append((x, y0 + li * lh, tw(w, size, 900))); x += tw(w + ' ', size, 900)
    def f(c, t):
        page(c, t); brand_bar(c)
        text(c, f'{first}, {K["age"]}, just said this:', 540, 372, 60, INK, 900, 'c')
        for col, s0, dur in (('#ffd84d', R1, R1D), ('#7fe0d2', R2, R2D)):
            for i, (x, y, ww) in enumerate(pos):
                k = clamp(((t - s0) / dur * N) - i)
                if k > 0: rr(c, x - 10, y - size * .78, (ww + 20) * k, size * 1.0, 14, P(col, 235))
        for (x, y, ww), w in zip(pos, words): text(c, w, x, y, size, INK, 900)
        by = y0 + len(lines) * lh - 20
        two = t > R2 - .45
        pill(c, 250, by + 60, 'READ 2' if two else 'READ 1', '#0f766e' if two else INK, '#ffffff', 44, 1 + .2 * clamp(1 - (t - (R2 - .45)) / .25) if two else 1)
        face(c, 210, by + 300, 130, K['skin'], K['hair'], K['style'], 'pain', t)
        pill(c, 210, by + 466, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 34)
        doctor(c, 880, by + 500, .58, 'resident', t, la=10, ra=-12, mood='ok'); pill(c, 870, by + 548, 'Dr John Smith', '#ffffff', INK, 32)
        if two: stamp(c, 'NOW READ IT AGAIN', 700, by + 56, pop((t - (R2 - .45)) / .3), 560, 46, -3)
    return f


def k_card(K):
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, 'That was', f'{K["name"]}, {K["age"]}.', 356, a=255 * ease((t + .1) / .3), size=84, sub_size=96, top_col='#ffffff', col=GOLD)
        kk = pop(t / .45); c.save(); c.translate(540, 980); c.scale(kk, kk); c.translate(-540, -980); pcard(c, K, t, 580, quote=False); c.restore()
        if t > 1.3:
            k2 = pop((t - 1.3) / .4); lab = 'DR JOHN SMITH  ·  YOUR PATIENT NOW'; w = tw(lab, 30) + 74
            c.save(); c.translate(540, 1250); c.scale(k2, k2); chip(c, -w / 2, -28, lab, GOLD, INK, 30, dot=INK); c.restore()
    return f


def k_moves(K):
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, 'You read it twice.', 'Now you get 4 moves.', 356, a=255 * ease((t + .1) / .3), size=84, sub_size=84, top_col='#9fb8c8', col=GOLD)
        for i in range(4):
            k = pop((t - .45 - i * .55) / .35)
            if k > 0: tile(c, i, 60 + (i % 2) * 490, 560 + (i // 2) * 400, 470, 370, k, hot=int((t - .45) / .55) == i)
    return f


def k_none(K):
    def f(c, t):
        page(c, t); brand_bar(c)
        text(c, 'The diagnosis?', 540, 420, 110, INK, 900, 'c')
        c.drawCircle(540, 900, 300, P('#ffffff', 150, blur=60))
        doctor(c, 540, 1280, 1.0, 'resident', t, la=10, ra=-140, mood='ok')
        for j in range(3): text(c, '?', 760 + j * 70, 700 - j * 60 + math.sin(t * 4 + j) * 10, 90 + j * 20, '#d99a1f', 900, 'c', a=255 * ease((t - .2 - j * .2) / .3))
        if t > .9: stamp(c, 'NOT GIVEN', 540, 1420, pop((t - .9) / .3), 620, 84, -4)
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_words(K), D0), (k_card(K), D1), (k_moves(K), D2), (k_none(K), D3), (cta2(f'{first} is waiting.', 'Take the case.'), D4)]


def script(K):
    first = K['name'].split()[0]; a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    return [(R1, K['quote'], R1D + .3), (R2 - .35, 'Now read it again.', 1.5), (a + .2, f"{K['name']}, {K['age']}. {K['problem']}. Triage {K['triage']}.", D1 - .4),
            (b + .15, 'You get four moves. Talk. Examine. Tests. Treat.', D2 - .3), (c_ + .15, 'The diagnosis? Not given.', D3 - .3),
            (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D4 - .5)]


def soundtrack(K, SC, wav):
    import sound
    a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3; n = len(K['quote'].split())
    cues = [(.02, 'whoosh'), (R2 - .45, 'impact')] + [(R2 + i * R2D / n, 'tick') for i in range(n)] + [(a - .5, 'riser'), (a, 'impact'), (a + 1.3, 'ding')]
    cues += [(b - .2, 'whoosh')] + [(b + .45 + i * .55, f'step:{i + 1}') for i in range(4)] + [(c_, 'whoosh'), (c_ + .9, 'impact'), (c_ + 1.0, 'beep'), (e - .7, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    run(build, script, soundtrack, [(0, 0.0), (0, 1.8), (0, 3.4), (0, 4.0), (0, 5.2), (1, 0.2), (1, 3.0), (2, 1.3), (2, 3.6), (3, 0.5), (3, 2.6), (4, 3.0)])
