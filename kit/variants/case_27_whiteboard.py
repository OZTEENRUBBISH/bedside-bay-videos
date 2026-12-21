"""Case variant 27 — "Ethan, 19, just said this. Write it down." Quote first on the ward whiteboard: from the first frame
the patient's exact words are being written across a big whiteboard by a marker, word by word, while the voice reads
them (the first words are already on the board at 0 s). Then "That's all he said.", his card (name, age, problem,
triage and level from cases.json), then "Marker down. Your move." with the four moves as a 2x2 grid.
Never reveals or hints at the diagnosis. Music: tense.
Video: python3 case_27_whiteboard.py <case-id> <out.mp4>      Preview: ... <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from case_parts import *

D0, D1, D2, D3 = 6.2, 3.6, 4.8, 3.6
S0, S1 = -.5, 4.4        # the marker writes from S0 to S1 (so the first words are already there at 0 s)
BY = 440                 # top of the board
MARK = '#1d4fd8'


def bg(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#0f5d63', '#083238']))
    for x in range(0, W, 180): c.drawLine(x, 0, x, H, P('#ffffff', 10, stroke=3))      # wall tiles
    for y in range(0, H, 180): c.drawLine(0, y, W, y, P('#ffffff', 10, stroke=3))
    c.drawCircle(540, 760, 620, P('#7ff0e0', 26, blur=150))


def she(K): return K.get('style') in ('long', 'bob')


def k_hook(K):
    first = K['name'].split()[0]; q = '“' + K['quote'] + '”'; size = 96
    lines = wrap(q, size, 900, 840)
    while len(lines) > 5: size -= 6; lines = wrap(q, size, 900, 840)
    lh = size * 1.2; bh = len(lines) * lh + 150
    widths = [tw(ln, size, 900) for ln in lines]; total = sum(widths)
    def f(c, t):
        p = clamp((t - S0) / (S1 - S0)); done = p * total
        bg(c, t); brand_bar(c)
        text(c, f'{first}, {K["age"]}, just said this:', 540, 372, 60, '#ffffff', 900, 'c', shadow=.35)
        rr(c, 44, BY + 14, 992, bh, 30, P('#000000', 100, blur=22)); rr(c, 44, BY, 992, bh, 30, P('#c5ccd4')); rr(c, 62, BY + 18, 956, bh - 36, 16, P('#fbfcfd'))
        rr(c, 62, BY + 18, 956, 60, 16, P('#eef2f6')); text(c, 'BAY 4  ·  NEW PATIENT', 96, BY + 62, 32, '#7b8a99', 900)
        c.drawCircle(960, BY + 48, 14, P('#e5484d'))
        mx = my = None
        for i, ln in enumerate(lines):
            y = BY + 104 + i * lh + size * .78
            if done <= 0: break
            k = clamp(done / widths[i]); done -= widths[i]
            c.save(); c.clipRect(skia.Rect.MakeXYWH(90, y - size, widths[i] * k + 6, size * 1.4)); text(c, ln, 96, y, size, MARK, 900); c.restore()
            if k < 1: mx, my = 96 + widths[i] * k, y - size * .3
        rr(c, 380, BY + bh - 10, 320, 26, 8, P('#aab3bd'))                                 # marker tray
        if p < 1 and mx is not None:                                                         # the marker, writing
            c.save(); c.translate(mx + 16, my + math.sin(t * 30) * 10); c.rotate(32)
            rr(c, -6, -8, 12, 26, 4, P(MARK)); rr(c, -20, -150, 40, 146, 14, P('#ffffff')); rr(c, -20, -150, 40, 146, 14, P('#8a96a3', stroke=4)); rr(c, -20, -110, 40, 50, 0, P(MARK)); c.restore()
        else:
            rr(c, 470, BY + bh - 36, 150, 28, 12, P('#ffffff')); rr(c, 470, BY + bh - 36, 150, 28, 12, P('#8a96a3', stroke=3)); rr(c, 510, BY + bh - 36, 50, 28, 0, P(MARK))
        by = BY + bh
        face(c, 230, by + 290, 140, K['skin'], K['hair'], K['style'], 'pain', t); pill(c, 230, by + 466, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 34)
        doctor(c, 850, by + 510, .62, 'resident', t, la=10, ra=-150 if t > S1 else -12, mood='ok'); pill(c, 850, by + 558, 'Dr John Smith', '#ffffff', INK, 32)
        if t > S1 + .15: pill(c, 540, by + 90, 'That’s all she said.' if she(K) else 'That’s all he said.', GOLD, INK, 52, pop((t - S1 - .15) / .3))
        elif t < S1: pill(c, 540, by + 90, 'Write it down.', '#ffffff', INK, 44, pop((t + .3) / .3))
    return f


def k_card(K):
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'One sentence.', 'Now it’s your case.', 356, a=255 * ease((t + .1) / .3), size=110, sub_size=78)
        dx = (1 - ease(t / .4)) * 900; c.save(); c.translate(dx, 0); pcard(c, K, t, 580, quote=False); c.restore()      # slides in from the side
        if t > 1.2:
            k2 = pop((t - 1.2) / .4); lab = 'DR JOHN SMITH  ·  YOUR CALL'; w = tw(lab, 30) + 74
            c.save(); c.translate(540, 1250); c.scale(k2, k2); chip(c, -w / 2, -28, lab, GOLD, INK, 30, dot=INK); c.restore()
    return f


def k_moves(K):
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'Marker down.', 'Your move.', 366, a=255 * ease((t + .1) / .3), size=116, sub_size=92)
        for i in range(4):
            k = pop((t - 1.3 - i * .55) / .35)
            if k > 0: tile(c, i, 60 + (i % 2) * 490, 570 + (i // 2) * 420, 470, 390, k, hot=int((t - 1.3) / .55) == i)
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_hook(K), D0), (k_card(K), D1), (k_moves(K), D2), (cta2(f'{first} is in your ER.', 'What do you do first?'), D3)]


def script(K):
    first = K['name'].split()[0]; a, b, e = D0, D0 + D1, D0 + D1 + D2
    return [(.15, f"{first}, {K['age']}. {K['quote']}", S1 - .1), (S1 + .25, "That's all she said." if she(K) else "That's all he said.", D0 - S1 - .45),
            (a + .2, f"{K['name']}. {K['problem']}. Triage {K['triage']}.", D1 - .4),
            (b + .15, 'Marker down. Your move. Talk. Examine. Tests. Treat.', D2 - .3), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D3 - .5)]


def soundtrack(K, SC, wav):
    import sound
    a, b, e = D0, D0 + D1, D0 + D1 + D2
    cues = [(.02, 'pop')] + [(.25 + j * .38, 'tick') for j in range(11)] + [(S1 - .4, 'riser'), (S1 + .1, 'impact'), (a, 'whoosh'), (a + .35, 'pop'), (a + 1.2, 'ding')]
    cues += [(b - .2, 'whoosh'), (b + .1, 'pop')] + [(b + 1.3 + i * .55, f'step:{i + 1}') for i in range(4)] + [(e - .7, 'riser'), (e, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=S1 + .1, lift=b, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    run(build, script, soundtrack, [(0, 0.0), (0, 1.2), (0, 2.6), (0, 4.0), (0, 5.4), (1, 0.15), (1, 3.0), (2, 1.0), (2, 2.4), (2, 4.6), (3, 1.0), (3, 3.0)])
