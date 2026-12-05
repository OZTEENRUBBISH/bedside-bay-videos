"""Full Game variant 22 — "The ER vending machine. Everything in it is free." The whole game as the staff-room vending
machine: Dr John Smith walks up to it and the price display reads FREE; then one row per scene, seen close up through
the glass, drops what it holds into the tray: row A the 163 patients (no diagnosis given), row B the four moves, row C
the five rank badges, row D the four ways to play with Career as the gold can; then the end card.
Only facts listed in CLAUDE.md. Music: upbeat.
Video: python3 fullgame_22_vending.py <out.mp4>      Preview: python3 fullgame_22_vending.py preview <sheet.jpg>
One frame: python3 fullgame_22_vending.py frame <scene> <t> <out.jpg>"""
from common import *
import json
from case import TRI, RED

CASES = {k['id']: k for k in json.load(open(os.path.join(KIT, 'cases.json')))}
FACES = ['graham-peters', 'priya-sharma', 'kai-tanaka', 'rita-alvarez', 'ben-taylor']
MOVES = [('talk', 'Talk', TEAL), ('examine', 'Examine', '#3a8fd6'), ('tests', 'Tests', '#8a63d2'), ('treat', 'Treat', RED)]
MODES = [('career', 'Career', GOLD), ('shift', 'Quick shift', TEAL), ('practice', 'Case practice', '#3a8fd6'), ('firstaid', 'First aid', RED)]
BODY, BODY_D, LED = '#1b3a5c', '#0f2238', '#3df59a'


# ---------------------------------------------------------------- what the rows hold (drawn about 150 px wide at s = 1)
def i_patient(c, i, x, y, s, t):
    K = CASES[FACES[i]]
    c.drawCircle(x, y, 76 * s, P('#ffffff', 70)); face(c, x, y, 64 * s, K['skin'], K['hair'], K['style'], 'pain' if i % 2 == 0 else 'ok', t + i)
    c.drawArc(skia.Rect.MakeXYWH(x - 70 * s, y - 70 * s, 140 * s, 140 * s), 200, 50, False, P('#ffffff', 190, stroke=7 * s))


def i_move(c, i, x, y, s, t):
    ic, lab, col = MOVES[i]
    c.drawCircle(x, y, 76 * s, P('#ffffff')); c.drawCircle(x, y, 65 * s, P(col)); icon(c, ic, x, y, 78 * s)


def i_rank(c, i, x, y, s, t):
    top = i == 4; w, h = 150 * s, 170 * s
    rr(c, x - w / 2, y - h / 2, w, h, 18 * s, P(GOLD if top else '#ffffff')); rr(c, x - w / 2, y - h / 2, w, h, 18 * s, P(INK, 60, stroke=4 * s))
    rr(c, x - 22 * s, y - h / 2 - 8 * s, 44 * s, 20 * s, 8 * s, P('#8a9bab'))
    c.drawCircle(x, y - 26 * s, 36 * s, P(INK)); text(c, str(i + 1), x, y - 10 * s, 46 * s, GOLD if top else '#ffffff', 900, 'c')
    text(c, RANKS[i], x, y + 46 * s, min(30, 30 * 126 / tw(RANKS[i], 30, 900)) * s, INK, 900, 'c')
    text(c, 'DR JOHN SMITH', x, y + 70 * s, 14 * s, '#7a5a10' if top else TEAL_D, 900, 'c')


def i_mode(c, i, x, y, s, t):
    ic, lab, col = MODES[i]; gold = i == 0; w, h = 124 * s, 176 * s
    rr(c, x - w / 2, y - h / 2, w, h, 22 * s, grad(x - w / 2, 0, x + w / 2, 0, ['#ffe9a8', '#f5b83d', '#c98f1f'] if gold else ['#ffffff', col, col]))
    rr(c, x - w / 2 + 6 * s, y - h / 2 - 8 * s, w - 12 * s, 20 * s, 8 * s, P('#c9d2da')); rr(c, x - w / 2 + 6 * s, y + h / 2 - 12 * s, w - 12 * s, 20 * s, 8 * s, P('#c9d2da'))
    c.drawCircle(x, y, 46 * s, P(INK if gold else '#ffffff', 255 if gold else 60)); icon(c, ic, x, y, 62 * s, GOLD if gold else '#ffffff')


ROWS = [(i_patient, 5), (i_move, 4), (i_rank, 5), (i_mode, 4)]


def xs(n, x0, x1):
    return [x0 + (x1 - x0) * (j + .5) / n for j in range(n)]


def wall(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#eaf4f1', '#c5e0da']))
    c.drawRect(skia.Rect.MakeXYWH(0, 520, W, 12), P('#9fd4cf'))


def led(c, x, y, w, h, on=True, size=None):
    rr(c, x, y, w, h, 12, P('#06120c')); rr(c, x, y, w, h, 12, P('#5b6672', stroke=5))
    size = size or h * .62
    text(c, 'FREE', x + w / 2, y + h / 2 + size * .36, size, LED, 900, 'c', a=255 if on else 60)


# ---------------------------------------------------------------- scene 0: the machine
def c_hook(c, t):
    wall(c)
    c.drawRect(skia.Rect.MakeLTRB(0, 1500, W, H), grad(0, 1500, 0, H, ['#b7d2cd', '#9cbdb7'])); c.drawRect(skia.Rect.MakeXYWH(0, 1500, W, 10), P('#000000', 40))
    title2(c, 'The ER vending machine.', 'Everything in it is free.', 356, INK, TEAL_D, shadow=0, size=100, sub_size=84)
    brand_bar(c)
    mx, my, mw, mh = 60, 560, 700, 960
    sh = math.sin(t * 46) * 4 * clamp(1 - abs(t - 1.75) / .3)                                        # rattles when he presses
    c.save(); c.translate(sh, 0)
    c.drawOval(skia.Rect.MakeXYWH(mx - 20, my + mh - 20, mw + 40, 60), P('#000000', 80, blur=16))
    rr(c, mx, my, mw, mh, 30, grad(mx, 0, mx + mw, 0, [BODY, BODY_D])); rr(c, mx + 10, my + 10, mw - 20, 44, 16, P(TEAL))
    text(c, 'STAFF ONLY  ·  ER', mx + mw / 2, my + 43, 28, '#ffffff', 900, 'c')
    gx, gy, gw, gh = mx + 30, my + 74, 470, 640
    rr(c, gx, gy, gw, gh, 16, grad(0, gy, 0, gy + gh, ['#dff1f4', '#b9dfe6']))
    for r, (fn, n) in enumerate(ROWS):
        ry = gy + r * 160
        if t < .15 + r * .14: continue
        k = pop((t - .15 - r * .14) / .35)
        for j, x in enumerate(xs(n, gx + 56, gx + gw - 6)):
            fn(c, j, x, ry + 76, .5 * k, t)
        c.drawRect(skia.Rect.MakeXYWH(gx, ry + 140, gw, 18), P('#8a9bab')); c.drawRect(skia.Rect.MakeXYWH(gx, ry + 140, gw, 5), P('#ffffff', 120))
        c.drawCircle(gx + 30, ry + 76, 24, P(INK)); text(c, 'ABCD'[r], gx + 30, ry + 90, 34, GOLD, 900, 'c')
    rr(c, gx, gy, gw, gh, 16, P('#0b1622', stroke=8))
    g = skia.Path(); g.moveTo(gx + 60, gy); g.lineTo(gx + 150, gy); g.lineTo(gx + 20, gy + gh); g.lineTo(gx, gy + gh); g.lineTo(gx, gy + 300); g.close(); c.drawPath(g, P('#ffffff', 34))
    px = gx + gw + 26                                                                                # control panel
    led(c, px, gy, 150, 80, on=(t * 3) % 1 < .7 or t > 1.6)
    text(c, 'PRICE', px + 75, gy + 112, 24, '#9fb2c2', 900, 'c')
    press = int((t - 1.6) / .28) if t > 1.6 else -1
    for r in range(4):
        on = r == press % 4 and press >= 0
        by = gy + 140 + r * 92
        rr(c, px + 20, by, 110, 76, 16, P(GOLD if on else '#e9edf1')); rr(c, px + 20, by, 110, 76, 16, P('#000000', 60, stroke=4)); text(c, 'ABCD'[r], px + 75, by + 55, 48, INK, 900, 'c')
    rr(c, px + 20, gy + 520, 110, 20, 8, P('#06120c')); text(c, 'NO COINS', px + 75, gy + 574, 20, '#9fb2c2', 900, 'c'); text(c, 'NEEDED', px + 75, gy + 598, 20, '#9fb2c2', 900, 'c')
    rr(c, gx, my + 750, gw, 150, 18, P('#06101a')); rr(c, gx + 16, my + 766, gw - 32, 118, 12, P('#33475b')); text(c, 'PUSH', gx + gw / 2, my + 842, 44, '#9fb2c2', 900, 'c')
    c.restore()
    reach = t > 1.4
    doctor(c, 900, 1560, .74, 'intern', t, la=10, ra=(-98 + math.sin(t * 9) * 7) if reach else -12, mood='happy' if reach else 'ok', flip=True)
    if t > .9: pill(c, 880, 880, '$0.00', INK, LED, 54, pop((t - .9) / .35))
    if t > 1.9: pill(c, 870, 1000, 'PRESS A.', GOLD, INK, 40, pop((t - 1.9) / .35))


# ---------------------------------------------------------------- scenes 1-4: one row close up, dropping into the tray
SHELF_Y, TRAY_Y = 800, 1226


def row(r, top, sub, step, labels=None, extra=None, a0=.55):
    fn, n = ROWS[r]; X = xs(n, 70, 1010)
    def f(c, t):
        wall(c)
        k0 = ease(t / .3)
        title2(c, top if not callable(top) else top(t), sub, 356, INK, TEAL_D, a=255 * k0, dy=(1 - k0) * 24, shadow=0, size=100, sub_size=84)
        brand_bar(c)
        rr(c, 30, 560, 1020, 1030, 34, P('#000000', 90, blur=20)); rr(c, 30, 552, 1020, 1030, 34, grad(30, 0, 1050, 0, [BODY, BODY_D]))
        rr(c, 60, 584, 960, 360, 18, grad(0, 584, 0, 944, ['#dff1f4', '#b9dfe6']))                    # glass + shelf
        c.drawRect(skia.Rect.MakeXYWH(60, 904, 960, 40), P('#8a9bab')); c.drawRect(skia.Rect.MakeXYWH(60, 904, 960, 8), P('#ffffff', 130))
        rr(c, 60, 1070, 960, 330, 22, P('#06101a')); rr(c, 78, 1088, 924, 294, 14, grad(0, 1088, 0, 1382, ['#22384f', '#33475b']))   # tray
        landed = 0
        for j, x in enumerate(X):
            d0 = a0 + j * step; p = clamp((t - d0) / .38)
            spin = clamp((t - d0 + .3) / .3) if t < d0 else 1
            if p <= 0:
                y = SHELF_Y; sc = 1.0; wob = math.sin(t * 40) * 4 * spin
            else:
                y = lerp(SHELF_Y, TRAY_Y, p * p) - (abs(math.sin(clamp((t - d0 - .38) / .3) * math.pi)) * 26 if p >= 1 else 0); sc = 1.0 + .08 * math.sin(clamp((t - d0 - .38) / .3) * math.pi) if p >= 1 else 1.0; wob = 0
                if p >= 1: landed += 1
            if p > 0: c.drawOval(skia.Rect.MakeXYWH(x - 70, TRAY_Y + 84, 140, 22), P('#000000', 90 * p, blur=8))
            if p >= 1: c.drawCircle(x, TRAY_Y, 100, P(GOLD if (r in (2, 3) and j == (4 if r == 2 else 0)) else '#ffffff', 50, blur=24))
            fn(c, j, x + wob, y, sc, t)
            if p <= 0:                                                                                # the coil in front of what it holds
                for q in range(3): c.drawArc(skia.Rect.MakeXYWH(x - 66 + q * 14, SHELF_Y + 40 - q * 2, 132 - q * 28, 70), 10 + spin * 40, 160, False, P('#5b6672', 220, stroke=7))
            rr(c, x - 52, 912, 104, 26, 8, P('#06120c')); text(c, 'FREE', x, 933, 22, LED, 900, 'c')
            if labels and p >= 1:
                pill(c, x, 1352, labels[j], GOLD if (r == 3 and j == 0) else '#ffffff', INK, fit(labels[j], 32, 180), clamp(pop((t - d0 - .38) / .3)))
        rr(c, 60, 584, 960, 360, 18, P('#0b1622', stroke=8))
        g = skia.Path(); g.moveTo(140, 584); g.lineTo(260, 584); g.lineTo(120, 944); g.lineTo(60, 944); g.lineTo(60, 800); g.close(); c.drawPath(g, P('#ffffff', 30))
        c.drawCircle(120, 648, 44, P(INK)); c.drawCircle(120, 648, 44, P(GOLD, stroke=6)); text(c, 'ABCD'[r], 120, 670, 60, GOLD, 900, 'c')
        for j, x in enumerate(X):                                                                     # chute arrows
            if landed <= j: text(c, 'v', x, 1030, 44, '#ffffff', 900, 'c', a=70 + 60 * math.sin(t * 8 + j))
        if extra: extra(c, t, landed)
        for q in range(4):                                                                            # keypad strip
            on = q == r; bx = 84 + q * 118
            rr(c, bx, 1434, 100, 100, 20, P(GOLD if on else '#e9edf1', 255 if on else 110)); text(c, 'ABCD'[q], bx + 50, 1503, 56, INK, 900, 'c', a=255 if on else 150)
        text(c, 'PRICE', 590, 1470, 26, '#9fb2c2', 900)
        led(c, 760, 1434, 236, 100, on=(t * 2.5) % 1 < .75)
        text(c, 'ROW ' + 'ABCD'[r], 590, 1516, 38, '#ffffff', 900)
    return f


def x_patients(c, t, landed):
    if landed >= 5:
        k = pop((t - 2.2) / .3) if t > 2.2 else 0
        if k: pill(c, 720, 1352, '+158 more. No diagnosis given.', GOLD, INK, 34, k)
    if landed:
        for j, x in enumerate(xs(5, 70, 1010)[:landed]):
            K = CASES[FACES[j]]
            c.drawCircle(x + 54, TRAY_Y - 56, 24, P(TRI[K['triage']])); c.drawCircle(x + 54, TRAY_Y - 56, 24, P('#ffffff', stroke=5)); text(c, str(K['triage']), x + 54, TRAY_Y - 45, 30, INK if K['triage'] == 3 else '#ffffff', 900, 'c')


def n_patients(t):
    return f'Row A: {int(round(163 * eio((t - .1) / 1.4)))} patients.'


SC = [(c_hook, 2.9),
      (row(0, n_patients, 'Nobody tells you the diagnosis.', .3, extra=x_patients), 3.1),
      (row(1, 'Row B: four moves.', 'Every single patient.', .36, [f'{i + 1}. {m[1]}' for i, m in enumerate(MOVES)]), 2.9),
      (row(2, 'Row C: five ranks.', 'Intern to ED Director.', .34), 3.1),
      (row(3, 'Row D: four ways to play.', 'Start with Career.', .36, [m[1] for m in MODES]), 3.0),
      (cta2('Everything in it is free.', 'Start as an Intern.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]
STEP = [None, .3, .36, .34, .36]

VOICE = [(0.15, 'The E.R. vending machine. Everything in it is free.', 2.65), (T[1] + .2, 'Row A. One hundred and sixty-three patients.', 2.75),
         (T[2] + .2, 'Row B. Four moves for every patient.', 2.55), (T[3] + .2, 'Row C. Five ranks. Intern to E.D. Director.', 2.75),
         (T[4] + .2, 'Row D. Four ways to play. Start with career.', 2.65), (T[5] + .3, 'Bedside Bay. Play free.', 2.9)]


def soundtrack(wav):
    import sound
    cues = [(.15 + r * .14, 'pop') for r in range(4)] + [(.9, 'cash'), (1.6, 'beep'), (1.9, 'pop')]
    for s in range(1, 5):
        n = ROWS[s - 1][1]
        cues += [(T[s] - .22, 'whoosh'), (T[s] + .1, 'beep')] + [(T[s] + .55 + j * STEP[s] + .36, 'pop') for j in range(n)]
        cues += [(T[s] + .55 + (n - 1) * STEP[s] + .5, 'cash' if s in (1, 3) else 'ding')]
    cues += [(T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'upbeat', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .14)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.2), (0, 2.7), (1, 0.4), (1, 1.5), (1, 2.9), (2, 1.3), (2, 2.7), (3, 1.4), (3, 2.9), (4, 2.8), (5, 3.0)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 6)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
