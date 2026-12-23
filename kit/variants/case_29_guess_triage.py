"""Case variant 29 — "Josh, 32, just said this. Guess the triage." Quote first and a challenge put to the viewer
(in the style of "just asked you a question" and "You get 5 seconds"): from the first frame the patient's exact words
sit on a big card over five numbered triage buttons (1 to 5) with a gold ring hopping between them and a timer.
Then the ring lands on the triage from cases.json, the patient's card comes up (name, age, problem, triage, level),
then "Right number. Now the hard part." with the four moves. The triage number is the game's own; the diagnosis is
never revealed or hinted at. Music: tense.
Video: python3 case_29_guess_triage.py <case-id> <out.mp4>      Preview: ... <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from case_parts import *

D0, D1, D2, D3 = 6.8, 3.8, 5.0, 3.6
ASK = 4.3       # when the voice asks for the guess and the timer starts to drain
CY = 420
NUM = ['one', 'two', 'three', 'four', 'five']


def bg(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#0d2b52', '#07122b']))
    c.drawCircle(540, 760, 640, P('#3a8fd6', 34, blur=150))
    for j in range(7):      # slow rings, like a waiting-room number display
        r = ((t * .12 + j / 7) % 1); c.drawCircle(540, 1200, 200 + r * 1100, P('#ffffff', 26 * (1 - r), stroke=5))


def buttons(c, cy, t, pick=None, k=0.0, r0=78):
    """Five triage buttons. pick None: a gold ring hops between them; pick = n: n is chosen (k = 0..1), the rest fade."""
    for n in range(1, 6):
        x = 140 + (n - 1) * 200; a = 255; s = 1.0
        if pick is not None:
            if n == pick: s = 1 + .32 * pop(k)
            else: a = 255 - 170 * clamp(k * 2)
        c.save(); c.translate(x, cy); c.scale(s, s)
        c.drawCircle(0, 8, r0, P('#000000', 80 * a / 255, blur=12)); c.drawCircle(0, 0, r0, P('#ffffff', a)); c.drawCircle(0, 0, r0 - 10, P(TRI[n], a))
        text(c, str(n), 0, 34, 96, INK if n == 3 else '#ffffff', 900, 'c', a=a)
        c.restore()
    if pick is None: hx = 140 + (int(t * 5) % 5) * 200; c.drawCircle(hx, cy, r0 + 14, P(GOLD, stroke=10))
    elif k > 0: c.drawCircle(140 + (pick - 1) * 200, cy, (r0 + 14) * (1 + .32 * pop(k)), P(GOLD, stroke=12))


def k_hook(K):
    first = K['name'].split()[0]; q = '“' + K['quote'] + '”'; size = 92
    lines = wrap(q, size, 900, 860)
    while len(lines) > 4: size -= 6; lines = wrap(q, size, 900, 860)
    lh = size * 1.14; ch = len(lines) * lh + 80; by = CY + ch
    def f(c, t):
        bg(c, t); brand_bar(c)
        text(c, f'{first}, {K["age"]}, just said this:', 540, 360, 60, '#ffffff', 900, 'c', shadow=.35)
        card(c, 60, CY, 960, ch, 44)
        for i, ln in enumerate(lines): text(c, ln, 110, CY + 62 + i * lh + size * .6, size, INK, 900)
        pill(c, 540, by + 92, 'Guess the triage. 1 to 5.', GOLD, INK, 60, 1 + .04 * math.sin(t * 6))
        buttons(c, by + 270, t)
        rr(c, 140, by + 390, 800, 22, 11, P('#ffffff', 70)); rr(c, 140, by + 390, 800 * clamp(1 - (t - ASK) / (D0 - ASK - .1)), 22, 11, P(GOLD))
        face(c, 230, by + 590, 120, K['skin'], K['hair'], K['style'], 'pain', t); pill(c, 230, by + 744, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 34)
        doctor(c, 850, by + 790, .58, 'resident', t, la=10, ra=-12, mood='ok'); pill(c, 850, by + 836, 'Dr John Smith', '#ffffff', INK, 32)
    return f


def k_reveal(K):
    n = K['triage']
    def f(c, t):
        bg(c, t); brand_bar(c)
        k = clamp((t - .25) / .45)
        title2(c, f'Triage {n}.' if t > .25 else 'Triage...', 'Did you get it?', 372, a=255, size=132, sub_size=80)
        buttons(c, 640, t, n, k)
        kk = pop((t - .7) / .45)
        if kk > 0: c.save(); c.translate(540, 1100); c.scale(kk, kk); c.translate(-540, -1100); pcard(c, K, max(0, t - .7), 800, quote=False); c.restore()
        if t > 2.0:
            k2 = pop((t - 2.0) / .4); lab = 'DR JOHN SMITH  ·  YOUR PATIENT'; w = tw(lab, 30) + 74
            c.save(); c.translate(540, 1470); c.scale(k2, k2); chip(c, -w / 2, -28, lab, GOLD, INK, 30, dot=INK); c.restore()
    return f


def k_moves(K):
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'That was the easy part.', 'Now the hard part.', 366, a=255 * ease((t + .1) / .3), size=92, sub_size=92)
        for i in range(4):
            k = pop((t - .9 - i * .6) / .35)
            if k > 0: tile(c, i, 60, 570 + i * 196, 960, 172, k, hot=int((t - .9) / .6) == i)
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_hook(K), D0), (k_reveal(K), D1), (k_moves(K), D2), (cta2(f'{first} is Triage {K["triage"]}.', 'The rest is up to you.'), D3)]


def script(K):
    first = K['name'].split()[0]; a, b, e = D0, D0 + D1, D0 + D1 + D2
    return [(.15, f"{first}, {K['age']}. {K['quote']}", ASK - .3), (ASK, 'Guess the triage. One to five.', D0 - ASK - .2),
            (a + .2, f"Triage {NUM[K['triage'] - 1]}. Did you get it?", D1 - .4),
            (b + .15, 'Now the hard part. Talk. Examine. Tests. Treat.', D2 - .3), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D3 - .5)]


def soundtrack(K, SC, wav):
    import sound
    a, b, e = D0, D0 + D1, D0 + D1 + D2
    cues = [(.02, 'pop')] + [(ASK + j * .3, 'tick') for j in range(8)] + [(a - .9, 'riser'), (a, 'whoosh'), (a + .25, 'impact'), (a + .7, 'pop'), (a + 2.0, 'ding')]
    cues += [(b - .2, 'whoosh'), (b + .1, 'pop')] + [(b + .9 + i * .6, f"step:{i + 1}") for i in range(4)] + [(e - .7, 'riser'), (e, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=ASK, lift=b, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    run(build, script, soundtrack, [(0, 0.0), (0, 2.0), (0, 4.6), (0, 6.5), (1, 0.1), (1, 0.6), (1, 1.4), (1, 3.4), (2, 0.4), (2, 2.4), (2, 4.6), (3, 3.0)])
