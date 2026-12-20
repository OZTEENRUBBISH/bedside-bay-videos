"""Case variant 26 — "Joan, 68, just said this. Scratch it off." Quote first on a scratch card: from the first frame
the patient's exact words sit on a big white card under a silver layer that a gold coin scratches away line by line
while the voice reads them (the first words are already showing at 0 s). Then "That's all you get.", her card (name,
age, problem, triage and level from cases.json), then "Blank chart. You fill it in." with the four moves as a list.
Never reveals or hints at the diagnosis. Music: upbeat.
Video: python3 case_26_scratch.py <case-id> <out.mp4>      Preview: ... <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from case_parts import *

D0, D1, D2, D3 = 6.0, 3.6, 5.0, 3.6
S0, S1 = -.25, 4.3        # the coin scratches from S0 to S1 (so some words already show at 0 s)
CY = 450


def bg(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#3a1d6b', '#120a2b']))
    c.drawCircle(540, 800, 640, P('#b07cff', 30, blur=150))
    for j in range(16):
        ph = (t * .5 + j * .37) % 1; sparkle(c, 60 + (j * 263) % 960, 300 + (j * 419) % 1300, 26 * math.sin(ph * math.pi), 130, '#ffe9a8')


def k_hook(K):
    first = K['name'].split()[0]; q = '“' + K['quote'] + '”'; size = 100
    lines = wrap(q, size, 900, 860)
    while len(lines) > 5: size -= 6; lines = wrap(q, size, 900, 860)
    lh = size * 1.16; ch = len(lines) * lh + 90
    pts = []
    for r in range(len(lines)):      # the coin's path: one sweep per line of text, always in reading order
        yc = CY + 70 + r * lh + lh * .25
        xs = [110 + 860 * i / 40 for i in range(41)]
        pts += [(x, yc + math.sin(x / 70) * 22) for x in xs]
    def f(c, t):
        p = clamp((t - S0) / (S1 - S0)); n = max(2, int(p * len(pts)))
        bg(c, t); brand_bar(c)
        text(c, f'{first}, {K["age"]}, just said this:', 540, 372, 60, '#ffffff', 900, 'c', shadow=.35)
        card(c, 60, CY, 960, ch, 44)
        for i, ln in enumerate(lines): text(c, ln, 110, CY + 70 + i * lh + size * .6, size, INK, 900)
        if p < 1:
            c.saveLayer(skia.Rect.MakeXYWH(60, CY, 960, ch), None)
            c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(60, CY, 960, ch), 44, 44), True)
            c.drawRect(skia.Rect.MakeXYWH(60, CY, 960, ch), grad(60, CY, 1020, CY + ch, ['#c9ced6', '#8d95a1', '#d8dce2', '#9aa2ad']))
            for j in range(-6, 16): c.drawLine(60 + j * 90, CY + ch, 60 + j * 90 + ch * .6, CY, P('#ffffff', 50, stroke=14, cap=False))
            for r in range(len(lines)): text(c, 'SCRATCH  ·  SCRATCH  ·  SCRATCH', 540, CY + 70 + r * lh + size * .55, 44, '#6b7482', 900, 'c', a=120)
            c.restore()
            pa = skia.Path(); pa.moveTo(*pts[0])
            for x, y in pts[1:n]: pa.lineTo(x, y)
            cl = P('#000000', stroke=lh * 1.25); cl.setBlendMode(skia.BlendMode.kClear); c.drawPath(pa, cl)
            c.restore()
            x, y = pts[n - 1]
            for j in range(7):      # flakes
                ph = (t * 3 + j / 7) % 1; c.drawCircle(x + math.cos(j * 2.4) * 110 * ph, y + 40 + ph * 150 + math.sin(j) * 20, 9 * (1 - ph) + 3, P('#b7bec8', 255 * (1 - ph)))
            c.save(); c.translate(x, y); c.rotate(math.sin(t * 22) * 10)
            c.drawCircle(0, 8, 74, P('#000000', 90, blur=14)); c.drawCircle(0, 0, 72, P('#d99a1f')); c.drawCircle(0, 0, 60, P(GOLD)); sparkle(c, 0, 0, 40, 255, '#fff4cf'); c.restore()
        by = CY + ch
        face(c, 230, by + 250, 140, K['skin'], K['hair'], K['style'], 'pain', t); pill(c, 230, by + 426, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 34)
        doctor(c, 850, by + 470, .62, 'resident', t, la=10, ra=-150 if t > S1 else -12, mood='ok'); pill(c, 850, by + 518, 'Dr John Smith', '#ffffff', INK, 32)
        if t > S1 + .15: pill(c, 540, by + 70, 'That’s all you get.', GOLD, INK, 52, pop((t - S1 - .15) / .3))
        elif t < S1: pill(c, 540, by + 70, 'Scratch it off.', '#ffffff', INK, 44, pop((t + .3) / .3))
    return f


def k_card(K):
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'No more clues.', 'She’s your patient now.' if K.get('style') in ('long', 'bob') else 'Your patient now.', 356, a=255 * ease((t + .1) / .3), size=110, sub_size=78)
        kk = pop(t / .45); c.save(); c.translate(540, 860); c.scale(kk, kk); c.translate(-540, -860); pcard(c, K, t, 580, quote=False); c.restore()
        if t > 1.2:
            k2 = pop((t - 1.2) / .4); lab = 'DR JOHN SMITH  ·  YOUR CALL'; w = tw(lab, 30) + 74
            c.save(); c.translate(540, 1250); c.scale(k2, k2); chip(c, -w / 2, -28, lab, GOLD, INK, 30, dot=INK); c.restore()
    return f


def k_moves(K):
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'Blank chart.', 'You fill it in.', 366, a=255 * ease((t + .1) / .3), size=116, sub_size=92)
        for i in range(4):
            k = pop((t - 1.5 - i * .6) / .35)
            if k > 0: tile(c, i, 60, 570 + i * 196, 960, 172, k, hot=int((t - 1.5) / .6) == i)
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_hook(K), D0), (k_card(K), D1), (k_moves(K), D2), (cta2(f'{first} is in your ER.', 'What do you do first?'), D3)]


def script(K):
    first = K['name'].split()[0]; a, b, e = D0, D0 + D1, D0 + D1 + D2
    return [(.15, f"{first}, {K['age']}. {K['quote']}", S1 - .1), (S1 + .2, "That's all you get.", D0 - S1 - .4), (a + .2, f"{K['name']}. {K['problem']}. Triage {K['triage']}.", D1 - .4),
            (b + .15, 'Blank chart. You fill it in. Talk. Examine. Tests. Treat.', D2 - .3), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D3 - .5)]


def soundtrack(K, SC, wav):
    import sound
    a, b, e = D0, D0 + D1, D0 + D1 + D2
    cues = [(.02, 'pop')] + [(.3 + j * .5, 'tick') for j in range(8)] + [(S1 - .4, 'riser'), (S1 + .1, 'cash'), (a, 'whoosh'), (a + .3, 'pop'), (a + 1.2, 'ding')]
    cues += [(b - .2, 'whoosh'), (b + .1, 'pop')] + [(b + 1.5 + i * .6, f'step:{i + 1}') for i in range(4)] + [(e - .7, 'riser'), (e, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=S1 + .1, lift=b, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    run(build, script, soundtrack, [(0, 0.0), (0, 1.2), (0, 2.6), (0, 4.0), (0, 5.2), (1, 0.2), (1, 3.0), (2, 1.0), (2, 2.4), (2, 4.6), (3, 1.0), (3, 3.0)])
