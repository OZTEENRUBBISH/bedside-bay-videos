"""Case variant 21 — "Sean, 45, just asked you a question." Quote first, as a speech bubble: from the very first frame
the patient's exact words fill one giant speech bubble coming from his portrait, word by word in time with the voice,
and his own closing question stays lit while a ring of question marks orbits it ("He's asking YOU."). Then an answer
sheet: his card (problem, triage and level from cases.json), his question, and an empty YOUR ANSWER box with a blinking
cursor that the stamp FIND OUT FIRST. slams onto ("You don't know yet. Nobody tells you."), then the four moves on the
clock, and the end card. The ad never answers the question: it never reveals or hints at the diagnosis. Music: tense.
Video: python3 case_21_asked.py <case-id> <out.mp4>      Preview: python3 case_21_asked.py <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from common import *
import case, re
from case import card, chip, TRI

D0, D1, D2, D3 = 5.8, 4.2, 3.9, 3.7
T0, STEP = .15, .29                    # first word, gap between words


def split_q(K):
    """(the statement, the patient's own closing question)."""
    parts = re.split(r'(?<=[.!?])\s+', K['quote'])
    return ' '.join(parts[:-1]), parts[-1]


def back(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, ['#0a1426', '#14304a']))
    c.drawCircle(760, 760, 600, P('#3a8fd6', 40 + 10 * math.sin(t * 4), blur=160))
    for i in range(9):                                                  # question marks drifting up: never still
        x = (i * 263 + 90) % W; y = (i * 397 + 300 - t * (40 + i * 7)) % H
        text(c, '?', x, y, 90 + (i % 3) * 40, '#ffffff', 900, 'c', a=14)
    scenes._ecg(c, 0, W, 1660, t, TEAL, a=80, amp=56, w=5)


def k_ask(K):
    first = K['name'].split()[0]; tc = TRI[K['triage']]; stmt, ques = split_q(K)
    ws = K['quote'].split(); n = len(ws); nq = len(ques.split()); done = T0 + n * STEP
    size = 78; lines = wrap(K['quote'], size, 900, 800); lh = 98; bh = 120 + len(lines) * lh
    def f(c, t):
        back(c, t); brand_bar(c)
        title2(c, f'{first}, {K["age"]}, just asked you', 'a question:', 356, size=92, sub_size=84, shadow=.45)
        got = max(1, min(n, int((t - T0) / STEP) + 1))                  # the first word is there on frame 0
        by = 520
        tail = skia.Path(); tail.moveTo(250, by + bh - 20); tail.lineTo(210, by + bh + 96); tail.lineTo(390, by + bh - 20); tail.close()
        rr(c, 70, by + 14, 940, bh, 60, P('#000000', 100, blur=26)); c.drawPath(tail, P('#ffffff')); rr(c, 70, by, 940, bh, 60, P('#ffffff'))
        cnt = 0; qbox = None
        for li, ln in enumerate(lines):
            x = 540 - tw(ln, size, 900) / 2
            for w in ln.split():
                isq = cnt >= n - nq
                if cnt < got:
                    k = pop(clamp((t - T0 - cnt * STEP) / .16) * .999 + .001) if cnt else 1
                    yy = by + 126 + li * lh
                    c.save(); c.translate(x, yy); c.scale(k, k); text(c, w, 0, 0, size, case.RED if isq and t >= done else INK, 900); c.restore()
                x += tw(w + ' ', size, 900); cnt += 1
        fy = by + bh + 200
        ring = (t * .9) % 1
        c.drawCircle(230, fy, 120 + ring * 50, P(tc, 150 * (1 - ring), stroke=8))
        face(c, 230, fy, 120, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, f"{K['name']}, {K['age']}", 440, fy - 14, 56, '#ffffff', 900, shadow=.4)
        chip(c, 440, fy + 14, f"TRIAGE {K['triage']}", tc, '#ffffff', 32, dot='#ffffff')
        if t >= done:
            k = pop((t - done) / .3)
            for j in range(6):                                          # question marks orbiting the portrait
                a = t * 2.2 + j * math.pi / 3
                text(c, '?', 230 + math.cos(a) * 156 * k, fy + 20 + math.sin(a) * 156 * k, 56, GOLD, 900, 'c', shadow=.5)
            c.save(); c.translate(690, fy + 190); c.scale(k, k); c.rotate(-3)
            rr(c, -310, -70, 620, 140, 30, P('#000000', 90, blur=16)); rr(c, -310, -78, 620, 140, 30, P(GOLD))
            text(c, "He's asking YOU.", 0, 14, 72, INK, 900, 'c'); c.restore()
        else:
            for j in range(3):                                          # he is still talking
                p = .5 + .5 * math.sin(t * 9 - j * 1.1); c.drawCircle(470 + j * 44, fy + 150 - p * 14, 13, P('#ffffff', 255 * (.4 + .6 * p)))
    return f


def k_answer(K):
    tc = TRI[K['triage']]; nm = f"{K['name']}, {K['age']}"; _, ques = split_q(K); ST = 2.3
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, "You don't know yet.", 'Nobody tells you.', 356, a=255 * ease((t + .1) / .3), size=96, sub_size=84)
        k = ease((t + .05) / .35)
        c.save(); c.translate((1 - k) * -900, 0)
        card(c, 60, 530, 960, 220, 44)
        face(c, 180, 640, 84, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, nm, 296, 618, 56, INK, 900)
        x = 296 + chip(c, 296, 646, K['problem'], '#e2f4f1', TEAL_D, 30) + 12
        x += chip(c, x, 646, f"Triage {K['triage']}", tc, '#ffffff', 30) + 12
        chip(c, x, 646, K['level'], '#eef2f6', '#5b7083', 30)
        c.restore()
        k = ease((t - .25) / .35)
        if t > .25:
            c.save(); c.translate((1 - k) * 900, 0)
            card(c, 60, 790, 960, 500, 44)
            text(c, 'HIS QUESTION', 110, 862, 32, '#5b7083', 900)
            text(c, '“' + ques + '”', 110, 946, fit('“' + ques + '”', 76, 860), INK, 900)
            c.drawLine(110, 990, 970, 990, P('#e4eaf0', stroke=4))
            text(c, 'YOUR ANSWER', 110, 1056, 32, '#5b7083', 900)
            rr(c, 110, 1084, 860, 150, 30, P('#f3f6f9')); rr(c, 110, 1084, 860, 150, 30, P(TEAL if (t * 2) % 1 < .5 else '#cfd9e2', stroke=6))
            if t < ST:
                if (t * 2.4) % 1 < .55: rr(c, 150, 1114, 7, 90, 3, P(TEAL))
                for j in range(3):
                    p = .5 + .5 * math.sin(t * 8 - j * 1.1); c.drawCircle(210 + j * 50, 1160 - p * 16, 15, P('#8a9bab', 255 * (.4 + .6 * p)))
            c.restore()
        if t >= ST:
            kk = clamp((t - ST) / .2); s = 2.2 - 1.2 * kk; sh = math.sin(t * 50) * 6 * clamp(1 - (t - ST) / .3)
            c.save(); c.translate(540 + sh, 1160); c.rotate(-5); c.scale(s, s)
            rr(c, -400, -74, 800, 148, 20, P('#ffffff', 245 * kk)); rr(c, -400, -74, 800, 148, 20, P(case.RED, 255 * kk, stroke=11))
            text(c, 'FIND OUT FIRST.', 0, 32, 88, case.RED, 900, 'c', a=255 * kk); c.restore()
        doctor(c, 190, 1640, .44, 'resident', t, la=10, ra=(-12 if t < ST else -150 + math.sin(t * 6) * 10), mood='tired' if t < ST else 'ok')
        if t > .8:
            lab = 'DR JOHN SMITH  ·  ON SHIFT'; kk = pop((t - .8) / .3)
            c.save(); c.translate(380, 1480); c.scale(kk, kk); chip(c, 0, -29, lab, GOLD, INK, 32, dot=INK); c.restore()
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_ask(K), D0), (k_answer(K), D1), (case.s_move(K), D2), (cta2(f'{first} is still waiting', 'for your answer.'), D3)]


def script(K):
    a, b, e = D0, D0 + D1, D0 + D1 + D2; first = K['name'].split()[0]
    return [(.1, K['quote'], D0 - 1.2), (a + .2, "You don't know yet. Nobody tells you.", D1 - .5),
            (b + .2, 'Four moves to find out. Talk. Examine. Tests. Treat.', D2 - .4), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D3 - .25)]


def soundtrack(K, SC, wav):
    import sound
    a, b, e = D0, D0 + D1, D0 + D1 + D2; n = len(K['quote'].split())
    cues = [(T0 + i * STEP, 'tick') for i in range(n)] + [(T0 + n * STEP, 'impact'), (T0 + n * STEP + .3, 'ding'), (a - .7, 'riser'), (a, 'whoosh')]
    cues += [(a + .05, 'pop'), (a + .3, 'pop'), (a + 2.3, 'impact'), (b, 'whoosh')]
    cues += [(b + .25 + i * .32, f'step:{i + 1}') for i in range(4)] + [(b + 1.7 + i * .5, 'tick') for i in range(4)] + [(e - .6, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


def comp(SC, i):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, 1.2), (0, 3.2), (0, 4.4), (0, 6.0), (1, 0.5), (1, 1.6), (1, 3.6), (2, 1.0), (2, 3.6), (3, 3.0)]
        contact_sheet([frame(comp(SC, i), t) for i, t in pts], sys.argv[3], 6)
    elif sys.argv[2] == 'frame':
        save_jpg(frame(comp(SC, int(sys.argv[3])), float(sys.argv[4])), sys.argv[5])
    elif sys.argv[2] == 'phonemes':
        import sound
        for _, l, _ in script(K): print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[2]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(K, SC, wav): print(r)
        import sound; print('ENGINE', sound.LAST_ENGINE, 'OVERRUNS', sound.OVERRUNS)
        render_video([(comp(SC, i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
