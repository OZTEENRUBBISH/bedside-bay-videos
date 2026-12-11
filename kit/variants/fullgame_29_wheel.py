"""Full Game variant 29 — "Spin the wheel. What's your shift tonight?" The game as a prize wheel that is already spinning
on the first frame: eight segments, the four ways to play twice over (Career, Quick shift, Case practice, First aid).
It slows, the pointer clicks over the pegs and it stops on Career. Then what Career means: Day 1 as the Intern with 163
patients waiting; a second wheel of the four moves (Talk, Examine, Tests, Treat) that the pointer steps through; the
five ranks as a staircase (Intern to ED Director); the wheel again with all four ways to play; end card.
The wheel is the ad's picture of choosing a mode, not a feature of the game. Only facts from CLAUDE.md. Music: bright.
Video: python3 fullgame_29_wheel.py <out.mp4>     Preview: python3 fullgame_29_wheel.py preview <sheet.jpg>
One frame: python3 fullgame_29_wheel.py frame <scene> <t> <out.jpg>     Voice check: python3 fullgame_29_wheel.py phonemes"""
from common import *
import json

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
CASES = json.load(open(os.path.join(KIT, 'cases.json')))
MOVES = [('talk', 'Talk'), ('examine', 'Examine'), ('tests', 'Tests'), ('treat', 'Treat')]
MODES = [('career', 'Career', GOLD, INK), ('shift', 'Quick shift', '#3a8fd6', '#ffffff'), ('practice', 'Case practice', '#8a63d2', '#ffffff'),
         ('firstaid', 'First aid', '#e5484d', '#ffffff')]
MCOL = ['#17b3a3', '#3a8fd6', '#8a63d2', '#e5484d']
D_SPIN, D_CAR, D_MOV, D_RANK, D_ALL, D_CTA = 3.9, 3.0, 3.6, 3.2, 2.8, 3.2
STOP = 3.0                         # when the wheel stops
TURN = 1530.0                      # degrees it travels before stopping
END = -90 - 22.5 + 7               # final rotation: segment 0 (Career) under the pointer, a little off centre


def ang(t):
    return END - TURN * (1 - clamp(t / STOP)) ** 3


def peg_times():
    """Times at which a peg passes the pointer (for the clicks)."""
    out = []; prev = ang(0); n = 600
    for i in range(1, n + 1):
        t = STOP * i / n; a = ang(t)
        if math.floor((a + 90) / 45) != math.floor((prev + 90) / 45): out.append(t)
        prev = a
    return out


PEGS = peg_times()


def back(c, t, cols=('#0d1f36', '#3a1c5c')):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, list(cols)))
    for i in range(12):                                               # rays turning slowly behind everything
        a = math.radians(i * 30 + t * 14); p = skia.Path(); p.moveTo(540, 1010)
        p.lineTo(540 + math.cos(a) * 1900, 1010 + math.sin(a) * 1900); p.lineTo(540 + math.cos(a + .13) * 1900, 1010 + math.sin(a + .13) * 1900); p.close()
        c.drawPath(p, P('#ffffff', 9))


def wheel(c, cx, cy, R, rot, segs, t, kick=0.0, lit=-1):
    """segs: [(icon, label, colour, text colour)], drawn clockwise from angle rot. kick = pointer flick 0..1."""
    n = len(segs); sw = 360 / n
    c.drawCircle(cx + 8, cy + 22, R + 34, P('#000000', 120, blur=30))
    c.drawCircle(cx, cy, R + 34, P('#16202b')); c.drawCircle(cx, cy, R + 34, P(GOLD, stroke=8))
    c.save(); c.translate(cx, cy); c.rotate(rot)
    rect = skia.Rect.MakeXYWH(-R, -R, 2 * R, 2 * R)
    for i, (ic, lab, col, fg) in enumerate(segs):
        p = skia.Path(); p.moveTo(0, 0); p.arcTo(rect, i * sw, sw, False); p.close(); c.drawPath(p, P(col))
        if lit == i: c.drawPath(p, P('#ffffff', 70 + 50 * math.sin(t * 14)))
        c.drawPath(p, P('#16202b', stroke=6))
        c.save(); c.rotate(i * sw + sw / 2)
        if n == 8:
            text(c, lab, R * .9, R * .045, fit(lab, R * .135, R * .56), fg, 900, 'r')
        else:
            c.save(); c.translate(R * .6, 0); c.rotate(90)
            c.drawCircle(0, -R * .1, R * .17, P('#ffffff', 50)); icon(c, ic, 0, -R * .1, R * .22, fg)
            text(c, lab, 0, R * .2, fit(lab, R * .17, R * .6), fg, 900, 'c'); c.restore()
        c.restore()
    c.restore()
    for i in range(n * 2):                                            # bulbs on the rim, chasing
        a = math.radians(i * 180 / n + rot * 0); on = (i + int(t * 6)) % 2 == 0
        c.drawCircle(cx + math.cos(a) * (R + 17), cy + math.sin(a) * (R + 17), 9, P('#fff4cf' if on else '#8a6a14'))
    c.drawCircle(cx, cy, R * .2, P('#16202b')); c.drawCircle(cx, cy, R * .2, P(GOLD, stroke=7)); logo(c, cx - R * .12, cy - R * .12, R * .24)
    c.save(); c.translate(cx, cy - R - 30); c.rotate(-24 * kick)       # the pointer
    p = skia.Path(); p.moveTo(-40, -46); p.lineTo(40, -46); p.lineTo(0, 62); p.close()
    c.save(); c.translate(4, 8); c.drawPath(p, P('#000000', 110, blur=8)); c.restore()
    c.drawPath(p, P('#ffffff')); c.drawPath(p, P(INK, stroke=7)); c.drawCircle(0, -24, 13, P(case_red))
    c.restore()


case_red = '#e5484d'
SEG8 = MODES * 2


def f_spin(c, t):
    back(c, t); brand_bar(c)
    title2(c, 'Spin the wheel.', "What's your shift tonight?", 372, size=124, sub_size=74, shadow=.4)
    last = max([p for p in PEGS if p <= t], default=-9); kick = clamp(1 - (t - last) / .09) if t < STOP else 0
    stopped = t >= STOP
    wheel(c, 540, 1010, 400, ang(t), SEG8, t, kick, lit=0 if stopped else -1)
    doctor(c, 140, 1610, .4, 'intern', t, la=10, ra=-150 + math.sin(t * 7) * 10 if stopped else -12, mood='happy' if stopped else 'ok')
    if stopped:
        d = t - STOP; k = pop(d / .3)
        for i in range(10):
            a = i * .628 + .3; r = 120 + d * 520; sparkle(c, 540 + math.cos(a) * r, 1010 + math.sin(a) * r, 34, 255 * clamp(1 - d / .8), '#fff4cf')
        c.save(); c.translate(540, 1010); c.scale(k, k); c.rotate(-5)
        rr(c, -330, -110 + 12, 660, 220, 50, P('#000000', 120, blur=20)); rr(c, -330, -110, 660, 220, 50, P(GOLD)); rr(c, -330, -110, 660, 220, 50, P('#ffffff', stroke=8))
        text(c, 'TONIGHT:', 0, -34, 44, INK, 900, 'c'); text(c, 'Career', 0, 72, 118, INK, 900, 'c'); c.restore()
    else:
        pill(c, 640, 1530, 'Where does it stop?', '#ffffff', INK, 42)


def f_career(c, t):
    back(c, t, ('#0d1f36', '#0e4b55')); brand_bar(c)
    title2(c, 'You got Career.', "Day 1. You're the Intern.", 368, a=255 * ease((t + .1) / .3), size=108, sub_size=76)
    c.drawCircle(290, 900, 300, P(TEAL, 46, blur=90))
    doctor(c, 290, 1210, .96, 'intern', t, la=10, ra=-12, mood='ok')
    n = int(round(163 * eio(t / 1.2)))
    k = 1 + .06 * clamp(1 - (t - 1.2) / .2) if t > 1.2 else 1
    c.save(); c.translate(770, 800); c.scale(k, k); text(c, str(n), 0, 0, 250, GOLD, 900, 'c', shadow=.4); c.restore()
    text(c, 'patients', 770, 880, 78, '#ffffff', 900, 'c', shadow=.35); text(c, 'waiting', 770, 960, 78, '#ffffff', 900, 'c', shadow=.35)
    for j in range(6):
        K = CASES[(j * 5 + 2) % len(CASES)]; kk = pop((t - .5 - j * .1) / .25)
        if kk <= 0: continue
        x = 640 + (j % 3) * 130; y = 1050 + (j // 3) * 118 + math.sin(t * 4 + j) * 5
        c.save(); c.translate(x, y); c.scale(kk, kk); face(c, 0, 0, 54, K['skin'], K['hair'], K['style'], 'pain' if j % 2 else 'ok', t + j); c.restore()
    hud(c, 0, 2000, 1, y=1290)


def f_moves(c, t):
    back(c, t, ('#0d1f36', '#143a66')); brand_bar(c)
    title2(c, 'Every patient:', '4 moves.', 356, a=255 * ease((t + .1) / .3), size=92, sub_size=128, top_col='#ffffff', col=GOLD)
    step = min(3, int(max(0, t - .5) / .6)); into = clamp((max(0, t - .5) - step * .6) / .25)
    cur = step - 1 + eio(into) if step > 0 else 0
    segs = [(ic, lab, MCOL[i], '#ffffff') for i, (ic, lab) in enumerate(MOVES)]
    rot = -135 - cur * 90                                             # segment under the pointer = cur
    wheel(c, 540, 1040, 390, rot, segs, t, kick=clamp(1 - into * 3) if step > 0 else 0, lit=step if into >= 1 or step == 0 else -1)
    if t > 2.95:
        k = pop((t - 2.95) / .3)
        c.save(); c.translate(540, 1530); c.scale(k, k); c.rotate(-2)
        rr(c, -400, -50 + 6, 800, 100, 50, P('#000000', 90, blur=12)); rr(c, -400, -50, 800, 100, 50, P(case_red)); text(c, 'Nobody tells you the diagnosis.', 0, 17, 48, '#ffffff', 900, 'c'); c.restore()
    else:
        pill(c, 540, 1530, f'{step + 1}. {MOVES[step][1]}', '#ffffff', INK, 54, pop(into / .6 + .5) if step else 1)


def f_ranks(c, t):
    back(c, t, ('#1a1238', '#5a2a12')); brand_bar(c)
    title2(c, 'Then you climb.', '5 ranks. Intern to ED Director.', 368, a=255 * ease((t + .1) / .3), size=112, sub_size=66)
    for n in range(5):
        x = 124 + n * 208; top = 1330 - n * 124; k = ease((t - .15 - n * .3) / .3)
        if k <= 0: continue
        h = (1500 - top) * k
        rr(c, x - 92, 1500 - h, 184, h + 30, 18, P(GOLD if n == 4 else ['#17b3a3', '#2aa3c4', '#3a8fd6', '#8a63d2'][n]))
        c.drawRect(skia.Rect.MakeXYWH(x - 92, 1500, 184, 40), P('#1a1238', 0))
        if k > .9:
            doctor(c, x, 1500 - h + 4, .5, OUT[n], t + n, la=8, ra=-150 + math.sin(t * 7) * 8 if n == 4 else -8, mood='tired' if n == 0 else 'happy')
            lab = RANKS[n]; s = fit(lab, 30, 172)
            text(c, lab, x, 1500 - h + 56, s, INK if n == 4 else '#ffffff', 900, 'c')
            text(c, str(n + 1), x, 1470, 64, INK if n == 4 else '#ffffff', 900, 'c', a=150)
    if t > 1.75: sparkle(c, 1010, 520 + 0, 30 + 10 * math.sin(t * 9), 255, '#fff4cf'); sparkle(c, 880, 590, 18 + 6 * math.sin(t * 7 + 1), 255, '#fff4cf')
    rr(c, 30, 1522, 1020, 16, 8, P('#ffffff', 60))


def f_all(c, t):
    back(c, t); brand_bar(c)
    title2(c, '4 ways to play.', 'Pick yours tonight.', 368, a=255 * ease((t + .1) / .3), size=118, sub_size=84)
    wheel(c, 540, 900, 300, -112 + t * 50, SEG8, t)
    for i, (ic, lab, col, fg) in enumerate(MODES):
        k = pop((t - .3 - i * .2) / .3)
        if k <= 0: continue
        x = 60 + (i % 2) * 490; y = 1270 + (i // 2) * 136
        c.save(); c.translate(x + 235, y + 58); c.scale(k, k)
        rr(c, -235, -58 + 8, 470, 116, 36, P('#000000', 90, blur=12)); rr(c, -235, -58, 470, 116, 36, P(col))
        c.drawCircle(-172, 0, 40, P('#ffffff', 60)); icon(c, ic, -172, 0, 50, fg); text(c, lab, -116, 18, fit(lab, 50, 320), fg, 900)
        c.restore()


SC = [(f_spin, D_SPIN), (f_career, D_CAR), (f_moves, D_MOV), (f_ranks, D_RANK), (f_all, D_ALL), (cta2('163 patients are waiting.', 'Which shift is yours?'), D_CTA)]
ST = [sum(d for _, d in SC[:i]) for i in range(len(SC))]

VOICE = [(0.1, "Spin the wheel. What's your shift tonight?", 2.7), (STOP + .1, 'Career!', .75),
         (ST[1] + .15, "You're the Intern. One hundred sixty-three patients waiting.", D_CAR - .3),
         (ST[2] + .15, 'Every patient, four moves. Talk. Examine. Tests. Treat.', D_MOV - .3),
         (ST[3] + .15, 'Then climb five ranks, to E.D. Director.', D_RANK - .3), (ST[4] + .15, 'Four ways to play. Pick yours.', D_ALL - .3),
         (ST[5] + .15, 'Bedside Bay. Play free.', D_CTA - .4)]


def soundtrack(wav):
    import sound
    pegs = []; lastp = -1
    for p in PEGS:
        if p - lastp >= .07: pegs.append(p); lastp = p
    cues = [(.02, 'whoosh')] + [(p, 'tick') for p in pegs] + [(STOP - 1.0, 'riser'), (STOP, 'impact'), (STOP + .02, 'cash')]
    cues += [(ST[1], 'whoosh'), (ST[1] + 1.2, 'ding')] + [(ST[1] + .5 + j * .1, 'pop') for j in range(6)]
    cues += [(ST[2], 'whoosh')] + [(ST[2] + .5 + i * .6 + .2, f'step:{i + 1}') for i in range(4)] + [(ST[2] + 2.95, 'beep')]
    cues += [(ST[3], 'whoosh')] + [(ST[3] + .4 + n * .3, f'step:{n}') for n in range(5)] + [(ST[3] + 1.8, 'cash')]
    cues += [(ST[4], 'whoosh')] + [(ST[4] + .3 + i * .2, 'pop') for i in range(4)] + [(ST[5] - .6, 'riser'), (ST[5], 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'bright', drop=ST[1], lift=ST[3], cta=ST[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i: flash(c, t, .14)
        if i == 0 and STOP <= t < STOP + .16: c.drawRect(skia.Rect.MakeWH(W, H), P('#ffffff', 180 * (1 - (t - STOP) / .16)))
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.0), (0, 2.6), (0, 3.2), (0, 3.8), (1, 0.3), (1, 2.6), (2, 0.4), (2, 1.5), (2, 3.1), (3, 1.0), (3, 2.8), (4, 2.5), (5, 3.0)]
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
