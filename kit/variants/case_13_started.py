"""Case variant 13 — "How it started / How it's going." The patient's own story as a two-panel before and after:
HOW IT STARTED shows an ordinary bedroom, the bed half made and a pillow in the air, then an OW! burst; HOW IT'S GOING
cuts to a curtained bay in your ER with the patient in a hospital bed and the quote read out word by word; then the
four moves slide in as four bars ("Four moves. Your call."), the one-call diagnosis box and the end card.
Written for a patient whose quote starts at home (Lucy Grant). Never reveals the diagnosis. Music: upbeat.
Video: python3 case_13_started.py <case-id> <out.mp4>      Preview: python3 case_13_started.py <case-id> preview <sheet.jpg>"""
from common import *
import case
from case import bg, card, chip, TRI, RED, TILES

BAY = 9
X0, Y0, X1 = 60, 560, 1020


def panel(c, y1, draw):
    """Rounded picture panel with a white border; draw() paints inside it."""
    rr(c, X0, Y0 + 14, X1 - X0, y1 - Y0, 44, P('#000000', 110, blur=26))
    clip = skia.Path(); clip.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(X0, Y0, X1, y1), 44, 44))
    c.save(); c.clipPath(clip, doAntiAlias=True); draw(); c.restore()
    rr(c, X0, Y0, X1 - X0, y1 - Y0, 44, P('#ffffff', stroke=10))


def burst(c, cx, cy, r, label, k):
    p = skia.Path()
    for i in range(24):
        a = i * math.pi / 12; rad = r if i % 2 == 0 else r * .68
        (p.lineTo if i else p.moveTo)(cx + math.cos(a) * rad * k, cy + math.sin(a) * rad * k)
    p.close(); c.drawPath(p, P('#000000', 90, blur=14)); c.drawPath(p, P(GOLD)); c.drawPath(p, P('#ffffff', stroke=8))
    text(c, label, cx, cy + 34 * k, 96 * k, INK, 900, 'c')


def k_started(K):
    first = K['name'].split()[0]
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'How it started:', f'{first} was making the bed.', 372, size=108, sub_size=84)
        hit = t > 1.75
        def room():
            c.drawRect(skia.Rect.MakeLTRB(X0, Y0, X1, 1240), grad(0, Y0, 0, 1240, ['#f8dcbb', '#f1c9a2']))
            c.drawRect(skia.Rect.MakeLTRB(X0, 1240, X1, 1400), grad(0, 1240, 0, 1400, ['#b08a62', '#94714d']))
            c.drawRect(skia.Rect.MakeLTRB(X0, 1226, X1, 1240), P('#ffffff', 200))
            rr(c, 700, 620, 250, 280, 16, P('#ffffff')); rr(c, 716, 636, 218, 248, 8, grad(0, 636, 0, 884, ['#bfe6f7', '#e8f6fb']))     # window, morning sun
            c.drawCircle(880, 700, 44, P('#ffd774')); c.drawCircle(880, 700, 70, P('#ffd774', 70, blur=20)); c.drawLine(825, 636, 825, 884, P('#ffffff', stroke=10, cap=False)); c.drawLine(716, 760, 934, 760, P('#ffffff', stroke=10, cap=False))
            rr(c, 150, 640, 190, 150, 10, P('#ffffff')); rr(c, 164, 654, 162, 122, 6, P('#17b3a3', 90)); c.drawCircle(245, 715, 30, P('#ffffff', 200))       # picture
            rr(c, 96, 900, 46, 420, 16, P('#8a5a3c')); rr(c, 870, 1060, 40, 260, 14, P('#8a5a3c'))                                 # headboard, footboard
            rr(c, 120, 1150, 770, 130, 26, P('#000000', 60, blur=12)); rr(c, 120, 1130, 770, 130, 26, P('#f4f1ea')); rr(c, 120, 1130, 770, 130, 26, P('#d9d2c2', stroke=5))
            for lx in (150, 840): rr(c, lx, 1260, 30, 70, 8, P('#6b4a2f'))
            fl = math.sin(t * 7) * 16 * (0 if hit else 1)                                                                          # blanket being pulled up
            b = skia.Path(); b.moveTo(430 + fl, 1100); b.cubicTo(520, 1040 - fl, 700, 1130 + fl, 890, 1090); b.lineTo(890, 1250); b.lineTo(470, 1250); b.cubicTo(440, 1200, 450, 1150, 430 + fl, 1100); b.close()
            c.drawPath(b, P('#000000', 50, blur=10)); c.drawPath(b, P(TEAL)); c.drawPath(b, P(TEAL_D, stroke=6))
            for i in range(4): c.drawLine(540 + i * 90, 1120, 520 + i * 90, 1240, P('#ffffff', 60, stroke=8))
            py = 960 - abs(math.sin(t * 3.4)) * 150 if not hit else 1086; pr = t * 160 if not hit else -6                          # pillow in the air
            c.save(); c.translate(280, py); c.rotate(pr); rr(c, -96, -52, 204, 116, 40, P('#000000', 50, blur=8)); rr(c, -102, -58, 204, 116, 40, P('#ffffff')); rr(c, -102, -58, 204, 116, 40, P('#d9d2c2', stroke=5)); c.restore()
        panel(c, 1400, room)
        face(c, 740, 1010, 118, K['skin'], K['hair'], K['style'], 'pain' if hit else 'ok', t, gown=False)
        if not hit:
            for j in range(3): c.drawArc(skia.Rect.MakeXYWH(520 - j * 30, 930 + j * 20, 120, 120), 150 + math.sin(t * 7) * 10, 60, False, P('#ffffff', 200, stroke=8))
        else: burst(c, 500, 900, 190, 'OW!', pop((t - 1.75) / .3))
        chip(c, 96, 594, 'AT HOME  ·  AN ORDINARY MORNING', '#ffffff', INK, 28, dot=GOLD)
    return f


def bubble(c, x, y, w, h, tail_x, a=255):
    rr(c, x, y + 12, w, h, 44, P('#000000', 90 * a / 255, blur=26))
    tl = skia.Path(); tl.moveTo(tail_x - 44, y + 4); tl.lineTo(tail_x, y - 56); tl.lineTo(tail_x + 44, y + 4); tl.close(); c.drawPath(tl, P('#ffffff', a)); rr(c, x, y, w, h, 44, P('#ffffff', a))


def k_going(K, dur):
    q = K['quote']; tri = TRI[K['triage']]
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'How it’s going:', f'Bay {BAY}. Your ER.', 372, size=108, sub_size=92)
        k0 = ease(t / .3)
        def bay():
            c.drawRect(skia.Rect.MakeLTRB(X0, Y0, X1, 1010), grad(0, Y0, 0, 1010, ['#e3f3f5', '#c4e2e9']))
            c.drawRect(skia.Rect.MakeLTRB(X0, 960, X1, 1010), P('#9fc3cd'))
            c.drawLine(X0, 596, X1, 596, P('#8a9bab', stroke=10, cap=False))                                                       # curtain rail + curtain
            for i in range(5):
                x = 70 + i * 34; sw = math.sin(t * 1.6 + i) * 4
                c.drawPath(skia.Path().moveTo(x, 600).cubicTo(x + 16 + sw, 720, x - 10 - sw, 860, x + 6, 990).lineTo(x + 40, 990).cubicTo(x + 24 - sw, 860, x + 50 + sw, 720, x + 34, 600).close(), P(TEAL if i % 2 == 0 else TEAL_D))
            rr(c, 790, 624, 200, 150, 16, P('#0b1218')); rr(c, 790, 624, 200, 150, 16, P('#33475b', stroke=6))                      # monitor
            e = skia.Path(); pts = [(0, 0), (.25, 0), (.33, -.5), (.43, .5), (.52, -.2), (.6, 0), (1, 0)]
            for i, (px, py) in enumerate(pts): (e.lineTo if i else e.moveTo)(812 + px * 156, 700 + py * 60)
            c.drawPath(e, P(TEAL, stroke=5)); c.drawCircle(812 + ((t * .8) % 1) * 156, 700, 6, P('#ffffff'))
            rr(c, 250, 880, 720, 70, 22, P('#ffffff')); rr(c, 250, 880, 720, 70, 22, P('#c3cfda', stroke=5)); rr(c, 232, 800, 34, 200, 12, P('#8a9bab'))   # bed + head end
            rr(c, 270, 830, 230, 70, 30, P('#ffffff')); rr(c, 270, 830, 230, 70, 30, P('#c3cfda', stroke=5))
            rr(c, 470, 852, 500, 70, 26, P('#cfe6f2')); rr(c, 470, 852, 500, 70, 26, P('#9cc5dc', stroke=5))                         # blanket
        panel(c, 1010, bay)
        rr(c, 520, 600, 220, 76, 14, P('#0b1218')); text(c, f'BAY {BAY}', 630, 654, 48, '#ffffff', 900, 'c')
        for j in range(2):
            ring = (t * .9 + j * .5) % 1; c.drawCircle(390, 790, 126 + ring * 60, P(tri, 150 * (1 - ring), stroke=8))
        face(c, 390, 790, 126 * pop(t / .4), K['skin'], K['hair'], K['style'], 'pain', t)
        pill(c, 760, 838, f"{K['name']}, {K['age']}", INK, '#ffffff', 44, k0)
        pill(c, 760, 926, f"{K['problem']}  ·  Triage {K['triage']}", tri, INK if K['triage'] == 3 else '#ffffff', 34, k0)
        size = 66; lines = wrap(q, size, 800, 840)
        while len(lines) > 4: size -= 4; lines = wrap(q, size, 800, 840)
        lh = size * 1.2; bh = 70 + len(lines) * lh; y0 = 1096
        bubble(c, 60, y0, 960, bh, 390, a=255 * k0)
        n = len(q.split()); cur = int(clamp((t - 1.3) / (dur - 3.0)) * n + .999) if t > 1.3 else 0
        wi = 0
        for i, ln in enumerate(lines):
            x = 540 - tw(ln, size, 800) / 2
            for w in ln.split():
                said = wi < cur; now = wi == cur - 1 and cur < n
                if now: rr(c, x - 10, y0 + 40 + i * lh, tw(w, size, 800) + 20, size * 1.12, 14, P(GOLD, 255 * k0))
                text(c, w, x, y0 + 38 + size * .86 + i * lh, size, INK if said else '#b7c3ce', 800, a=255 * k0)
                x += tw(w + ' ', size, 800); wi += 1
        if t > dur - 1.3: pill(c, 540, min(y0 + bh + 84, 1540), 'What’s wrong? Nobody tells you.', GOLD, INK, 46, pop((t - dur + 1.3) / .4))
    return f


COLS = [TEAL, '#3a8fd6', '#8a63d2', RED]


def k_moves(K):
    first = K['name'].split()[0]
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'Four moves.', 'Your call.', 372, size=116, sub_size=100, a=255 * ease(t / .3))
        active = int(max(0, t - 1.5) / .36) % 4 if t > 1.5 else -1
        for i, (ic, lab, sub) in enumerate(TILES):
            a0 = .25 + i * .24
            if t < a0: continue
            k = ease((t - a0) / .35); on = i == active; y = 560 + i * 196
            c.save(); c.translate((1 - k) * (1100 if i % 2 else -1100), 0)
            card(c, 60, y, 960, 168, 44)
            if on: rr(c, 60, y, 960, 168, 44, P(GOLD, stroke=12))
            c.drawCircle(160, y + 84, 62, P(COLS[i])); icon(c, ic, 160, y + 84, 74)
            text(c, f'{i + 1}. {lab}', 250, y + 82, 62, INK, 900); text(c, sub, 252, y + 130, 34, '#5b7083', 700)
            if on: c.drawCircle(940, y + 84, 30, P(GOLD)); check(c, 940, y + 86, 13, INK, 7)
            c.restore()
        if t > 1.8:
            lab = f'{first} is still waiting in Bay {BAY}'; w = tw(lab, 40) + 74
            c.save(); c.translate(540, 1420); kk = pop((t - 1.8) / .4); c.scale(kk, kk)
            chip(c, -w / 2, -33, lab, '#ffffff', INK, 40, dot=TRI[K['triage']]); c.restore()
    return f


D0, D_Q, D2 = 3.0, 5.6, 3.1


def build(case_id):
    K, SC = case.build(case_id)
    return K, [(k_started(K), D0), (k_going(K, D_Q), D_Q), (k_moves(K), D2), (SC[2][0], 3.5), (SC[3][0], 3.6)]


def script(K):
    first = K['name'].split()[0]
    a, b, c_ = D0, D0 + D_Q, D0 + D_Q + D2
    return [(0.15, f'How it started. {first} was making the bed.', D0 - .4), (a + .2, f"How it's going. {K['quote']}", D_Q - .5),
            (b + .2, 'Four moves. Your call.', D2 - .5), (c_ + .2, 'One call. Get it right.', 3.0), (c_ + 3.7, f'{first} is waiting. Bedside Bay. Play free.', 3.1)]


def soundtrack(K, SC, wav):
    import sound
    n = len(K['quote'].split()); a, b, c_ = D0, D0 + D_Q, D0 + D_Q + D2; e = c_ + 3.5
    cues = [(.02, 'ding'), (.45, 'whoosh'), (1.35, 'whoosh'), (1.75, 'impact'), (1.8, 'pop'), (a - .25, 'whoosh')]
    cues += [(a + .05, 'beep'), (a + .5, 'beep')] + [(a + 1.3 + i * (D_Q - 3.0) / n, 'tick') for i in range(n)] + [(b - 1.3, 'pop'), (b - .25, 'whoosh')]
    cues += [(b + .25 + i * .24, 'pop') for i in range(4)] + [(b + 1.5 + i * .36, 'tick') for i in range(4)] + [(b + 1.8, 'ding')]
    cues += [(c_ - .25, 'whoosh'), (c_ + 1.7, 'ding'), (c_ + 2.1, 'pop'), (e - 1.2, 'riser'), (e, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=a, lift=c_, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    def comp(i):
        def f(c, t):
            SC[i][0](c, t)
            if i > 0: flash(c, t)
        return f
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, 1.2), (0, 2.4), (1, 0.6), (1, 3.0), (1, 5.4), (2, 1.0), (2, 2.9), (3, 3.2), (4, 3.0)]
        contact_sheet([frame(comp(i), t) for i, t in pts], sys.argv[3], 5)
    else:
        out = sys.argv[2]; wav = out[:-4] + '.wav'
        for r in soundtrack(K, SC, wav): print(r)
        render_video([(comp(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
