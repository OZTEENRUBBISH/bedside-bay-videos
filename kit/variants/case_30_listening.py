"""Case variant 30 — "<Name>, <age>, just said this. Were you listening?" Quote first, then a quiz on the patient's own
words (planned extra from the 21 Dec review, in the style of "Sean, 45, just asked you a question." and "You get 5
seconds."): from the very first frame the exact words fill a speech bubble, word by word with the voice. Then the
bubble is gone and two quick questions test whether the viewer listened, three answer buttons each and a timer; every
right answer is a word from the quote itself (cases.json). Then "You listened. Now find out why." with the four moves,
and the end card. Never states or hints at the diagnosis: the quiz only repeats what the patient said.
Music: upbeat.
Video: python3 case_30_listening.py <case-id> <out.mp4>      Preview: ... <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>           Voice check: ... <case-id> phonemes"""
from case_parts import *

# per case: two questions about the quote: (question, [three options], index of the right one, spoken question, spoken answer)
QUIZ = {'mark-duval': [('What was he playing?', ['Tennis', 'Squash', 'Golf'], 1, 'Quick. What was he playing?', 'Squash.'),
                       ('Where did he feel it?', ['His knee', 'His shin', 'Back of the heel'], 2, 'And where did he feel it?', 'The back of the heel.')]}
D0, DQ, D3, D4 = 5.3, 3.8, 3.6, 3.4
T0, STEP = .12, .27
REV = 2.2       # when the right answer lights up
GREEN = '#1f9d63'


def back(c, t, cols=('#3b1d6e', '#120a2e')):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .35, H, list(cols)))
    c.drawCircle(820, 700, 600, P('#f5b83d', 26 + 8 * math.sin(t * 4), blur=160)); c.drawCircle(160, 1500, 480, P(TEAL, 40, blur=150))
    for i in range(10):                                                 # sound waves drifting across: never still
        x = (i * 190 + t * 70) % 1300 - 110; hgt = 60 + 50 * math.sin(t * 5 + i * 1.3)
        rr(c, x, 1700 - hgt / 2, 26, hgt, 13, P('#ffffff', 22))


def ear(c, cx, cy, s, t):
    """A simple listening icon: an ear outline with sound arcs."""
    p = skia.Path(); p.moveTo(cx - s * .1, cy + s * .5); p.cubicTo(cx - s * .1, cy + s * .2, cx - s * .45, cy + s * .1, cx - s * .45, cy - s * .2)
    p.cubicTo(cx - s * .45, cy - s * .7, cx + s * .4, cy - s * .7, cx + s * .4, cy - s * .15); p.cubicTo(cx + s * .4, cy + s * .15, cx + s * .15, cy + s * .2, cx + s * .12, cy + s * .5)
    c.drawPath(p, P(GOLD, stroke=s * .12))
    for j in range(3):
        a = 255 * (.35 + .65 * (.5 + .5 * math.sin(t * 8 - j * 1.2)))
        c.drawArc(skia.Rect.MakeXYWH(cx + s * .5 + j * s * .22 - s * .4, cy - s * .4, s * .8, s * .8), -40, 80, False, P('#ffffff', a, stroke=s * .09))


def k_quote(K):
    first = K['name'].split()[0]; tc = TRI[K['triage']]
    ws = K['quote'].split(); n = len(ws); done = T0 + n * STEP
    size = 80; lines = wrap(K['quote'], size, 900, 800)
    while len(lines) > 4: size -= 4; lines = wrap(K['quote'], size, 900, 800)
    lh = size * 1.24; bh = 110 + len(lines) * lh
    def f(c, t):
        back(c, t); brand_bar(c)
        title2(c, f'{first}, {K["age"]}, just said this.', 'Were you listening?', 356, size=84, sub_size=96, top_col='#ffffff', col=GOLD, shadow=.45)
        got = max(1, min(n, int((t - T0) / STEP) + 1))                  # the first word is there on frame 0
        by = 530
        tail = skia.Path(); tail.moveTo(230, by + bh - 20); tail.lineTo(200, by + bh + 90); tail.lineTo(370, by + bh - 20); tail.close()
        rr(c, 70, by + 14, 940, bh, 60, P('#000000', 100, blur=26)); c.drawPath(tail, P('#ffffff')); rr(c, 70, by, 940, bh, 60, P('#ffffff'))
        cnt = 0
        for li, ln in enumerate(lines):
            x = 540 - tw(ln, size, 900) / 2
            for w in ln.split():
                if cnt < got:
                    k = pop(clamp((t - T0 - cnt * STEP) / .16) * .999 + .001) if cnt else 1
                    c.save(); c.translate(x, by + 118 + li * lh); c.scale(k, k); text(c, w, 0, 0, size, INK, 900); c.restore()
                x += tw(w + ' ', size, 900); cnt += 1
        fy = by + bh + 220
        ring = (t * .9) % 1
        c.drawCircle(230, fy, 124 + ring * 50, P(tc, 150 * (1 - ring), stroke=8))
        face(c, 230, fy, 124, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, f"{K['name']}, {K['age']}", 420, fy - 20, 58, '#ffffff', 900, shadow=.4)
        chip(c, 420, fy + 10, f"TRIAGE {K['triage']}", tc, '#ffffff', 32, dot='#ffffff')
        if t >= done:
            k = pop((t - done) / .3)
            c.save(); c.translate(660, fy + 210); c.scale(k, k); c.rotate(-3)
            rr(c, -330, -70, 660, 140, 30, P('#000000', 90, blur=16)); rr(c, -330, -78, 660, 140, 30, P(GOLD))
            text(c, 'Now the quiz.', 0, 14, 76, INK, 900, 'c'); c.restore()
        else:
            for j in range(3):                                          # he is still talking
                p = .5 + .5 * math.sin(t * 9 - j * 1.1); c.drawCircle(450 + j * 44, fy + 130 - p * 14, 13, P('#ffffff', 255 * (.4 + .6 * p)))
    return f


def k_quiz(K, qi):
    q, opts, right, _, _ = QUIZ[K['id']][qi]; first = K['name'].split()[0]
    cols = [('#0b4f8a', '#081a3a'), ('#0b6b5a', '#05332a')][qi]
    def f(c, t):
        back(c, t, cols); brand_bar(c)
        pill(c, 540, 356, f'QUESTION {qi + 1} OF 2', GOLD, INK, 36)
        text(c, q, 540, 500, fit(q, 96), '#ffffff', 900, 'c', shadow=.4)
        # the bubble is gone: only a small covered card is left
        card(c, 90, 560, 900, 150, 40)
        face(c, 180, 635, 56, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, f'{first} said it once.', 260, 628, 44, INK, 900)
        for j in range(5): rr(c, 262 + j * 132, 654, 116, 26, 13, P('#cfd9e2'))      # his words, covered
        for j, o in enumerate(opts):
            k = pop((t - .15 - j * .12) / .3)
            if k <= 0: continue
            y = 760 + j * 196; hit = t >= REV and j == right; miss = t >= REV and j != right
            wob = math.sin(t * 9 + j * 2) * 1.2 if .5 < t < REV else 0
            c.save(); c.translate(540, y + 82); c.rotate(wob); c.scale(k * (1 + .05 * pop((t - REV) / .3) if hit else k), k)
            rr(c, -450, -82 + 10, 900, 164, 40, P('#000000', 90, blur=18)); rr(c, -450, -82, 900, 164, 40, P(GREEN if hit else '#ffffff', 120 if miss else 255))
            c.drawCircle(-360, 0, 52, P('#ffffff' if hit else INK, 120 if miss else 255)); text(c, 'ABC'[j], -360, 22, 60, GREEN if hit else '#ffffff', 900, 'c')
            text(c, o, -280, 24, fit(o, 70, 600), '#ffffff' if hit else INK, 900, a=120 if miss else 255)
            if hit: check(c, 380, 4, 24, '#ffffff', 10)
            c.restore()
        by = 760 + 3 * 196 + 10
        if t < REV:
            rr(c, 140, by, 800, 22, 11, P('#ffffff', 70)); rr(c, 140, by, 800 * clamp(1 - (t - .3) / (REV - .3)), 22, 11, P(GOLD))
        else:
            text(c, 'His words. Not a guess.', 540, by + 44, 56, GOLD, 900, 'c', a=255 * ease((t - REV - .3) / .3), shadow=.4)
        done = t > REV + .3
        doctor(c, 540, 1800, .42, 'resident', t, la=150 if done else 10, ra=-150 if done else -12, mood='happy' if done else 'ok')
    return f


def k_why(K):
    first = K['name'].split()[0]
    def f(c, t):
        back(c, t, ('#12263f', '#0d3540')); brand_bar(c)
        title2(c, 'You listened.', 'Now find out why.', 356, size=108, sub_size=92, a=255 * ease((t + .1) / .3))
        for i in range(4):
            k = pop((t - .2 - i * .2) / .35)
            if k <= 0: continue
            hot = t > 1.2 and int((t - 1.2) / .5) % 4 == i
            tile(c, i, 60 + (i % 2) * 490, 560 + (i // 2) * 400, 470, 370, k, hot=hot)
        if t > 1.1:
            k = pop((t - 1.1) / .3); c.save(); c.translate(540, 1400); c.scale(k, k)
            rr(c, -420, -60, 840, 120, 30, P('#000000', 80, blur=16)); rr(c, -420, -66, 840, 120, 30, P('#ffffff'))
            text(c, 'Diagnosis:', -380, 12, 54, RED, 900); text(c, 'nobody tells you', 390, 12, 54, INK, 900, 'r'); c.restore()
        doctor(c, 900, 1790, .4, 'resident', t, la=10, ra=-150 + math.sin(t * 6) * 10, mood='happy')
        chip(c, 60, 1520, 'DR JOHN SMITH  ·  ON SHIFT', GOLD, INK, 30, dot=INK)
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_quote(K), D0), (k_quiz(K, 0), DQ), (k_quiz(K, 1), DQ), (k_why(K), D3), (cta2(f'{first} told you what he felt.', 'Now find out why.'), D4)]


def script(K):
    a = D0; b = a + DQ; d = b + DQ; e = d + D3; Q = QUIZ[K['id']]; first = K['name'].split()[0]
    return [(.1, K['quote'], D0 - .9),
            (a + .15, Q[0][3], REV - .3), (a + REV + .05, Q[0][4], DQ - REV - .2),
            (b + .15, Q[1][3], REV - .3), (b + REV + .05, Q[1][4], DQ - REV - .2),
            (d + .15, 'You listened. Now find out why.', D3 - .4), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D4 - .3)]


def soundtrack(K, SC, wav):
    import sound
    a = D0; b = a + DQ; d = b + DQ; e = d + D3; n = len(K['quote'].split())
    cues = [(T0 + i * STEP, 'tick') for i in range(n)] + [(T0 + n * STEP, 'impact'), (a - .6, 'riser'), (a, 'whoosh')]
    for s in (a, b):
        cues += [(s + .15 + j * .12, 'pop') for j in range(3)] + [(s + .7 + j * .25, 'tick') for j in range(5)] + [(s + REV, 'ding'), (s + REV + .1, 'cash')]
    cues += [(b - .05, 'whoosh'), (d, 'whoosh')] + [(d + .2 + i * .2, f'step:{i + 1}') for i in range(4)] + [(e - .6, 'riser'), (e, 'impact')]
    return sound.build(wav, sum(x for _, x in SC), 'upbeat', drop=a, lift=d, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    run(build, script, soundtrack, [(0, 0.0), (0, 1.5), (0, 3.4), (0, 4.9), (1, 0.1), (1, 1.4), (1, 3.2), (2, 1.4), (2, 3.2), (3, 1.0), (3, 3.2), (4, 3.0)])
