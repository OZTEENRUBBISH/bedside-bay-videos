"""Full Game variant 20 — "Read the monitor. That's your whole job." The whole game as the four readout lines of a
bedside monitor that switches on in a dark bay (planned extra from the 30 Nov review, in the style of "The board is
full" and "Your ER just opened": one real ER object, spoken to "you", the numbers on screen). The lines are labelled
game facts, never vital signs: PATIENTS 163, MOVES 4, RANKS 5, MODES 4. Then the screen zooms to one line per scene:
line 1 the patients (faces with a "?" badge, diagnosis not given), line 2 the four moves, line 3 the five ranks as
signal bars with Dr John Smith's outfit upgrading, line 4 the four ways to play with Career in gold; then the end card.
Only facts listed in CLAUDE.md. Music: tense, with beeps.
Video: python3 fullgame_20_monitor.py <out.mp4>          Preview: python3 fullgame_20_monitor.py preview <sheet.jpg>
One frame: python3 fullgame_20_monitor.py frame <scene> <t> <out.jpg>"""
from common import *
import json
from case import card, RED
from fullgame_02 import OUT

CASES = {k['id']: k for k in json.load(open(os.path.join(KIT, 'cases.json')))}
FACES = ['nina-kaur', 'ethan-brooks', 'megan-lewis', 'clive-dunn', 'zoe-martin', 'tom-silva', 'priya-sharma']
NAMES = ['PATIENTS', 'MOVES', 'RANKS', 'MODES']
SUBS = ['in the game', 'with every patient', 'to climb', 'ways to play']
VALS = [163, 4, 5, 4]
COL = ['#3ddc84', '#4cc9f0', GOLD, '#ff7a90']
SCREEN = '#061016'


def room(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#070d15', '#0b2530']))
    c.drawCircle(540, 900, 560, P(TEAL, 22, blur=140))


def wave(c, kind, x0, x1, y, t, col, amp=26, w=5, a=255):
    """A moving trace for one readout line. Decorative only: 0 pulse, 1 square, 2 stairs, 3 sine."""
    p = skia.Path(); x = x0; first = True
    while x <= x1:
        u = ((x + t * 220) % 200) / 200
        if kind == 0: dy = -amp if .42 < u < .5 else (amp * .5 if .5 <= u < .56 else 0)
        elif kind == 1: dy = -amp if u < .5 else amp * .4
        elif kind == 2: dy = amp * .6 - int(u * 5) * amp * .4
        else: dy = math.sin(u * 2 * math.pi) * amp * .8
        (p.moveTo if first else p.lineTo)(x, y + dy); first = False; x += 4
    c.drawPath(p, P(col, a * .35, stroke=w + 8, blur=8)); c.drawPath(p, P(col, a, stroke=w))


def glow_text(c, s, x, y, size, col, align='l', a=255):
    text(c, s, x, y, size, col, 900, align, a=a * .5); f = font(size, 900); wd = f.measureText(s)
    xx = x - (wd if align == 'r' else wd / 2 if align == 'c' else 0)
    c.drawString(s, xx, y, f, P(col, a * .6, blur=14)); text(c, s, x, y, size, col, 900, align, a=a)


def grid(c, x, y, w, h):
    for gx in range(int(x) + 60, int(x + w), 60): c.drawLine(gx, y, gx, y + h, P('#ffffff', 9, stroke=2, cap=False))
    for gy in range(int(y) + 60, int(y + h), 60): c.drawLine(x, gy, x + w, gy, P('#ffffff', 9, stroke=2, cap=False))


def c_hook(c, t):
    room(c)
    c.drawRect(skia.Rect.MakeLTRB(0, 1490, W, H), grad(0, 1490, 0, H, ['#0a141f', '#0b1c2a'])); c.drawLine(0, 1490, W, 1490, P('#1d3348', stroke=6, cap=False))
    rr(c, 518, 1190, 44, 250, 8, P('#5b6672')); rr(c, 360, 1432, 360, 30, 12, P('#33475b'))                       # stand
    on = clamp((t - .12) / .25)
    if on > 0: rr(c, 40, 520, 1000, 700, 60, P(TEAL, 70 * on, blur=50))
    rr(c, 70, 540, 940, 660, 40, P('#1c2530')); rr(c, 70, 540, 940, 660, 40, P('#33475b', stroke=6))
    rr(c, 100, 570, 880, 600, 22, P(SCREEN))
    c.drawCircle(960, 1185, 7, P('#3ddc84' if t > .12 else '#33475b'))
    if 0 < on < 1:                                                                                              # switch-on line
        c.drawRect(skia.Rect.MakeXYWH(540 - 440 * on, 868, 880 * on, 6), P('#ffffff', 255 * (1 - on * .5)))
    if on >= 1:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(100, 570, 880, 600)); grid(c, 100, 570, 880, 600)
        for i in range(4):
            a0 = .4 + i * .3
            if t < a0: continue
            k = clamp((t - a0) / .2); y = 570 + i * 150; a = 255 * k
            if i: c.drawLine(120, y, 960, y, P('#ffffff', 26, stroke=3, cap=False))
            text(c, NAMES[i], 132, y + 52, 38, COL[i], 900, a=a); text(c, SUBS[i], 132, y + 132, 26, '#8fa3b5', 700, a=a)
            wave(c, i, 132, 620, y + 84, t, COL[i], 20, 5, a)
            n = VALS[i] if i else int(round(163 * eio((t - a0) / .7)))
            glow_text(c, str(n), 950, y + 122, 124, COL[i], 'r', a)
        c.restore()
    title2(c, 'Read the monitor.', 'That’s your whole job.', 372, size=116, sub_size=88)
    brand_bar(c)
    doctor(c, 890, 1620, .6, 'intern', t, la=10, ra=-150 + math.sin(t * 6) * 10 if t > 1.6 else -12, mood='happy' if t > 1.6 else 'ok', flip=True)
    if t > 1.75: pill(c, 250, 1330, 'FOUR LINES.', GOLD, INK, 44, pop((t - 1.75) / .35))


def screen(c, n, t, val=None):
    """The monitor up close with one readout line across the top. Returns the fade-in factor."""
    room(c); k = ease(t / .3); col = COL[n]
    rr(c, 24, 530, 1032, 880, 50, P(col, 60, blur=40))
    rr(c, 40, 540, 1000, 860, 44, P('#1c2530')); rr(c, 40, 540, 1000, 860, 44, P('#33475b', stroke=6))
    rr(c, 66, 566, 948, 808, 24, P(SCREEN)); grid(c, 66, 566, 948, 808)
    text(c, f'LINE {n + 1}', 100, 624, 30, '#8fa3b5', 900); text(c, NAMES[n], 100, 678, 54, col, 900)
    wave(c, n, 100, 640, 730, t, col, 22, 5)
    glow_text(c, str(VALS[n] if val is None else val), 984, 742, 170, col, 'r')
    c.drawLine(90, 778, 990, 778, P('#ffffff', 40, stroke=3, cap=False))
    for i in range(4):                                                                                           # which line of four
        x = 76 + i * 236; on = i == n
        rr(c, x, 1440, 220, 64, 32, P(COL[i]) if on else P('#ffffff', 60, stroke=4))
        text(c, NAMES[i], x + 110, 1483, 28, INK if on else '#9fb2c2', 900, 'c')
    return k


def c_patients(c, t):
    n = int(round(163 * eio((t - .05) / 1.2)))
    k0 = screen(c, 0, t, n); brand_bar(c)
    title2(c, 'Line 1: 163 patients.', 'Nobody tells you the diagnosis.', 372, top_col=COL[0], a=255 * k0, dy=(1 - k0) * 30, size=100, sub_size=78)
    for i in range(8):
        a0 = .3 + i * .12
        if t < a0: continue
        k = pop((t - a0) / .3); x = 190 + (i % 4) * 234; y = 890 + (i // 4) * 200
        if i < 7:
            K = CASES[FACES[i]]
            face(c, x, y, 84 * k, K['skin'], K['hair'], K['style'], 'pain' if i % 3 == 0 else 'ok', t + i)
            if k > .9: c.drawCircle(x + 60, y + 60, 26, P(INK)); c.drawCircle(x + 60, y + 60, 26, P(COL[0], stroke=5)); text(c, '?', x + 60, y + 73, 36, GOLD, 900, 'c')
        else:
            c.save(); c.translate(x, y); c.scale(k, k); c.drawCircle(0, 0, 84, P(COL[0])); text(c, '+156', 0, 6, 54, INK, 900, 'c'); text(c, 'more', 0, 42, 28, INK, 800, 'c'); c.restore()
    if t > 1.5: pill(c, 540, 1296, 'DIAGNOSIS: NOT GIVEN', RED, '#ffffff', 44, pop((t - 1.5) / .35))


MOVES = [('talk', 'Talk'), ('examine', 'Examine'), ('tests', 'Tests'), ('treat', 'Treat')]


def c_moves(c, t):
    k0 = screen(c, 1, t); brand_bar(c)
    title2(c, 'Line 2: 4 moves.', 'Talk. Examine. Tests. Treat.', 372, top_col=COL[1], a=255 * k0, dy=(1 - k0) * 30, size=100, sub_size=80)
    active = int(max(0, t - 1.5) / .32) % 4 if t > 1.5 else -1
    for i, (ic, lab) in enumerate(MOVES):
        a0 = .3 + i * .24
        if t < a0: continue
        k = pop((t - a0) / .35); on = i == active; x = 300 + (i % 2) * 480; y = 896 + (i // 2) * 270
        c.save(); c.translate(x, y); c.scale(k * (1.08 if on else 1), k * (1.08 if on else 1))
        if on: c.drawCircle(0, 0, 112, P(GOLD, 200, blur=22))
        c.drawCircle(0, 0, 92, P('#0c2230')); c.drawCircle(0, 0, 92, P(GOLD if on else COL[1], stroke=8)); icon(c, ic, 0, 0, 104, GOLD if on else COL[1])
        c.restore()
        pill(c, x, y + 132, f'{i + 1}. {lab}', COL[1], INK, 38, clamp(k))


def c_ranks(c, t):
    k0 = screen(c, 2, t); brand_bar(c)
    title2(c, 'Line 3: 5 ranks.', 'Intern to ED Director.', 372, a=255 * k0, dy=(1 - k0) * 30, size=100, sub_size=84)
    step = .44; cur = min(4, int(max(0, t - .4) / step)); lt = max(0, t - .4) - cur * step; top = cur == 4
    for i in range(5):
        y = 1270 - i * 100; ln = 330 + i * 76; on = i <= cur and t >= .4; here = i == cur and t >= .4
        k = pop(lt / .3) if here else 1
        c.save(); c.translate(96, y + 40); c.scale(k, k)
        if here: rr(c, -8, -48, ln + 16, 96, 22, P(GOLD, 170, blur=16))
        if on: rr(c, 0, -40, ln, 80, 16, P(GOLD if i == 4 else '#ffffff'))
        else: rr(c, 0, -40, ln, 80, 16, P('#ffffff', 50, stroke=4))
        c.drawCircle(42, 0, 28, P(INK if on else '#33475b')); text(c, str(i + 1), 42, 13, 36, GOLD if on else '#8fa3b5', 900, 'c')
        text(c, RANKS[i], 84, 16, 44, INK if on else '#8fa3b5', 900)
        c.restore()
    c.drawCircle(860, 1120, 150, P(GOLD if top else TEAL, 90, blur=60))
    doctor(c, 860, 1352, .6, OUT[cur], t, la=10, ra=-150 + math.sin(t * 6) * 10 if top else -12, mood='tired' if cur == 0 else 'happy')
    if cur > 0 and lt < .35:
        for j in range(8):
            a = j * math.pi / 4 + t; sparkle(c, 860 + math.cos(a) * (130 + 50 * lt / .35), 1150 + math.sin(a) * (190 + 50 * lt / .35), 18, 255 * (1 - lt / .35), GOLD)


SUB = [('shift', 'Quick shift'), ('practice', 'Case practice'), ('firstaid', 'First aid')]


def c_modes(c, t):
    k0 = screen(c, 3, t); brand_bar(c)
    title2(c, 'Line 4: 4 ways to play.', 'Start with Career.', 372, top_col=COL[3], a=255 * k0, dy=(1 - k0) * 30, size=96, sub_size=84)
    if t >= .25:
        k = pop((t - .25) / .4)
        c.save(); c.translate(540, 910); c.scale(k, k); c.translate(-540, -910)
        card(c, 110, 800, 860, 220, 40, col=GOLD)
        c.drawCircle(220, 910, 78, P(INK)); icon(c, 'career', 220, 910, 96)
        text(c, 'MODE 1', 330, 866, 28, '#7a5a10', 900); text(c, 'Career', 326, 954, 100, INK, 900)
        w = tw('START HERE', 26, 900) + 40; rr(c, 946 - w, 822, w, 52, 26, P(INK)); text(c, 'START HERE', 946 - w / 2, 858, 26, '#ffffff', 900, 'c')
        c.restore()
    for i, (ic, lab) in enumerate(SUB):
        a0 = .75 + i * .28
        if t < a0: continue
        k = pop((t - a0) / .35); x = 226 + i * 314
        c.save(); c.translate(x, 1160); c.scale(k, k)
        c.drawCircle(0, 0, 84, P('#0c2230')); c.drawCircle(0, 0, 84, P(COL[3], stroke=8)); icon(c, ic, 0, 0, 92, COL[3]); c.restore()
        pill(c, x, 1300, lab, COL[3], INK, 34, clamp(k))


SC = [(c_hook, 2.9), (c_patients, 3.1), (c_moves, 2.9), (c_ranks, 3.3), (c_modes, 2.9), (cta2('The monitor is on.', 'Your shift starts now.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, "Read the monitor. That's your whole job.", 2.6), (T[1] + .15, 'Line one. A hundred and sixty-three patients.', 2.7),
         (T[2] + .12, 'Line two. Four moves. Talk, examine, tests, treat.', 2.6), (T[3] + .2, 'Line three. Five ranks. Intern to E.D. Director.', 2.9),
         (T[4] + .12, 'Line four. Four ways to play. Start with career.', 2.6), (T[5] + .3, 'Bedside Bay. Play free.', 2.9)]


def soundtrack(wav):
    import sound
    cues = [(.12, 'impact')] + [(.4 + i * .3, 'beep') for i in range(4)] + [(1.75, 'ding'), (T[1] - .25, 'whoosh')]
    cues += [(T[1] + .02, 'beep')] + [(T[1] + .3 + i * .12, 'pop') for i in range(8)] + [(T[1] + 1.5, 'ding'), (T[2] - .25, 'whoosh')]
    cues += [(T[2] + .02, 'beep')] + [(T[2] + .3 + i * .24, 'pop') for i in range(4)] + [(T[2] + 1.5 + i * .32, 'tick') for i in range(4)] + [(T[3] - .25, 'whoosh')]
    cues += [(T[3] + .02, 'beep')] + [(T[3] + .4 + i * .44, f'step:{i}') for i in range(5)] + [(T[3] + 2.3, 'cash'), (T[4] - .25, 'whoosh')]
    cues += [(T[4] + .02, 'beep'), (T[4] + .25, 'ding')] + [(T[4] + .75 + i * .28, 'pop') for i in range(3)] + [(T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'tense', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .16)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 0.3), (0, 1.0), (0, 2.7), (1, 0.7), (1, 2.9), (2, 1.0), (2, 2.7), (3, 0.6), (3, 3.1), (4, 0.6), (4, 2.7), (5, 3.0)]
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
