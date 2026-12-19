"""Case variant 25 — "Zoe, 30, just said this." ... "Lights down." Quote first on a glaring white screen: from the
first frame the patient's exact words are in big ink under a bright glare; when the voice has read them a dimmer
slider is dragged down and the whole ad goes dark (the same words now glow in white). Then her card lit by one soft
lamp (name, age, problem, triage and level from cases.json), then "No diagnosis on the chart. Just 4 moves."
Never reveals or hints at the diagnosis: the dimmer only answers what she said. Music: bright.
Video: python3 case_25_dimmer.py <case-id> <out.mp4>      Preview: ... <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from case_parts import *

D0, D1, D2, D3 = 5.7, 3.7, 5.0, 3.6
DIM = 4.1        # when the slider starts to move


def dark(c, t, lamp=True):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#0a1220', '#141c33']))
    if lamp:
        c.drawCircle(540, 760, 620, P('#ffd98a', 46 + 8 * math.sin(t * 2), blur=160))
        for j in range(14): ph = (t * .08 + j / 14) % 1; c.drawCircle(120 + (j * 197) % 860, 1500 - ph * 1100, 4 + j % 3, P('#ffe9b8', 90 * math.sin(ph * math.pi)))


def k_hook(K):
    first = K['name'].split()[0]; q = '“' + K['quote'] + '”'; size = 104
    lines = wrap(q, size, 900, 940)
    while len(lines) > 5: size -= 6; lines = wrap(q, size, 900, 940)
    def f(c, t):
        d = eio((t - DIM) / .8)
        c.drawRect(skia.Rect.MakeWH(W, H), P('#ffffff')); c.drawCircle(900, 420, 700 + math.sin(t * 3) * 30, P('#ffe27a', 150, blur=160))
        for j in range(12):      # glare rays turning
            a = j * math.pi / 6 + t * .25; p = skia.Path(); p.moveTo(900, 420); p.lineTo(900 + math.cos(a) * 2400, 420 + math.sin(a) * 2400); p.lineTo(900 + math.cos(a + .09) * 2400, 420 + math.sin(a + .09) * 2400); p.close(); c.drawPath(p, P('#ffd24a', 60))
        if d > 0: c.saveLayerAlpha(None, int(255 * d)); dark(c, t, False); c.restore()
        brand_bar(c)
        col = '#ffffff' if d > .5 else INK
        text(c, f'{first}, {K["age"]}, just said this:', 540, 372, 60, col, 900, 'c')
        for i, ln in enumerate(lines): text(c, ln, 80, 530 + i * size * 1.14, size, col, 900)
        by = 530 + len(lines) * size * 1.14 - 30
        rr(c, 140, by + 30, 800, 28, 14, P('#9aa7b3', 160)); kx = lerp(900, 180, d)           # the dimmer
        rr(c, 140, by + 30, kx - 140, 28, 14, P(GOLD))
        c.drawCircle(kx, by + 44, 50, P('#000000', 70, blur=12)); c.drawCircle(kx, by + 44, 46, P('#ffffff')); c.drawCircle(kx, by + 44, 46, P(INK, stroke=6)); c.drawCircle(kx, by + 44, 14, P(GOLD))
        text(c, 'LIGHTS', 540, by + 130, 38, col, 900, 'c')
        face(c, 230, by + 380, 140, K['skin'], K['hair'], K['style'], 'pain', t); pill(c, 230, by + 556, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 34)
        doctor(c, 850, by + 600, .62, 'resident', t, la=10, ra=-150 if DIM - .3 < t < DIM + 1.0 else -12, mood='ok'); pill(c, 850, by + 648, 'Dr John Smith', '#ffffff', INK, 32)
        if d > .7: pill(c, 560, by + 212, 'Lights down.', GOLD, INK, 46, pop((t - DIM - .6) / .3))
    return f


def k_card(K):
    def f(c, t):
        dark(c, t); brand_bar(c)
        title2(c, 'Better.', 'Now meet your patient.', 356, a=255 * ease((t + .1) / .3), size=110, sub_size=80, top_col=GOLD, col='#ffffff')
        kk = pop(t / .45); c.save(); c.translate(540, 980); c.scale(kk, kk); c.translate(-540, -980); pcard(c, K, t, 580, quote=False); c.restore()
        if t > 1.3:
            k2 = pop((t - 1.3) / .4); lab = 'DR JOHN SMITH  ·  YOUR PATIENT NOW'; w = tw(lab, 30) + 74
            c.save(); c.translate(540, 1250); c.scale(k2, k2); chip(c, -w / 2, -28, lab, GOLD, INK, 30, dot=INK); c.restore()
    return f


def k_moves(K):
    def f(c, t):
        dark(c, t); brand_bar(c)
        title2(c, 'No diagnosis on the chart.', 'Just 4 moves.', 356, a=255 * ease((t + .1) / .3), size=76, sub_size=120, top_col='#9fb8c8', col=GOLD)
        kk = pop((t - .1) / .4); c.save(); c.translate(540, 630); c.scale(kk, kk)
        rr(c, -480, -70 + 10, 960, 140, 36, P('#000000', 90, blur=18)); rr(c, -480, -70, 960, 140, 36, P('#ffffff')); text(c, 'Diagnosis', -440, 22, 60, RED, 900)
        rr(c, -60, -46, 500, 92, 20, P('#fff3d1')); rr(c, -60, -46, 500, 92, 20, P('#d99a1f', stroke=6)); text(c, '?', 190, 30, 80, '#d99a1f', 900, 'c'); c.restore()
        for i in range(4):
            k = pop((t - 1.9 - i * .6) / .35)
            if k > 0: tile(c, i, 60 + (i % 2) * 490, 740 + (i // 2) * 350, 470, 330, k, hot=int((t - 1.9) / .6) == i)
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_hook(K), D0), (k_card(K), D1), (k_moves(K), D2), (cta2(f'{first} is in your ER.', 'Work out what it is.'), D3)]


def script(K):
    first = K['name'].split()[0]; a, b, e = D0, D0 + D1, D0 + D1 + D2
    return [(.15, f"{first}, {K['age']}. {K['quote']}", DIM - .3), (DIM + .25, 'Lights down.', 1.2), (a + .2, f"{K['name']}. {K['problem']}. Triage {K['triage']}.", D1 - .4),
            (b + .15, 'No diagnosis on the chart. Just four moves. Talk. Examine. Tests. Treat.', D2 - .3), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D3 - .5)]


def soundtrack(K, SC, wav):
    import sound
    a, b, e = D0, D0 + D1, D0 + D1 + D2
    cues = [(.02, 'ding'), (DIM - .5, 'riser'), (DIM + .1, 'whoosh'), (DIM + .7, 'impact'), (a, 'whoosh'), (a + .3, 'pop'), (a + 1.3, 'ding')]
    cues += [(b - .2, 'whoosh')] + [(b + .1, 'pop'), (b + 1.9 + 0 * .6, 'tick')] + [(b + 1.9 + i * .6, f'step:{i + 1}') for i in range(4)] + [(e - .7, 'riser'), (e, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'bright', drop=DIM + .7, lift=b, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    run(build, script, soundtrack, [(0, 0.0), (0, 2.0), (0, 4.4), (0, 4.7), (0, 5.5), (1, 0.2), (1, 3.0), (2, 1.0), (2, 2.8), (2, 4.6), (3, 1.0), (3, 3.0)])
