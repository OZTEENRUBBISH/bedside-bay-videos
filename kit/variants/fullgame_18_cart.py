"""Full Game variant 18 — "Four drawers. The whole job is inside." The whole game as the four drawers of a red ER
cart: the cart rolls in with Dr John Smith and its drawers rattle; then each drawer is pulled open and seen from
above: drawer 1 holds the 163 patients (faces, no diagnosis), drawer 2 the four moves, drawer 3 the five rank badges
(his outfit upgrading beside them), drawer 4 the four ways to play with Career in gold; then the end card.
Only facts listed in CLAUDE.md. Music: tense.
Video: python3 fullgame_18_cart.py <out.mp4>          Preview: python3 fullgame_18_cart.py preview <sheet.jpg>"""
from common import *
import json
from case import chip, card, TRI, RED
from fullgame_02 import OUT

CASES = {k['id']: k for k in json.load(open(os.path.join(KIT, 'cases.json')))}
FACES = ['lucy-grant', 'bob-harris', 'priya-sharma', 'graham-peters', 'rita-alvarez', 'kai-tanaka', 'joan-harper', 'ben-taylor',
         'chloe-marsh', 'josh-nguyen', 'nina-kaur']
RED_D, STEEL = '#b9343a', '#c9d2da'
NAMES = ['PATIENTS', 'MOVES', 'RANKS', 'MODES']


def room(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#0b1624', '#0e3a48']))
    c.drawCircle(540, 320, 440, P(TEAL, 30, blur=120))


def cart(c, cx, top, t):
    """Front view of the ER cart: monitor on top, four drawers, wheels."""
    c.drawOval(skia.Rect.MakeXYWH(cx - 290, top + 800, 580, 50), P('#000000', 110, blur=16))
    rr(c, cx - 16, top - 60, 32, 70, 6, P('#5b6672'))                                              # monitor stand
    rr(c, cx - 130, top - 190, 260, 150, 18, P('#0b1218')); rr(c, cx - 130, top - 190, 260, 150, 18, P('#33475b', stroke=6))
    e = skia.Path(); pts = [(0, 0), (.25, 0), (.33, -.5), (.43, .5), (.52, -.2), (.6, 0), (1, 0)]; ph = (t * .7) % 1
    for i, (px, py) in enumerate(pts): (e.lineTo if i else e.moveTo)(cx - 104 + px * 208, top - 112 + py * 70)
    c.drawPath(e, P(TEAL, stroke=6)); c.drawCircle(cx - 104 + ph * 208, top - 112, 7, P('#ffffff', 200))
    rr(c, cx - 276, top, 552, 44, 14, P(STEEL)); rr(c, cx - 262, top + 8, 524, 8, 4, P('#ffffff', 150))
    arm = skia.Path(); arm.moveTo(cx + 250, top + 90); arm.lineTo(cx + 310, top + 90); arm.lineTo(cx + 310, top + 250); arm.lineTo(cx + 250, top + 250)
    c.drawPath(arm, P(STEEL, stroke=16))                                                            # push handle
    rr(c, cx - 250, top + 40, 500, 730, 26, grad(cx - 250, 0, cx + 250, 0, [RED, RED_D]))
    active = int(max(0, t - 1.0) / .4) % 4 if t > 1.0 else -1
    for i in range(4):
        a0 = .15 + i * .16
        if t < a0: continue
        k = pop((t - a0) / .35); on = i == active; y = top + 70 + i * 168
        c.save(); c.translate(cx + (math.sin(t * 40) * 5 if on else 0), y + 75); c.scale(k * (1.05 if on else 1), k * (1.05 if on else 1))
        if on: rr(c, -226, -81, 452, 162, 20, P(GOLD, 170, blur=20))
        rr(c, -220, -70, 440, 150, 16, P('#000000', 70)); rr(c, -220, -75, 440, 150, 16, P('#f0575c' if on else '#d84449')); rr(c, -220, -75, 440, 150, 16, P('#8f2429', stroke=5))
        c.drawCircle(-150, -14, 40, P('#ffffff')); text(c, str(i + 1), -150, 6, 54, RED_D, 900, 'c')
        text(c, '?  ?  ?', 60, 4, 48, '#ffffff', 900, 'c', a=230)
        rr(c, -90, 30, 180, 26, 13, P('#000000', 70)); rr(c, -90, 26, 180, 26, 13, P('#e9edf1'))
        c.restore()
    for wx in (cx - 190, cx + 190):
        rr(c, wx - 10, top + 770, 20, 30, 4, P('#5b6672')); c.drawCircle(wx, top + 812, 34, P('#1c2530')); c.drawCircle(wx, top + 812, 13, P('#8a9bab'))


def c_hook(c, t):
    room(c)
    c.drawRect(skia.Rect.MakeLTRB(0, 1470, W, H), grad(0, 1470, 0, H, ['#0a141f', '#0b1c2a'])); c.drawLine(0, 1470, W, 1470, P('#1d3348', stroke=6, cap=False))
    roll = (1 - ease(t / .5)) * -700
    c.save(); c.translate(roll, 0); cart(c, 370, 690, t); c.restore()
    title2(c, 'Four drawers.', 'The whole job is inside.', 372, size=116, sub_size=84)
    brand_bar(c)
    doctor(c, 880, 1500, .72, 'intern', t, la=10, ra=-150 + math.sin(t * 6) * 12 if t > 1.2 else -12, mood='happy' if t > 1.2 else 'ok', flip=True)
    if t > 1.5: pill(c, 860, 990, 'OPEN THEM.', GOLD, INK, 40, pop((t - 1.5) / .4))


def tray(c, n, t):
    """An open drawer seen from above: steel-lined tray with the red front and its handle at the bottom."""
    room(c)
    k = ease(t / .35)
    c.save(); c.translate(0, (1 - k) * 500)
    rr(c, 52, 572, 976, 820, 34, P('#000000', 120, blur=28))
    rr(c, 60, 560, 960, 760, 30, P('#8a9bab')); rr(c, 84, 584, 912, 680, 18, grad(0, 584, 0, 1264, ['#eef2f6', '#cdd7e0']))
    sp = skia.Paint(AntiAlias=True); sp.setShader(skia.GradientShader.MakeLinear(points=[skia.Point(0, 584), skia.Point(0, 660)], colors=[C('#000000', 70), C('#000000', 0)]))
    c.drawRect(skia.Rect.MakeXYWH(84, 584, 912, 76), sp)
    rr(c, 40, 1262, 1000, 124, 28, grad(0, 1262, 0, 1386, ['#f0575c', RED_D])); rr(c, 40, 1262, 1000, 124, 28, P('#8f2429', stroke=5))
    c.drawCircle(112, 1324, 38, P('#ffffff')); text(c, str(n), 112, 1343, 52, RED_D, 900, 'c')
    text(c, 'DRAWER', 166, 1340, 38, '#ffffff', 900)
    rr(c, 420, 1312, 240, 30, 15, P('#000000', 70)); rr(c, 420, 1306, 240, 30, 15, P('#e9edf1'))
    text(c, NAMES[n - 1], 1000, 1340, 38, '#ffffff', 900, 'r')
    c.restore()
    for i in range(4):                                                                              # which drawer of four
        x = 330 + i * 140; on = i == n - 1
        c.drawCircle(x, 1476, 40 if on else 30, P(GOLD if on else '#ffffff', 255 if on else 70)); text(c, str(i + 1), x, 1476 + (17 if on else 13), 48 if on else 36, INK if on else '#ffffff', 900, 'c')
    return k


def c_patients(c, t):
    k0 = tray(c, 1, t); brand_bar(c)
    n = int(round(163 * eio((t - .1) / 1.3)))
    title2(c, f'Drawer 1: {n} patients.', 'No diagnosis given.', 372, a=255 * k0, dy=(1 - k0) * 30, size=100, sub_size=84)
    for i in range(12):
        a0 = .3 + i * .1
        if t < a0: continue
        k = pop((t - a0) / .3); x = 198 + (i % 4) * 228; y = 694 + (i // 4) * 196
        if i < 11:
            K = CASES[FACES[i]]
            c.drawCircle(x + 4, y + 10, 84 * k, P('#000000', 70, blur=10)); face(c, x, y, 82 * k, K['skin'], K['hair'], K['style'], 'pain' if i % 3 == 0 else 'ok', t + i)
            if k > .9: c.drawCircle(x + 58, y + 60, 24, P(TRI[K['triage']])); c.drawCircle(x + 58, y + 60, 24, P('#ffffff', stroke=5)); text(c, str(K['triage']), x + 58, y + 71, 30, INK if K['triage'] == 3 else '#ffffff', 900, 'c')
        else:
            c.save(); c.translate(x, y); c.scale(k, k); c.drawCircle(0, 0, 84, P(INK)); text(c, '+152', 0, 6, 54, GOLD, 900, 'c'); text(c, 'more', 0, 42, 28, '#ffffff', 800, 'c'); c.restore()


MOVES = [('talk', 'Talk', TEAL), ('examine', 'Examine', '#3a8fd6'), ('tests', 'Tests', '#8a63d2'), ('treat', 'Treat', RED)]


def c_moves(c, t):
    k0 = tray(c, 2, t); brand_bar(c)
    title2(c, 'Drawer 2: four moves.', 'Every single patient.', 372, a=255 * k0, dy=(1 - k0) * 30, size=100, sub_size=84)
    active = int(max(0, t - 1.5) / .32) % 4 if t > 1.5 else -1
    c.drawLine(540, 610, 540, 1240, P('#aab7c3', stroke=6)); c.drawLine(110, 925, 970, 925, P('#aab7c3', stroke=6))   # tray dividers
    for i, (ic, lab, col) in enumerate(MOVES):
        a0 = .3 + i * .24
        if t < a0: continue
        k = pop((t - a0) / .35); on = i == active; x = 312 + (i % 2) * 456; y = 728 + (i // 2) * 316
        c.save(); c.translate(x, y); c.scale(k * (1.07 if on else 1), k * (1.07 if on else 1))
        if on: c.drawCircle(0, 0, 124, P(GOLD, 200, blur=22))
        c.drawCircle(4, 10, 104, P('#000000', 80, blur=12)); c.drawCircle(0, 0, 104, P('#ffffff')); c.drawCircle(0, 0, 90, P(col)); icon(c, ic, 0, 0, 106)
        c.restore()
        pill(c, x, y + 144, f'{i + 1}. {lab}', INK, '#ffffff', 40, clamp(k))


def c_ranks(c, t):
    k0 = tray(c, 3, t); brand_bar(c)
    title2(c, 'Drawer 3: five ranks.', 'Intern to ED Director.', 372, a=255 * k0, dy=(1 - k0) * 30, size=100, sub_size=84)
    step = .46; cur = min(4, int(max(0, t - .4) / step)); lt = max(0, t - .4) - cur * step; top = cur == 4
    for i in range(5):
        y = 604 + (4 - i) * 128; on = i <= cur; here = i == cur and t >= .4
        k = pop(lt / .3) if here else 1
        c.save(); c.translate(390, y + 56); c.scale(k, k)
        if here: rr(c, -292, -64, 584, 128, 26, P(GOLD if top else TEAL, 190, blur=18))
        rr(c, -284, -52, 568, 112, 22, P('#000000', 60)); rr(c, -284, -56, 568, 112, 22, P((GOLD if i == 4 else '#ffffff') if on else '#aab7c3'))
        c.drawCircle(-224, 0, 36, P(INK if on else '#8a9bab')); text(c, str(i + 1), -224, 16, 44, (GOLD if i == 4 else '#ffffff') if on else '#cdd7e0', 900, 'c')
        text(c, RANKS[i], -170, 2, 50, INK if on else '#7f8e9c', 900)
        if on: text(c, 'DR JOHN SMITH', -168, 38, 22, '#7a5a10' if i == 4 else TEAL_D, 900)
        c.restore()
    c.drawCircle(850, 960, 170, P(GOLD if top else TEAL, 110, blur=70))
    doctor(c, 850, 1236, .62, OUT[cur], t, la=10, ra=-150 + math.sin(t * 6) * 10 if top else -12, mood='tired' if cur == 0 else 'happy')
    if cur > 0 and lt < .35:
        for j in range(8):
            a = j * math.pi / 4 + t; sparkle(c, 850 + math.cos(a) * (150 + 60 * lt / .35), 1010 + math.sin(a) * (220 + 60 * lt / .35), 20, 255 * (1 - lt / .35), GOLD)


SUB = [('shift', 'Quick shift', TEAL), ('practice', 'Case practice', '#3a8fd6'), ('firstaid', 'First aid', RED)]


def c_modes(c, t):
    k0 = tray(c, 4, t); brand_bar(c)
    title2(c, 'Drawer 4: four ways to play.', 'Start with Career.', 372, a=255 * k0, dy=(1 - k0) * 30, size=92, sub_size=84)
    if t >= .25:
        k = pop((t - .25) / .4)
        c.save(); c.translate(540, 760); c.rotate(-2); c.scale(k, k); c.translate(-540, -760)
        card(c, 116, 616, 848, 290, 44, col=GOLD); rr(c, 130, 630, 820, 262, 34, P('#ffffff', 120, stroke=5))
        c.drawCircle(256, 760, 96, P(INK)); icon(c, 'career', 256, 760, 116)
        text(c, 'MODE 1', 388, 700, 30, '#7a5a10', 900); text(c, 'Career', 384, 800, 112, INK, 900); text(c, 'Intern to ED Director', 388, 858, 36, INK, 700)
        w = tw('START HERE', 26, 900) + 40; rr(c, 932 - w, 642, w, 52, 26, P(INK)); text(c, 'START HERE', 932 - w / 2, 678, 26, '#ffffff', 900, 'c')
        c.restore()
    for i, (ic, lab, col) in enumerate(SUB):
        a0 = .75 + i * .28
        if t < a0: continue
        k = pop((t - a0) / .35); x = 236 + i * 304
        c.save(); c.translate(x, 1050); c.scale(k, k)
        c.drawCircle(4, 10, 96, P('#000000', 80, blur=12)); c.drawCircle(0, 0, 96, P('#ffffff')); c.drawCircle(0, 0, 82, P(col)); icon(c, ic, 0, 0, 96); c.restore()
        pill(c, x, 1192, lab, INK, '#ffffff', 34, clamp(k))


SC = [(c_hook, 2.9), (c_patients, 3.1), (c_moves, 2.9), (c_ranks, 3.4), (c_modes, 2.9), (cta2('The cart is yours now.', 'Start as an Intern.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, 'Four drawers. The whole job is inside.', 2.6), (T[1] + .2, 'Drawer one. One hundred and sixty-three patients.', 2.8),
         (T[2] + .2, 'Drawer two. Four moves with every patient.', 2.6), (T[3] + .2, 'Drawer three. Five ranks. Intern to E.D. Director.', 2.7),
         (T[4] + .2, 'Drawer four. Four ways to play. Start with career.', 2.6), (T[5] + .3, 'Bedside Bay. Play free.', 2.9)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'whoosh')] + [(.15 + i * .16, 'pop') for i in range(4)] + [(1.0 + i * .4, 'tick') for i in range(4)] + [(1.5, 'ding'), (T[1] - .25, 'whoosh')]
    cues += [(T[1] + .3 + i * .1, 'pop') for i in range(12)] + [(T[1] + 1.5, 'ding'), (T[2] - .25, 'whoosh')]
    cues += [(T[2] + .3 + i * .24, 'pop') for i in range(4)] + [(T[2] + 1.5 + i * .32, 'tick') for i in range(4)] + [(T[3] - .25, 'whoosh')]
    cues += [(T[3] + .4 + i * .46, f'step:{i}') for i in range(5)] + [(T[3] + 2.3, 'cash'), (T[4] - .25, 'whoosh')]
    cues += [(T[4] + .25, 'ding')] + [(T[4] + .75 + i * .28, 'pop') for i in range(3)] + [(T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'tense', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .16)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 0.9), (0, 2.7), (1, 0.7), (1, 2.9), (2, 1.0), (2, 2.7), (3, 0.6), (3, 3.0), (4, 0.6), (4, 2.7), (5, 3.0)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 6)
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
