"""Full Game variant 23 — "Bored tonight? Here's your prescription." The whole game written out on Dr John Smith's
prescription pad, addressed to you. Hook: he holds up the pad (For: YOU. Tonight.). Then one line per scene is written
onto the pad in blue ink with a drawing under it: 163 patients (no diagnosis given), 4 moves each, climb 5 ranks,
4 ways to play (start with Career), and on the last line it is stamped PRICE: FREE and signed. Then the end card.
A playful prop only: no medicine, dose or health advice anywhere. Only facts listed in CLAUDE.md. Music: bright.
Video: python3 fullgame_23_prescription.py <out.mp4>      Preview: python3 fullgame_23_prescription.py preview <sheet.jpg>
One frame: python3 fullgame_23_prescription.py frame <scene> <t> <out.jpg>"""
from common import *
import json
from case import TRI, RED

CASES = {k['id']: k for k in json.load(open(os.path.join(KIT, 'cases.json')))}
FACES = ['megan-lewis', 'bob-harris', 'lucy-grant', 'josh-nguyen', 'nina-kaur']
MOVES = [('talk', 'Talk', TEAL), ('examine', 'Examine', '#3a8fd6'), ('tests', 'Tests', '#8a63d2'), ('treat', 'Treat', RED)]
MODES = [('career', 'Career', GOLD), ('shift', 'Quick shift', TEAL), ('practice', 'Case practice', '#3a8fd6'), ('firstaid', 'First aid', RED)]
PEN, PAPER, RULE, GREY = '#2747a6', '#fdfbf3', '#cfd9e6', '#5b7083'
LINES = ['163 patients', '4 moves each', 'Climb 5 ranks', '4 ways to play']
PX, PY, PW, PH = 70, 560, 940, 1010
LY = [PY + 236 + i * 96 for i in range(4)]         # baselines of the four written lines
IY = PY + 590                                     # top of the drawing area


def desk(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#12324f', '#0a1d30']))
    c.drawCircle(540, 900, 640, P(TEAL, 34, blur=160))
    for i in range(7): c.drawLine(0, 1300 + i * 110, W, 1340 + i * 110, P('#ffffff', 7, stroke=3, cap=False))


def pad(c, x=PX, y=PY, w=PW, h=PH, sub='EMERGENCY ROOM  ·  BEDSIDE BAY'):
    rr(c, x + 10, y + 26, w, h, 26, P('#000000', 120, blur=30))
    for j in (2, 1): rr(c, x + j * 7, y + j * 7, w, h, 22, P('#e3dfd2'))                                # the pages under it
    rr(c, x, y, w, h, 22, P(PAPER))
    hp = skia.Path(); hp.addRoundRect(skia.Rect.MakeXYWH(x, y, w, 120), [22, 22, 22, 22, 0, 0, 0, 0]); c.drawPath(hp, P(TEAL_D))
    logo(c, x + 30, y + 22, 76)
    text(c, 'DR JOHN SMITH', x + 128, y + 62, 40, '#ffffff', 900); text(c, sub, x + 130, y + 98, 24, '#bfe9e4', 900)
    text(c, 'Rx', x + w - 40, y + 92, 84, '#ffffff', 900, 'r')
    for q in range(9): c.drawCircle(x + 60 + q * (w - 120) / 8, y + 4, 9, P('#0a1d30'))                 # binding holes


def written(c, s, x, base, size, k, col=PEN):
    """Blue-ink line revealed left to right; k = 0..1."""
    if k <= 0: return
    w = tw(s, size, 900)
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x - 6, base - size, (w + 14) * clamp(k), size * 1.4)); c.rotate(-1.2, x, base)
    text(c, s, x, base, size, col, 900); c.restore()
    if k < 1:                                                                                         # the pen tip
        tx, ty = x + w * k + 6, base - 4
        p = skia.Path(); p.moveTo(tx, ty); p.lineTo(tx + 26, ty - 70); p.lineTo(tx + 50, ty - 58); p.close(); c.drawPath(p, P(INK))
        c.save(); c.rotate(26, tx + 38, ty - 64); rr(c, tx + 20, ty - 250, 36, 190, 12, P(GOLD)); c.restore()


def page(r, t, wk):
    """The pad with lines 0..r; line r is being written (wk)."""
    pad(c := page.c)
    text(c, 'FOR:', PX + 44, PY + 170, 26, GREY, 900); text(c, 'You.', PX + 124, PY + 172, 40, PEN, 900)
    text(c, 'WHEN:', PX + 470, PY + 170, 26, GREY, 900); text(c, 'Tonight.', PX + 572, PY + 172, 40, PEN, 900)
    for i in range(4):
        c.drawLine(PX + 44, LY[i] + 18, PX + PW - 44, LY[i] + 18, P(RULE, stroke=3, cap=False))
        c.drawCircle(PX + 74, LY[i] - 20, 26, P(TEAL_D if i <= r else '#d5dde5')); text(c, str(i + 1), PX + 74, LY[i] - 6, 36, '#ffffff', 900, 'c')
        if i < r:
            text(c, LINES[i], PX + 124, LY[i], 62, PEN, 900, a=150); check(c, PX + PW - 90, LY[i] - 22, 22, TEAL_D, 9)
        elif i == r:
            rr(c, PX + 30, LY[i] - 70, PW - 60, 92, 16, P(GOLD, 60)); written(c, LINES[i], PX + 124, LY[i], 66, wk)
    c.drawLine(PX + 44, IY - 16, PX + PW - 44, IY - 16, P(RULE, stroke=3, cap=False))


def xs(n, x0=PX + 40, x1=PX + PW - 40):
    return [x0 + (x1 - x0) * (j + .5) / n for j in range(n)]


def d_patients(c, t):
    for j, x in enumerate(xs(5)):
        k = pop((t - .9 - j * .16) / .3)
        if t < .9 + j * .16: continue
        K = CASES[FACES[j]]
        face(c, x, IY + 110, 78 * k, K['skin'], K['hair'], K['style'], 'pain' if j % 2 else 'ok', t + j)
        n = K['triage']; c.drawCircle(x + 54, IY + 52, 24 * k, P(TRI[n])); text(c, str(n), x + 54, IY + 63, 30 * k, '#ffffff', 900, 'c')
    if t > 1.8: pill(c, 540, IY + 262, '+158 more', TEAL_D, '#ffffff', 44, pop((t - 1.8) / .3))
    if t > 2.1:
        k = pop((t - 2.1) / .3); c.save(); c.translate(540, IY + 362); c.scale(k, k); c.rotate(-3)
        rr(c, -330, -44, 660, 88, 14, P(RED, stroke=8)); text(c, 'DIAGNOSIS: NOT GIVEN', 0, 18, 50, RED, 900, 'c'); c.restore()


def d_moves(c, t):
    for j, x in enumerate(xs(4)):
        if t < .8 + j * .3: continue
        k = pop((t - .8 - j * .3) / .3); ic, lab, col = MOVES[j]
        c.drawCircle(x, IY + 130, 96 * k, P(col)); icon(c, ic, x, IY + 130, 110 * k)
        text(c, lab, x, IY + 284, 46, INK, 900, 'c', a=255 * clamp(k))
        c.drawCircle(x - 70, IY + 52, 26 * k, P(INK)); text(c, str(j + 1), x - 70, IY + 64, 34 * k, '#ffffff', 900, 'c')
    if t > 2.1: pill(c, 540, IY + 366, 'For every single patient', GOLD, INK, 42, pop((t - 2.1) / .3))


def d_ranks(c, t):
    X = xs(5)
    for j, x in enumerate(X):
        if t < .8 + j * .28: continue
        k = pop((t - .8 - j * .28) / .3); top = j == 4; h = 70 + j * 45; base = IY + 340
        rr(c, x - 80, base - h * k, 160, h * k, 14, P(GOLD if top else TEAL_D if j % 2 else TEAL))
        text(c, str(j + 1), x, base - h * k + 62, 54, INK if top else '#ffffff', 900, 'c', a=255 * clamp(k))
        text(c, RANKS[j], x, base + 44, fit(RANKS[j], 34, 164), INK, 900, 'c', a=255 * clamp(k))
        if top and t > .8 + j * .28 + .3:
            for q in range(4): sparkle(c, x + math.cos(q * 1.6 + t * 2) * 96, base - h - 40 + math.sin(q * 1.6 + t * 2) * 36, 22 * abs(math.sin(t * 3 + q)), 255, GOLD)
    j = min(4, int(max(0, t - .8) / .28))                                                              # he climbs
    if t > .8: doctor(c, X[j], IY + 340 - (70 + j * 45), .2, ['intern', 'resident', 'surgeon', 'consultant', 'director'][j], t, mood='happy')


def d_modes(c, t):
    for j, x in enumerate(xs(4)):
        if t < .7 + j * .26: continue
        k = pop((t - .7 - j * .26) / .3); ic, lab, col = MODES[j]; gold = j == 0
        c.save(); c.translate(x, IY + 150); c.scale(k, k)
        rr(c, -104, -124, 208, 268, 28, P('#000000', 50, blur=10)); rr(c, -104, -130, 208, 268, 28, P(col));
        c.drawCircle(0, -30, 64, P(INK if gold else '#ffffff', 255 if gold else 60)); icon(c, ic, 0, -30, 84, GOLD if gold else '#ffffff')
        text(c, lab, 0, 96, fit(lab, 38, 188), INK if gold else '#ffffff', 900, 'c'); c.restore()
    if t > 1.5: pill(c, xs(4)[0] + 20, IY + 16, 'START HERE', INK, GOLD, 30, pop((t - 1.5) / .3))
    if t > 1.9:
        k = pop((t - 1.9) / .3); c.save(); c.translate(300, IY + 356); c.scale(k, k); c.rotate(-4)
        rr(c, -210, -46, 420, 92, 14, P(RED, stroke=8)); text(c, 'PRICE: FREE', 0, 20, 56, RED, 900, 'c'); c.restore()
    written(c, 'Dr John Smith', 580, IY + 356, 54, clamp((t - 2.0) / .6))
    if t > 2.0: c.drawLine(560, IY + 374, PX + PW - 50, IY + 374, P(INK, 160, stroke=3, cap=False)); text(c, 'SIGNED', 560, IY + 404, 22, GREY, 900)


def c_hook(c, t):
    desk(c)
    title2(c, 'Bored tonight?', 'Here’s your prescription.', 356, size=120, sub_size=84)
    brand_bar(c)
    k = ease((t + .3) / .6)
    c.save(); c.translate(-(1 - k) * 700, 0); c.rotate(-5, 380, 1100)
    x, y, w, h = 60, 600, 640, 880
    pad(c, x, y, w, h, 'EMERGENCY ROOM')
    text(c, 'FOR:', x + 40, y + 216, 34, GREY, 900); written(c, 'You.', x + 40, y + 320, 110, clamp((t - .5) / .4))
    c.drawLine(x + 40, y + 346, x + w - 40, y + 346, P(RULE, stroke=4, cap=False))
    text(c, 'WHEN:', x + 40, y + 430, 34, GREY, 900); written(c, 'Tonight.', x + 40, y + 534, 110, clamp((t - 1.1) / .5))
    c.drawLine(x + 40, y + 560, x + w - 40, y + 560, P(RULE, stroke=4, cap=False))
    text(c, 'TAKE:', x + 40, y + 644, 34, GREY, 900)
    if t > 1.8:
        for j in range(4):
            if t > 1.8 + j * .18: c.drawCircle(x + 80 + j * 130, y + 740, 50 * pop((t - 1.8 - j * .18) / .25), P(TEAL_D)); text(c, str(j + 1), x + 80 + j * 130, y + 760, 56, '#ffffff', 900, 'c')
    c.restore()
    doctor(c, 880, 1560, .76, 'consultant', t, la=10, ra=(-100 + math.sin(t * 7) * 6) if t > .4 else -12, mood='happy', flip=True)
    if t > 2.0: pill(c, 850, 880, '4 lines.', GOLD, INK, 48, pop((t - 2.0) / .3))


def line(r, top, sub, draw):
    def f(c, t):
        desk(c)
        k0 = ease(t / .3)
        title2(c, top if not callable(top) else top(t), sub, 356, a=255 * k0, dy=(1 - k0) * 24, size=104, sub_size=80)
        brand_bar(c)
        page.c = c; page(r, t, clamp((t - .15) / .6))
        draw(c, t)
    return f


def n_patients(t):
    return f'Take {int(round(163 * eio((t - .1) / 1.3)))} patients.'


SC = [(c_hook, 2.9),
      (line(0, n_patients, 'Nobody tells you the diagnosis.', d_patients), 3.1),
      (line(1, 'Four moves each.', 'Talk. Examine. Tests. Treat.', d_moves), 3.0),
      (line(2, 'Climb five ranks.', 'Intern to ED Director.', d_ranks), 3.0),
      (line(3, 'Four ways to play.', 'Start with Career.', d_modes), 3.2),
      (cta2('Doctor’s orders.', 'Start as an Intern tonight.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, "Bored tonight? Here's your prescription.", 2.65), (T[1] + .2, 'Take one hundred and sixty-three patients.', 2.75),
         (T[2] + .2, 'Four moves each. Talk, examine, tests, treat.', 2.7), (T[3] + .2, 'Climb five ranks. Intern to E.D. Director.', 2.7),
         (T[4] + .2, 'Four ways to play. Start with career.', 2.8), (T[5] + .2, "Doctor's orders. Bedside Bay. Play free.", 3.1)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'whoosh'), (.5, 'tick'), (.7, 'tick'), (1.1, 'tick'), (1.35, 'tick')] + [(1.8 + j * .18, 'pop') for j in range(4)] + [(2.0, 'ding')]
    for s in range(1, 5): cues += [(T[s] - .22, 'whoosh')] + [(T[s] + .2 + j * .12, 'tick') for j in range(5)]
    cues += [(T[1] + .9 + j * .16, 'pop') for j in range(5)] + [(T[1] + 2.1, 'impact')]
    cues += [(T[2] + .8 + j * .3, 'pop') for j in range(4)] + [(T[2] + 2.1, 'ding')]
    cues += [(T[3] + .8 + j * .28, f'step:{j}') for j in range(5)] + [(T[3] + 2.2, 'cash')]
    cues += [(T[4] + .7 + j * .26, 'pop') for j in range(4)] + [(T[4] + 1.9, 'impact'), (T[4] + 2.6, 'cash')]
    cues += [(T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'bright', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .14)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.3), (0, 2.7), (1, 0.4), (1, 2.9), (2, 1.3), (2, 2.8), (3, 1.4), (3, 2.8), (4, 1.2), (4, 3.0), (5, 3.0)]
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
