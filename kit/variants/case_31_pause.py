"""Case variant 31 — "Bob, 74, just said this. Pause to pick your first move." Quote first and a pause game put to the
viewer (a new mechanic after "just asked you a question", "You get 5 seconds" and "Guess the triage"): from the first
frame the patient's exact words sit on a big card over the four moves (Talk, Examine, Tests, Treat) as a 2x2 grid,
with a gold frame jumping between them ten times a second: pause the video and the tile you land on is your first move.
Then "What did you get? Comment your number." with the patient's card (name, age, problem, triage, level), then
"One move down. The diagnosis? Hidden." The diagnosis is never revealed or hinted at. Music: upbeat.
Video: python3 case_31_pause.py <case-id> <out.mp4>      Preview: ... <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from case_parts import *

D0, D1, D2, D3 = 7.2, 4.2, 4.2, 3.6
ASK = 4.1       # when the voice says to pause
CY = 420
SEQ = [0, 2, 1, 3, 2, 0, 3, 1, 0, 3, 2, 1, 3, 0, 1, 2]


def bg(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#3a1d6e', '#120a33']))
    c.drawCircle(540, 800, 640, P('#c86bff', 34, blur=150))
    for j in range(9):      # slow diagonal stripes, like a game-show floor
        x = ((t * 60 + j * 240) % 2160) - 540
        q = skia.Path(); q.moveTo(x, H); q.lineTo(x + 520, 0); q.lineTo(x + 600, 0); q.lineTo(x + 80, H); q.close(); c.drawPath(q, P('#ffffff', 10))


def grid(c, y, t, hot=True):
    h = SEQ[int(t * 10) % len(SEQ)]
    for i in range(4):
        tile(c, i, 60 + (i % 2) * 490, y + (i // 2) * 306, 470, 290, 1.0, hot=hot and i == h)


def k_hook(K):
    first = K['name'].split()[0]; q = '“' + K['quote'] + '”'; size = 88
    lines = wrap(q, size, 900, 860)
    while len(lines) > 3: size -= 6; lines = wrap(q, size, 900, 860)
    lh = size * 1.14; ch = len(lines) * lh + 70; by = CY + ch
    def f(c, t):
        bg(c, t); brand_bar(c)
        text(c, f'{first}, {K["age"]}, just said this:', 540, 360, 60, '#ffffff', 900, 'c', shadow=.35)
        card(c, 60, CY, 960, ch, 44)
        for i, ln in enumerate(lines): text(c, ln, 110, CY + 52 + i * lh + size * .6, size, INK, 900)
        lab = 'PAUSE to pick your first move.' if t < ASK else 'PAUSE NOW. That’s your first move.'
        pill(c, 540, by + 84, lab, GOLD, INK, fit(lab, 56, 880), 1 + (.05 if t >= ASK else .025) * math.sin(t * 7))
        grid(c, by + 160, t)
    return f, by


def k_got(K):
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'What did you get?', 'Comment your number.', 372, size=112, sub_size=84)
        kk = pop((t - .15) / .45)
        if kk > 0: c.save(); c.translate(540, 860); c.scale(kk, kk); c.translate(-540, -860); pcard(c, K, max(0, t - .15), 580, quote=False); c.restore()
        for i, (ic, lab, _) in enumerate(case.TILES):
            k = pop((t - 1.0 - i * .3) / .35)
            if k <= 0: continue
            x = 150 + i * 260
            c.save(); c.translate(x, 1330); c.scale(k, k)
            c.drawCircle(0, 8, 96, P('#000000', 80, blur=12)); c.drawCircle(0, 0, 96, P('#ffffff')); c.drawCircle(0, 0, 84, P(COLS[i])); icon(c, ic, 0, 0, 96, '#ffffff')
            c.drawCircle(-70, -70, 34, P(GOLD)); text(c, str(i + 1), -70, -55, 42, INK, 900, 'c')
            text(c, lab, 0, 156, 46, '#ffffff', 900, 'c', shadow=.35)
            c.restore()
    return f


def padlock(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawArc(skia.Rect.MakeXYWH(-34, -78, 68, 90), 180, 180, False, P('#8a6a1f', stroke=16, cap=False))
    rr(c, -56, -36, 112, 92, 18, P(GOLD)); c.drawCircle(0, 2, 13, P(INK)); rr(c, -5, 2, 10, 30, 5, P(INK)); c.restore()


def k_hidden(K):
    first = K['name'].split()[0]
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'One move down.', 'The diagnosis? Hidden.', 366, a=255 * ease((t + .1) / .3), size=104, sub_size=84)
        k = pop((t - .3) / .4)
        if k > 0:
            c.save(); c.translate(540, 700); c.scale(k, k); c.translate(-540, -700)
            card(c, 60, 580, 960, 240, 44)
            text(c, 'DIAGNOSIS', 110, 652, 36, '#5b7083', 900)
            rr(c, 110, 680, 700, 104, 26, P('#f3f6f9')); rr(c, 110, 680, 700, 104, 26, P('#cfd9e2', stroke=4))
            text(c, '?   ?   ?', 460, 758, 76, '#8a9bab', 900, 'c')
            padlock(c, 900, 730, 1 + .05 * math.sin(t * 8))
            c.restore()
        k2 = pop((t - 1.1) / .4)
        if k2 > 0: pill(c, 540, 930, '3 moves to go. Your call.', GOLD, INK, 60, k2)
        face(c, 790, 1250, 170, K['skin'], K['hair'], K['style'], 'pain', t); pill(c, 790, 1462, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 38)
        doctor(c, 280, 1500, .8, 'resident', t, la=10, ra=-14, mood='ok'); pill(c, 280, 1548, 'Dr John Smith', '#ffffff', INK, 36)
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_hook(K)[0], D0), (k_got(K), D1), (k_hidden(K), D2), (cta2(f'{first} is in your ER.', 'Pick your first move.'), D3)]


def script(K):
    first = K['name'].split()[0]; a, b, e = D0, D0 + D1, D0 + D1 + D2
    return [(.15, f"{first}, {K['age']}. {K['quote']}", ASK - .3), (ASK, "Pause now. That's your first move.", D0 - ASK - .2),
            (a + .2, 'What did you get? Comment your number.', D1 - .5),
            (b + .15, 'One move down. And nobody tells you the diagnosis.', D2 - .4), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D3 - .5)]


def soundtrack(K, SC, wav):
    import sound
    a, b, e = D0, D0 + D1, D0 + D1 + D2
    cues = [(.02, 'pop')] + [(.4 + j * .4, 'tick') for j in range(int((D0 - .6) / .4))] + [(ASK - .05, 'beep'), (a - .9, 'riser'), (a, 'whoosh'), (a + .2, 'pop')]
    cues += [(a + 1.0 + i * .3, f'step:{i + 1}') for i in range(4)] + [(b - .2, 'whoosh'), (b + .35, 'impact'), (b + 1.15, 'ding'), (e - .7, 'riser'), (e, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=1.0, lift=a, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    run(build, script, soundtrack, [(0, 0.0), (0, 1.3), (0, 4.4), (0, 7.0), (1, 0.3), (1, 1.5), (1, 3.8), (2, 0.2), (2, 1.0), (2, 3.8), (3, 0.5), (3, 3.0)])
