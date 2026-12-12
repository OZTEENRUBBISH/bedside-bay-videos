"""Full Game variant 30 — "This is 1 patient. Easy, right?" One long zoom-out: the video opens tight on a single patient's
face, then the camera pulls back without stopping while a counter races from 1 to 163 and the screen fills with every
patient in the game (a 13-wide grid of 163 faces). Then back in on one of them for the four moves (Talk, Examine, Tests,
Treat) and "Nobody tells you the diagnosis", the five ranks as a ladder Dr John Smith climbs (Intern to ED Director),
the four ways to play (Career, Quick shift, Case practice, First aid), end card.
Only facts from CLAUDE.md. The faces are the kit's illustrated patients repeated to make up the count. Music: tense.
Video: python3 fullgame_30_zoom_out.py <out.mp4>     Preview: python3 fullgame_30_zoom_out.py preview <sheet.jpg>
One frame: python3 fullgame_30_zoom_out.py frame <scene> <t> <out.jpg>     Voice check: python3 fullgame_30_zoom_out.py phonemes"""
from common import *
import json

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
CASES = json.load(open(os.path.join(KIT, 'cases.json')))
MOVES = [('talk', 'Talk'), ('examine', 'Examine'), ('tests', 'Tests'), ('treat', 'Treat')]
MODES = [('career', 'Career', GOLD, INK), ('shift', 'Quick shift', '#3a8fd6', '#ffffff'), ('practice', 'Case practice', '#8a63d2', '#ffffff'),
         ('firstaid', 'First aid', '#e5484d', '#ffffff')]
MCOL = ['#17b3a3', '#3a8fd6', '#8a63d2', '#e5484d']
RED = '#e5484d'
D_ZOOM, D_MOV, D_RANK, D_ALL, D_CTA = 4.6, 3.4, 3.2, 2.8, 3.2
HOLD, OUT_END = 1.3, 3.7               # the zoom-out runs between these times
Z0 = 7.0                               # zoom at the start
GX, GY, CELL, COLS = 540, 1020, 73.8, 13
HERO = CASES[8]                        # the first face on screen

_img = {}


def face_img(k, mood):
    key = (k, mood)
    if key not in _img:
        s = skia.Surface(260, 260); K = CASES[k]; face(s.getCanvas(), 130, 130, 120, K['skin'], K['hair'], K['style'], mood, 1.0 + k)
        _img[key] = s.makeImageSnapshot()
    return _img[key]


def cells():
    """163 grid positions (unzoomed), the centre one first."""
    out = []
    for r in range(13):
        cols = range(13) if r < 12 else range(3, 10)
        for q in cols: out.append((GX + (q - 6) * CELL, GY + (r - 6) * CELL, r, q))
    out.sort(key=lambda p: (p[0] - GX) ** 2 + (p[1] - GY) ** 2)
    return out


CELLS = cells(); assert len(CELLS) == 163
HK = CASES.index(HERO)


def back(c, t, cols=('#0c1730', '#3c1444')):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, list(cols)))
    for i in range(1, 9): c.drawLine(i * 120, 0, i * 120, H, P('#ffffff', 7, stroke=2, cap=False))
    for i in range(1, 16): c.drawLine(0, i * 120, W, i * 120, P('#ffffff', 7, stroke=2, cap=False))


def zoom(t):
    u = eio((t - HOLD) / (OUT_END - HOLD)); return Z0 ** (1 - u), u


def grid(c, t, z):
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 520, W, 1500))
    pnt = skia.Paint(AntiAlias=True); oth = clamp((t - HOLD + .1) / .3); pnt.setAlphaf(oth)   # the others fade in as the camera starts to pull back
    for n, (x, y, r, q) in enumerate(CELLS):
        sx = GX + (x - GX) * z; sy = GY + (y - GY) * z; rad = 32 * z
        if sx < -rad or sx > W + rad or sy < 500 - rad or sy > 1520 + rad: continue
        if n == 0 and rad > 70:
            face(c, sx, sy, rad, HERO['skin'], HERO['hair'], HERO['style'], 'pain', t); continue
        if oth <= 0 and n: continue
        k = HK if n == 0 else (r * 7 + q * 3 + n) % len(CASES)
        wob = math.sin(t * 4 + n) * 2 * min(z, 2)
        im = face_img(k, 'pain' if (n == 0 or (r + q) % 3) else 'ok'); d = rad * 1.083
        c.drawImageRect(im, skia.Rect.MakeXYWH(sx - d, sy - d + wob, 2 * d, 2 * d), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), pnt if n else skia.Paint(AntiAlias=True))
    c.restore()


def f_zoom(c, t):
    back(c, t); z, u = zoom(t)
    grid(c, t, z)
    brand_bar(c)
    n = max(1, min(163, int(round(163 ** u))))
    if t < HOLD + .15:
        title2(c, 'This is 1 patient.', 'Easy, right?', 368, size=112, sub_size=96, shadow=.45)
        if t > .55: pill(c, 540, 1380, f"{HERO['name']}, {HERO['age']}", '#ffffff', INK, 48, pop((t - .55) / .3))
    else:
        done = t >= OUT_END; k = 1 + .08 * clamp(1 - (t - OUT_END) / .25) if done else 1
        c.save(); c.translate(540, 400); c.scale(k, k); text(c, f'{n} patients.' if n > 1 else '1 patient.', 0, 0, 132, GOLD, 900, 'c', shadow=.45); c.restore()
        text(c, 'All yours, Dr John Smith.' if done else 'Keep watching.', 540, 488, 66, '#ffffff', 900, 'c', shadow=.45)
    if t >= OUT_END:
        d = t - OUT_END
        doctor(c, 150, 1740, .42, 'intern', t, la=10, ra=-12, mood='tired')
        pill(c, 640, 1590, 'Day 1. You’re the Intern.', GOLD, INK, 46, pop(d / .3))


def f_moves(c, t):
    back(c, t, ('#0c1730', '#143a66')); brand_bar(c)
    title2(c, 'Each one gets', '4 moves.', 356, a=255 * ease((t + .1) / .3), size=92, sub_size=128, top_col='#ffffff', col=GOLD)
    k0 = ease(t / .35); cx, cy = 540, 990
    pos = [(210, 740), (870, 740), (210, 1240), (870, 1240)]
    for i, (x, y) in enumerate(pos):
        k = clamp((t - .5 - i * .55) / .3)
        if k > 0: c.drawLine(cx, cy, lerp(cx, x, ease(k)), lerp(cy, y, ease(k)), P(MCOL[i], 200, stroke=10))
    c.drawCircle(cx, cy, 214 * k0, P(GOLD, stroke=12)); face(c, cx, cy, 196 * k0 + 1, HERO['skin'], HERO['hair'], HERO['style'], 'pain', t)
    for i, (x, y) in enumerate(pos):
        k = pop((t - .5 - i * .55) / .3)
        if k <= 0: continue
        c.save(); c.translate(x, y); c.scale(k, k)
        c.drawCircle(0, 8, 124, P('#000000', 90, blur=16)); c.drawCircle(0, 0, 124, P(MCOL[i])); c.drawCircle(0, 0, 124, P('#ffffff', stroke=8))
        icon(c, MOVES[i][0], 0, -26, 96, '#ffffff'); text(c, MOVES[i][1], 0, 80, fit(MOVES[i][1], 46, 200), '#ffffff', 900, 'c')
        c.drawCircle(-88, -88, 32, P('#ffffff')); text(c, str(i + 1), -88, -74, 40, INK, 900, 'c'); c.restore()
    if t > 2.7:
        k = pop((t - 2.7) / .3)
        c.save(); c.translate(540, 1500); c.scale(k, k); c.rotate(-2)
        rr(c, -420, -54 + 6, 840, 108, 54, P('#000000', 90, blur=12)); rr(c, -420, -54, 840, 108, 54, P(RED)); text(c, 'Nobody tells you the diagnosis.', 0, 18, 50, '#ffffff', 900, 'c'); c.restore()


def f_ranks(c, t):
    back(c, t, ('#1a1238', '#5a2a12')); brand_bar(c)
    title2(c, 'Get it right. Go up.', '5 ranks to ED Director.', 368, a=255 * ease((t + .1) / .3), size=104, sub_size=78)
    pos = clamp((t - .35) / 2.0) * 4; idx = min(4, int(pos + .001)); into = pos - idx
    for n in range(5):
        y = 1420 - n * 180; lit = n <= idx
        col = (GOLD if n == 4 else ['#17b3a3', '#2aa3c4', '#3a8fd6', '#8a63d2'][n]) if lit else '#ffffff'
        rr(c, 60, y + 8, 560, 132, 34, P('#000000', 80, blur=14)); rr(c, 60, y, 560, 132, 34, P(col, 255 if lit else 40))
        fg = (INK if n == 4 else '#ffffff') if lit else '#ffffff'
        c.drawCircle(132, y + 66, 42, P('#ffffff', 60 if lit else 30)); text(c, str(n + 1), 132, y + 84, 52, fg, 900, 'c', a=255 if lit else 130)
        text(c, RANKS[n], 200, y + 86, 60, fg, 900, a=255 if lit else 130)
    for sx in (40, 640): rr(c, sx, 660, 16, 920, 8, P('#ffffff', 50))
    ay = 1420 - pos * 180 + 66                                         # arrow riding up beside the ladder
    ar = skia.Path(); ar.moveTo(650, ay); ar.lineTo(710, ay - 40); ar.lineTo(710, ay + 40); ar.close(); c.drawPath(ar, P(GOLD))
    jump = math.sin(clamp(into / .35) * math.pi) * 40 if pos < 4 else 0
    c.drawCircle(870, 1100, 230, P(GOLD if idx == 4 else TEAL, 46, blur=80))
    doctor(c, 870, 1420 - jump, .9, OUT[idx], t, la=10, ra=-150 + math.sin(t * 7) * 10 if idx == 4 else -12, mood='tired' if idx == 0 else 'happy')
    if idx == 4:
        for j in range(6):
            a = j * 1.05 + t * 1.2; sparkle(c, 870 + math.cos(a) * 250, 1090 + math.sin(a) * 300, 28 * abs(math.sin(t * 3 + j * 1.3)), 255, '#fff6d8')
    pill(c, 870, 1500, RANKS[idx], GOLD if idx == 4 else '#ffffff', INK, 46)


def f_all(c, t):
    back(c, t); brand_bar(c)
    title2(c, '4 ways to play.', 'Start with Career.', 368, a=255 * ease((t + .1) / .3), size=118, sub_size=88)
    for i, (ic, lab, col, fg) in enumerate(MODES):
        k = ease((t - .2 - i * .22) / .35)
        if k <= 0: continue
        y = 580 + i * 232; dx = (1 - k) * (900 if i % 2 else -900)
        c.save(); c.translate(dx, 0)
        rr(c, 60, y + 10, 960, 200, 50, P('#000000', 90, blur=18)); rr(c, 60, y, 960, 200, 50, P(col))
        c.drawCircle(180, y + 100, 68, P('#ffffff', 60)); icon(c, ic, 180, y + 100, 84, fg); text(c, lab, 290, y + 126, 84, fg, 900)
        c.restore()
    if t > 1.3:
        k = pop((t - 1.3) / .3)
        c.save(); c.translate(850, 590); c.scale(k, k); c.rotate(6); rr(c, -130, -40, 260, 80, 40, P(INK)); text(c, 'Start here', 0, 15, 42, GOLD, 900, 'c'); c.restore()


SC = [(f_zoom, D_ZOOM), (f_moves, D_MOV), (f_ranks, D_RANK), (f_all, D_ALL), (cta2('163 patients are waiting.', 'Start with one.'), D_CTA)]
ST = [sum(d for _, d in SC[:i]) for i in range(len(SC))]

VOICE = [(0.1, 'This is one patient. Easy, right?', 2.0), (2.25, "Now it's one hundred sixty-three.", 2.2),
         (ST[1] + .15, 'Each one gets four moves. Talk. Examine. Tests. Treat.', D_MOV - .3),
         (ST[2] + .15, 'Get it right, and climb five ranks.', D_RANK - .4), (ST[3] + .15, 'Four ways to play. Start with Career.', D_ALL - .3),
         (ST[4] + .15, 'Bedside Bay. Play free.', D_CTA - .4)]


def soundtrack(wav):
    import sound
    ticks = []; last = 0
    for i in range(240):                                               # a tick each time the counter passes another step
        t = HOLD + (OUT_END - HOLD) * i / 240; n = int(round(163 ** zoom(t)[1]))
        if n >= last + max(1, last // 6) and (not ticks or t - ticks[-1] > .06): ticks.append(t); last = n
    cues = [(.02, 'pop'), (.55, 'pop'), (HOLD - .1, 'whoosh'), (HOLD + .1, 'riser')] + [(x, 'tick') for x in ticks] + [(OUT_END, 'impact'), (OUT_END + .05, 'ding')]
    cues += [(ST[1], 'whoosh')] + [(ST[1] + .5 + i * .55, f'step:{i + 1}') for i in range(4)] + [(ST[1] + 2.7, 'beep')]
    cues += [(ST[2], 'whoosh')] + [(ST[2] + .35 + n * .5, f'step:{n}') for n in range(5)] + [(ST[2] + 2.4, 'cash')]
    cues += [(ST[3], 'whoosh')] + [(ST[3] + .25 + i * .22, 'pop') for i in range(4)] + [(ST[3] + 1.3, 'ding'), (ST[4] - .6, 'riser'), (ST[4], 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=HOLD, lift=ST[2], cta=ST[4], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i: flash(c, t, .14)
        if i == 0 and OUT_END <= t < OUT_END + .16: c.drawRect(skia.Rect.MakeWH(W, H), P('#ffffff', 150 * (1 - (t - OUT_END) / .16)))
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.0), (0, 2.0), (0, 2.6), (0, 3.1), (0, 4.3), (1, 0.4), (1, 1.6), (1, 3.2), (2, 0.6), (2, 1.6), (2, 3.0), (3, 2.5), (4, 3.0)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 7)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
