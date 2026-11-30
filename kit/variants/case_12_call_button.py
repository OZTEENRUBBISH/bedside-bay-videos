"""Case variant 12 — "Bay 6 just pressed the call button." Quote first: the patient's own words sit in a speech bubble
from the first frame, under a bedside call button being pressed (pulse rings, the BAY 6 call light flashing). Then the
patient's portrait with the bubble read out word by word, the four moves as four big buttons on a bedside panel
("Which one first?"), the one-call diagnosis box and the end card. Never reveals the diagnosis. Music: bright.
Video: python3 case_12_call_button.py <case-id> <out.mp4>      Preview: python3 case_12_call_button.py <case-id> preview <sheet.jpg>"""
from common import *
import case
from case import bg, card, chip, TRI, RED

BAY = 6
AMBER = '#ffb020'


def call_light(c, cx, cy, t, s=1.0):
    """Wall call-light panel: a dome lamp that flashes amber next to the bay number."""
    on = (t * 2.6) % 1 < .6
    c.save(); c.translate(cx, cy); c.scale(s, s)
    rr(c, -214, -56 + 10, 428, 112, 26, P('#000000', 100, blur=18)); rr(c, -214, -56, 428, 112, 26, P('#0b1218')); rr(c, -214, -56, 428, 112, 26, P('#33475b', stroke=5))
    if on: c.drawCircle(-150, 0, 86, P(AMBER, 120, blur=34))
    c.drawCircle(-150, 0, 38, P(AMBER if on else '#5a4a2a')); c.drawCircle(-162, -12, 11, P('#ffffff', 190 if on else 60))
    text(c, f'BAY {BAY}', -92, 8, 58, '#ffffff', 900); text(c, 'CALL', 100, -4, 30, AMBER if on else '#8a9bab', 900); text(c, 'LIGHT ON', 100, 30, 22, '#8a9bab', 800)
    c.restore()


def pendant(c, cx, cy, t):
    """Bedside call button on its cord, being pressed."""
    press = max(0.0, math.sin(t * 5.2)) ** 2
    cord = skia.Path(); cord.moveTo(cx, cy + 170); cord.cubicTo(cx, cy + 290, cx + 300, cy + 150, W + 30, cy + 236)
    c.drawPath(cord, P('#000000', 80, stroke=20, blur=6)); c.drawPath(cord, P('#dfe7ee', stroke=16))
    for j in range(3):
        k = (t * 1.2 + j / 3) % 1
        c.drawCircle(cx, cy - 26, 96 + k * 150, P(RED, 210 * (1 - k), stroke=12))
    rr(c, cx - 128, cy - 176 + 14, 256, 360, 96, P('#000000', 110, blur=24))
    rr(c, cx - 128, cy - 176, 256, 360, 96, grad(cx - 128, 0, cx + 128, 0, ['#ffffff', '#e6edf3']))
    rr(c, cx - 128, cy - 176, 256, 360, 96, P('#c3cfda', stroke=5))
    c.drawCircle(cx, cy - 26, 100, P('#c3cfda')); r = 88 - 8 * press
    c.drawCircle(cx, cy - 26 + 6 * (1 - press), r, P('#9c1f24')); c.drawCircle(cx, cy - 26, r, P(RED)); c.drawCircle(cx - 28, cy - 56, 18, P('#ffffff', 70))
    icon(c, 'treat', cx, cy - 26, 96 - 8 * press)
    text(c, 'CALL', cx, cy + 126, 38, '#5b7083', 900, 'c')


def bubble(c, x, y, w, h, tail_x, up=True, a=255):
    """White speech bubble with a tail pointing up (or down) at tail_x."""
    rr(c, x, y + 12, w, h, 44, P('#000000', 90 * a / 255, blur=26))
    tl = skia.Path()
    if up: tl.moveTo(tail_x - 44, y + 4); tl.lineTo(tail_x, y - 56); tl.lineTo(tail_x + 44, y + 4)
    else: tl.moveTo(tail_x - 44, y + h - 4); tl.lineTo(tail_x, y + h + 56); tl.lineTo(tail_x + 44, y + h - 4)
    tl.close(); c.drawPath(tl, P('#ffffff', a)); rr(c, x, y, w, h, 44, P('#ffffff', a))


def k_hook(K):
    q = K['quote']; tri = TRI[K['triage']]
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, f'Bay {BAY} just pressed', 'the call button.', 372, size=100, sub_size=100)
        call_light(c, 250, 600, t, .86)
        pendant(c, 610, 800, t)
        size = 56; lines = wrap(q, size, 800, 700)
        while len(lines) > 3: size -= 4; lines = wrap(q, size, 800, 700)
        lh = size * 1.2; bh = 78 + len(lines) * lh; y0 = 1150
        bubble(c, 60, y0, 960, bh, 170, up=False)
        text(c, '“', 92, y0 + 150, 170, TEAL, 900)
        for i, ln in enumerate(lines): text(c, ln, 250, y0 + 44 + size * .8 + i * lh, size, INK, 800)
        fy = y0 + bh + 124
        face(c, 170, fy, 70, K['skin'], K['hair'], K['style'], 'pain', t)
        if t > 1.3:
            lab = f"{K['name']}, {K['age']}  ·  {K['problem']}"; s = fit(lab, 40, 640, 800); w = tw(lab, s) + 74
            c.save(); c.translate(270 + w / 2, fy); k = pop((t - 1.3) / .4); c.scale(k, k)
            chip(c, -w / 2, -(s + 26) / 2, lab, '#ffffff', INK, s, dot=tri); c.restore()
    return f


def k_patient(K, dur):
    q = K['quote']; tri = TRI[K['triage']]
    def f(c, t):
        bg(c, t); brand_bar(c)
        k0 = ease(t / .3)
        call_light(c, 540, 362, t, .8)
        for j in range(2):
            ring = (t * .9 + j * .5) % 1
            c.drawCircle(540, 660, 206 + ring * 100, P(tri, 170 * (1 - ring), stroke=10))
        face(c, 540, 660, 206 * pop(t / .4), K['skin'], K['hair'], K['style'], 'pain', t)
        pill(c, 540, 916, f"{K['name']}, {K['age']}", INK, '#ffffff', 52, k0)
        pill(c, 540, 1004, f"{K['problem']}  ·  Triage {K['triage']}", tri, INK if K['triage'] == 3 else '#ffffff', 38, k0)
        size = 68; lines = wrap(q, size, 800, 840)
        while len(lines) > 4: size -= 4; lines = wrap(q, size, 800, 840)
        lh = size * 1.2; bh = 70 + len(lines) * lh; y0 = 1104
        bubble(c, 60, y0, 960, bh, 540, up=True, a=255 * k0)
        n = len(q.split()); cur = int(clamp((t - .9) / (dur - 2.5)) * n + .999) if t > .9 else 0
        wi = 0
        for i, ln in enumerate(lines):
            x = 540 - tw(ln, size, 800) / 2
            for w in ln.split():
                said = wi < cur; now = wi == cur - 1 and cur < n
                if now: rr(c, x - 10, y0 + 40 + i * lh, tw(w, size, 800) + 20, size * 1.12, 14, P(GOLD, 255 * k0))
                text(c, w, x, y0 + 38 + size * .86 + i * lh, size, INK if said else '#b7c3ce', 800, a=255 * k0)
                x += tw(w + ' ', size, 800); wi += 1
        if t > dur - 1.2: pill(c, 540, min(y0 + bh + 84, 1540), 'What’s wrong? Nobody tells you.', GOLD, INK, 46, pop((t - dur + 1.2) / .4))
    return f


BTN = [('talk', 'Talk', TEAL), ('examine', 'Examine', '#3a8fd6'), ('tests', 'Tests', '#8a63d2'), ('treat', 'Treat', RED)]


def k_buttons(K):
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'Four moves.', 'Which one first?', 372, size=104, sub_size=96, a=255 * ease(t / .3))
        k0 = ease(t / .35)
        c.save(); c.translate(0, (1 - k0) * 200)
        rr(c, 60, 560 + 14, 960, 790, 60, P('#000000', 110, blur=28)); rr(c, 60, 560, 960, 790, 60, P('#0b1218')); rr(c, 60, 560, 960, 790, 60, P('#33475b', stroke=6))
        text(c, f'BAY {BAY}  ·  BEDSIDE PANEL', 110, 632, 30, '#8a9bab', 900)
        c.drawCircle(960, 622, 12, P(AMBER, 255 if (t * 2.6) % 1 < .6 else 80))
        active = int(max(0, t - 1.5) / .45) % 4 if t > 1.5 else -1
        for i, (ic, lab, col) in enumerate(BTN):
            a0 = .3 + i * .22
            if t < a0: continue
            k = pop((t - a0) / .35); on = i == active
            cx = 300 + (i % 2) * 480; cy = 800 + (i // 2) * 320
            c.save(); c.translate(cx, cy); c.scale(k * (.93 if on else 1), k * (.93 if on else 1))
            if on: c.drawCircle(0, 0, 150, P(col, 150, blur=36))
            c.drawCircle(0, 0, 122, P('#1c2733')); c.drawCircle(0, 10, 106, P('#000000', 90)); c.drawCircle(0, 0 if not on else 6, 106, P(col))
            c.drawCircle(-38, -42, 20, P('#ffffff', 60)); icon(c, ic, 0, 0 if not on else 6, 110)
            c.restore()
            text(c, lab, cx, cy + 178, 52, '#ffffff' if not on else GOLD, 900, 'c', a=255 * clamp(k))
        c.restore()
        first = K['name'].split()[0]
        if t > 1.9:
            lab = f'{first} is still waiting'; w = tw(lab, 40) + 74
            c.save(); c.translate(540, 1436); k = pop((t - 1.9) / .4); c.scale(k, k)
            chip(c, -w / 2, -33, lab, '#ffffff', INK, 40, dot=TRI[K['triage']]); c.restore()
    return f


D0, D_Q, D2 = 2.9, 4.8, 3.3


def build(case_id):
    K, SC = case.build(case_id)
    return K, [(k_hook(K), D0), (k_patient(K, D_Q), D_Q), (k_buttons(K), D2), (SC[2][0], 3.5), (SC[3][0], 3.6)]


def script(K):
    first = K['name'].split()[0]
    num = ['one', 'two', 'three', 'four', 'five', 'six'][BAY - 1]
    a, b, c_ = D0, D0 + D_Q, D0 + D_Q + D2
    return [(0.15, f'Bay {num} just pressed the call button.', D0 - .4), (a + .2, f"{first}, {K['age']}. {K['quote']}", D_Q - .4),
            (b + .2, 'Four moves. Which one first?', D2 - .5), (c_ + .2, 'One call. Get it right.', 3.0), (c_ + 3.7, f'{first} is waiting. Bedside Bay. Play free.', 3.1)]


def soundtrack(K, SC, wav):
    import sound
    n = len(K['quote'].split()); a, b, c_ = D0, D0 + D_Q, D0 + D_Q + D2; e = c_ + 3.5
    cues = [(.02, 'ding'), (.05, 'beep'), (.65, 'beep'), (1.25, 'beep'), (1.3, 'pop'), (1.85, 'beep'), (a - .25, 'whoosh')]
    cues += [(a + .05, 'ding')] + [(a + .9 + i * (D_Q - 2.5) / n, 'tick') for i in range(n)] + [(b - 1.2, 'pop'), (b - .25, 'whoosh')]
    cues += [(b + .3 + i * .22, 'pop') for i in range(4)] + [(b + 1.5 + i * .45, 'beep') for i in range(4)] + [(b + 1.9, 'ding')]
    cues += [(c_ - .25, 'whoosh'), (c_ + 1.7, 'ding'), (c_ + 2.1, 'pop'), (e - 1.2, 'riser'), (e, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'bright', drop=a, lift=c_, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    def comp(i):
        def f(c, t):
            SC[i][0](c, t)
            if i > 0: flash(c, t)
        return f
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, 1.0), (0, 2.6), (1, 0.6), (1, 2.6), (1, 4.6), (2, 1.0), (2, 2.9), (3, 3.2), (4, 3.0)]
        contact_sheet([frame(comp(i), t) for i, t in pts], sys.argv[3], 5)
    else:
        out = sys.argv[2]; wav = out[:-4] + '.wav'
        for r in soundtrack(K, SC, wav): print(r)
        render_video([(comp(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
