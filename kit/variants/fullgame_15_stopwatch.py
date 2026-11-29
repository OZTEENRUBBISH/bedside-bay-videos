"""Full Game variant 15 — "The whole game in 12 seconds. Go." A speed-run of the game against a stopwatch: a timer bar
under the brand pill runs from 12.0 to 0.0 in real time while four number-led cards go by: 163 patients (faces popping in
while the number counts up), 4 moves (Talk, Examine, Tests, Treat), 5 ranks (Dr John Smith climbing five steps, Intern to
ED Director) and 4 ways to play (Career marked START HERE). The bar turns gold, then red for the last three seconds.
Only facts from CLAUDE.md. Music: tense.
Video: python3 fullgame_15_stopwatch.py <out.mp4>     Preview: python3 fullgame_15_stopwatch.py preview <sheet.jpg>
One frame: python3 fullgame_15_stopwatch.py frame <scene> <t> <out.jpg>"""
from common import *
import json

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
CASES = json.load(open(os.path.join(KIT, 'cases.json')))
MOVES = [('talk', 'Talk'), ('examine', 'Examine'), ('tests', 'Tests'), ('treat', 'Treat')]
MODES = [('career', 'Career'), ('shift', 'Quick shift'), ('practice', 'Case practice'), ('firstaid', 'First aid')]
RED = '#e5484d'
TOTAL = 12.0
D_HOOK, D_PAT, D_MOV, D_RNK, D_MOD, D_CTA = 2.6, 3.0, 3.0, 3.2, 2.8, 3.2


def back(c, t, tint=TEAL):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, ['#0a1a2c', '#0d3540']))
    c.drawCircle(540, 760, 560, P(tint, 30, blur=150))
    for i in range(12):  # faint stopwatch tick marks radiating from the centre
        a = i * math.pi / 6 + t * .25
        c.drawLine(540 + math.cos(a) * 760, 960 + math.sin(a) * 760, 540 + math.cos(a) * 980, 960 + math.sin(a) * 980, P('#ffffff', 16, stroke=10))


def timer(c, left, t):
    """The running clock under the brand pill. left = seconds left (12.0 .. 0.0)."""
    left = clamp(left, 0, TOTAL); f = left / TOTAL
    col = RED if left <= 3 else (GOLD if left <= 6 else TEAL)
    x, y, w, h = 70, 296, 670, 34
    rr(c, x, y, w, h, 17, P('#ffffff', 46))
    if f > 0: rr(c, x, y, max(h, w * f), h, 17, P(col))
    for i in range(1, 12): c.drawLine(x + w * i / 12, y + 6, x + w * i / 12, y + h - 6, P('#0a1a2c', 110, stroke=3, cap=False))
    pulse = 1 + (.08 * abs(math.sin(t * math.pi * 2)) if left <= 3 and left > 0 else 0)
    c.save(); c.translate(1010, 330); c.scale(pulse, pulse)
    text(c, f'{left:04.1f}', -52, 0, 76, col if left <= 6 else '#ffffff', 900, 'r'); text(c, 's', 0, 0, 52, '#bfe9e4', 900, 'r'); c.restore()


def bignum(c, num, label, sub, t, col=GOLD, size=300):
    k = pop(t / .3)
    c.save(); c.translate(540, 600); c.scale(k, k); text(c, num, 0, 0, size, col, 900, 'c', shadow=.4); c.restore()
    a = 255 * ease((t - .12) / .3)
    text(c, label, 540, 706, 96, '#ffffff', 900, 'c', a=a, shadow=.35)
    text(c, sub, 540, 772, 46, '#bfe9e4', 800, 'c', a=a)


def stopwatch(c, cx, cy, r, frac, t):
    """Big illustrated stopwatch. frac = share of the dial still left (1 = full)."""
    rr(c, cx - 34, cy - r - 74, 68, 60, 12, P('#c9d2da')); rr(c, cx - 56, cy - r - 100, 112, 40, 14, P('#eef2f6'))
    c.save(); c.rotate(38, cx, cy); rr(c, cx - 22, cy - r - 52, 44, 44, 10, P('#c9d2da')); c.restore()
    c.drawCircle(cx, cy + 12, r + 26, P('#000000', 90, blur=26))
    c.drawCircle(cx, cy, r + 26, P('#eef2f6')); c.drawCircle(cx, cy, r, P(INK))
    c.drawArc(skia.Rect.MakeXYWH(cx - r + 30, cy - r + 30, 2 * r - 60, 2 * r - 60), -90, 360 * frac, False, P(TEAL, stroke=36, cap=False))
    for i in range(12):
        a = i * math.pi / 6 - math.pi / 2
        c.drawLine(cx + math.cos(a) * (r - 76), cy + math.sin(a) * (r - 76), cx + math.cos(a) * (r - 58), cy + math.sin(a) * (r - 58), P('#ffffff', 200, stroke=8))
    text(c, '12', cx, cy + 62, 190, '#ffffff', 900, 'c'); text(c, 'SECONDS', cx, cy + 122, 40, '#bfe9e4', 900, 'c')


def f_hook(c, t):
    back(c, t); brand_bar(c); timer(c, TOTAL, t)
    title2(c, 'The whole game', 'in 12 seconds.', 500, size=112, sub_size=112)
    wob = math.sin(t * 30) * 3 * clamp((t - 1.3) / .3) * (1 if t < 2.0 else 0)
    c.save(); c.rotate(wob, 400, 1080); stopwatch(c, 400, 1090, 250, 1.0, t); c.restore()
    c.drawCircle(830, 1210, 230, P(TEAL, 46, blur=70))
    doctor(c, 836, 1500, .92, 'intern', t, la=10, ra=-150 + math.sin(t * 7) * 10 if t > 1.9 else -12, mood='ok')
    pill(c, 836, 1560, 'Dr John Smith', '#ffffff', INK, 34)
    if t > 1.95:
        k = pop((t - 1.95) / .28)
        c.save(); c.translate(400, 1480); c.scale(k, k); c.rotate(-6)
        rr(c, -170, -84 + 10, 340, 168, 50, P('#000000', 90, blur=20)); rr(c, -170, -84, 340, 168, 50, P(GOLD)); text(c, 'GO!', 0, 46, 132, INK, 900, 'c'); c.restore()


FACES = [(190 + (i % 5) * 175, 940 + (i // 5) * 172) for i in range(15)]


def f_patients(c, t):
    back(c, t); brand_bar(c); timer(c, TOTAL - t, t)
    n = int(round(163 * eio(t / 1.5)))
    bignum(c, str(max(n, 1)), 'patients', 'All waiting for Dr John Smith.', t)
    for i, (x, y) in enumerate(FACES):
        k = pop((t - .15 - i * .085) / .28)
        if k <= 0: continue
        K = CASES[(i * 5 + 3) % len(CASES)]
        c.save(); c.translate(x, y); c.scale(k, k); c.drawCircle(0, 8, 76, P('#000000', 80, blur=14))
        face(c, 0, 0, 74, K['skin'], K['hair'], K['style'], 'pain' if i % 3 else 'ok', t + i); c.restore()
    if t > 1.7: pill(c, 540, 1470, '+ 148 more in the waiting room', GOLD, INK, 44, pop((t - 1.7) / .3))


def f_moves(c, t):
    back(c, t, '#3a8fd6'); brand_bar(c); timer(c, TOTAL - D_PAT - t, t)
    bignum(c, '4', 'moves', 'Nobody tells you the diagnosis.', t)
    for i, (ic, lab) in enumerate(MOVES):
        k = pop((t - .45 - i * .5) / .3)
        if k <= 0: continue
        x, y = 60 + (i % 2) * 500, 860 + (i // 2) * 330
        c.save(); c.translate(x + 230, y + 150); c.scale(k, k)
        rr(c, -230, -150 + 12, 460, 300, 44, P('#000000', 90, blur=22)); rr(c, -230, -150, 460, 300, 44, P('#ffffff'))
        c.drawCircle(0, -40, 84, P(TEAL)); icon(c, ic, 0, -40, 104, '#ffffff')
        text(c, lab, 0, 112, 68, INK, 900, 'c'); c.drawCircle(-180, -100, 30, P(INK)); text(c, str(i + 1), -180, -86, 38, '#ffffff', 900, 'c')
        c.restore()


def f_ranks(c, t):
    back(c, t, '#8a5cf6'); brand_bar(c); timer(c, TOTAL - D_PAT - D_MOV - t, t)
    bignum(c, '5', 'ranks', 'Intern to ED Director.', t)
    cur = -1
    for i in range(5):
        if t >= .4 + i * .48: cur = i
    for i, rk in enumerate(RANKS):
        x = 124 + i * 208; top = 1400 - i * 62; on = i <= cur
        col = (GOLD if i == 4 else TEAL) if on else '#33475b'
        rr(c, x - 94, top, 188, 1580 - top, 18, P(col, 255 if on else 190))
        text(c, str(i + 1), x, top + 76, 70, INK if on else '#8a9bab', 900, 'c')
        ws = rk.split()
        if len(ws) == 1: text(c, rk, x, 1556, fit(rk, 34, 172), INK if on else '#c3cfd9', 900, 'c')
        else: text(c, ws[0], x, 1524, 34, INK if on else '#c3cfd9', 900, 'c'); text(c, ws[1], x, 1558, 34, INK if on else '#c3cfd9', 900, 'c')
        if on:
            k = pop((t - .4 - i * .48) / .28)
            if i == cur and i == 4: c.drawCircle(x, top - 150, 150, P(GOLD, 80, blur=50))
            doctor(c, x, top + 4, .46 * k, OUT[i], t + i, la=10, ra=(-150 + math.sin(t * 7) * 12) if i == 4 else -12, mood='tired' if i == 0 else 'happy')


def f_modes(c, t):
    left = TOTAL - D_PAT - D_MOV - D_RNK - t
    back(c, t, RED if left <= 3 else TEAL); brand_bar(c); timer(c, left, t)
    bignum(c, '4', 'ways to play', 'Start in Career.', t)
    for i, (ic, lab) in enumerate(MODES):
        k = ease((t - .35 - i * .32) / .3)
        if k <= 0: continue
        y = 850 + i * 176; first = i == 0; dx = (1 - k) * 500
        c.save(); c.translate(dx, 0)
        rr(c, 70, y + 10, 940, 150, 40, P('#000000', 90 * k, blur=20)); rr(c, 70, y, 940, 150, 40, P(GOLD if first else '#ffffff', 255 * k))
        c.drawCircle(160, y + 75, 54, P(INK if first else TEAL, 255 * k)); icon(c, ic, 160, y + 75, 66, GOLD if first else '#ffffff')
        text(c, lab, 244, y + 100, 72, INK, 900, a=255 * k)
        if first: pill(c, 836, y + 75, 'START HERE', INK, GOLD, 34, 1 + .05 * math.sin(t * 9))
        c.restore()
    if left < .45:
        k = pop((.45 - left) / .25)
        c.drawRect(skia.Rect.MakeWH(W, H), P('#0a1a2c', 150 * clamp((.45 - left) / .2)))
        c.save(); c.translate(540, 1010); c.scale(k, k); c.rotate(-5)
        rr(c, -330, -110 + 12, 660, 220, 60, P('#000000', 100, blur=24)); rr(c, -330, -110, 660, 220, 60, P(RED)); text(c, 'TIME!', 0, 62, 170, '#ffffff', 900, 'c'); c.restore()


SC = [(f_hook, D_HOOK), (f_patients, D_PAT), (f_moves, D_MOV), (f_ranks, D_RNK), (f_modes, D_MOD), (cta2('That was 12 seconds.', 'Now it’s your shift.'), D_CTA)]
ST = [sum(d for _, d in SC[:i]) for i in range(len(SC))]   # scene start times

VOICE = [(0.1, 'The whole game in twelve seconds. Go.', 2.4), (ST[1] + .15, 'One hundred sixty-three patients.', 2.6),
         (ST[2] + .15, 'Four moves to solve each one.', 2.6), (ST[3] + .15, 'Five ranks to climb.', 2.6),
         (ST[4] + .15, 'Four ways to play.', 2.2), (ST[5] + .15, 'Time is up. Bedside Bay. Play free.', 2.9)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'pop'), (1.3, 'riser'), (1.95, 'ding')]
    cues += [(ST[1] + i * .5, 'tick') for i in range(18)]                      # the stopwatch, twice a second
    cues += [(ST[i], 'whoosh') for i in (1, 2, 3, 4)]
    cues += [(ST[1] + 1.7, 'pop')] + [(ST[2] + .45 + i * .5, 'pop') for i in range(4)]
    cues += [(ST[3] + .4 + i * .48, f'step:{i}') for i in range(5)] + [(ST[3] + 2.5, 'cash')]
    cues += [(ST[4] + .35 + i * .32, 'pop') for i in range(4)]
    cues += [(ST[5] - 3 + i, 'beep') for i in range(3)] + [(ST[5] - .45, 'impact'), (ST[5] + .1, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=ST[1], lift=ST[3], cta=ST[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if 0 < i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.2), (0, 2.4), (1, 0.3), (1, 1.2), (1, 2.8), (2, 0.6), (2, 1.6), (2, 2.8), (3, 0.5), (3, 1.6), (3, 3.0), (4, 0.5), (4, 1.6), (4, 2.5), (4, 2.75), (5, 0.5), (5, 3.0)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 6)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
