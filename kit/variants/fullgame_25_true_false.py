"""Full Game variant 25 — "True or false? ER edition." A four-question quiz put to the viewer, with something moving the
whole time: each statement sits on a card while a fuse bar under it burns down and the TRUE / FALSE buttons pulse, then a
stamp slams on and the real answer pops in. 1: "This ER has 163 patients." TRUE (faces, +158 more). 2: "Someone tells
you the diagnosis." FALSE (the 4 moves: Talk, Examine, Tests, Treat). 3: "You start as an Intern." TRUE (5 ranks, Intern
to ED Director). 4: "There's only one way to play." FALSE (4 ways, start in Career). Only facts from CLAUDE.md.
Music: bright.
Video: python3 fullgame_25_true_false.py <out.mp4>     Preview: python3 fullgame_25_true_false.py preview <sheet.jpg>
One frame: python3 fullgame_25_true_false.py frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
import json

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
CASES = json.load(open(os.path.join(KIT, 'cases.json')))
MOVES = [('talk', 'Talk'), ('examine', 'Examine'), ('tests', 'Tests'), ('treat', 'Treat')]
MODES = [('career', 'Career'), ('shift', 'Quick shift'), ('practice', 'Case practice'), ('firstaid', 'First aid')]
RED = '#e5484d'
D_HOOK, D_CTA = 2.4, 3.0
# (line 1, line 2, answer, reveal time, scene length, tint, spoken statement, spoken verdict)
QS = [('This ER has', '163 patients.', True, 2.45, 3.5, TEAL, 'This E R has one hundred sixty-three patients.', 'True.'),
      ('Someone tells you', 'the diagnosis.', False, 2.15, 3.7, '#8a5cf6', 'Someone tells you the diagnosis.', 'False. You work it out.'),
      ('You start', 'as an Intern.', True, 1.75, 3.7, '#3a8fd6', 'You start as an Intern.', 'True. Five ranks to climb.'),
      ('There’s only', 'one way to play.', False, 1.95, 3.4, '#f08c2e', "There's only one way to play.", 'False. There are four.')]


def back(c, t, tint=TEAL):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, ['#0a1a2c', '#0d3540']))
    c.drawCircle(540, 700, 560, P(tint, 34, blur=150))
    for i in range(9):  # slow drifting question marks, so the frame is never still
        x = (i * 263 + 90) % W; y = (i * 397 + 300 - t * (30 + i * 6)) % H
        text(c, '?', x, y, 90 + (i % 3) * 40, '#ffffff', 900, 'c', a=13)


def stamp(c, cx, cy, ok, k):
    if k <= 0: return
    col = TEAL_D if ok else RED; lab = 'TRUE' if ok else 'FALSE'
    s = lerp(2.4, 1, ease(k)); a = 255 * clamp(k * 3); w = tw(lab, 124, 900) + 90
    c.save(); c.translate(cx, cy); c.rotate(-8); c.scale(s, s)
    rr(c, -w / 2, -92 + 12, w, 184, 28, P('#000000', a * .4, blur=18))
    rr(c, -w / 2, -92, w, 184, 28, P('#ffffff', a)); rr(c, -w / 2 + 10, -82, w - 20, 164, 20, P(col, a, stroke=12))
    text(c, lab, 0, 46, 124, col, 900, 'c', a=a); c.restore()


def buttons(c, t, ans=None, k=0.0):
    """The two answer buttons, bottom left. ans = None while the question is open, else the right answer."""
    for j, (lab, col) in enumerate((('TRUE', TEAL), ('FALSE', RED))):
        cx, cy = 230 + j * 370, 1410; right = ans is not None and ans == (j == 0)
        if ans is None: s = 1 + .05 * math.sin(t * 9 + j * math.pi); a = 255
        else: s = (1 + .1 * pop(k)) if right else .92; a = 255 if right else 70
        c.save(); c.translate(cx, cy); c.scale(s, s)
        rr(c, -170, -66 + 10, 340, 132, 40, P('#000000', 90 * a / 255, blur=18)); rr(c, -170, -66, 340, 132, 40, P(col, a))
        if right: rr(c, -170, -66, 340, 132, 40, P('#ffffff', stroke=9))
        text(c, lab, 0, 28, 78, '#ffffff', 900, 'c', a=a); c.restore()
        if right and k > .3:
            c.drawCircle(cx + 150, cy - 60, 34, P('#ffffff')); check(c, cx + 150, cy - 58, 15, col, 8)


def a_patients(c, k):
    for i in range(5):
        kk = pop(k * 2.4 - i * .22)
        if kk <= 0: continue
        K = CASES[(i * 5 + 2) % len(CASES)]
        c.save(); c.translate(140 + i * 146, 1090); c.scale(kk, kk); c.drawCircle(0, 8, 68, P('#000000', 80, blur=12))
        face(c, 0, 0, 64, K['skin'], K['hair'], K['style'], 'pain' if i % 2 else 'ok', i * 1.3); c.restore()
    pill(c, 890, 1090, '+158', GOLD, INK, 56, pop(k * 2.4 - 1.1))


def a_moves(c, k):
    for i, (ic, lab) in enumerate(MOVES):
        kk = pop(k * 2.4 - i * .22)
        if kk <= 0: continue
        c.save(); c.translate(60 + i * 244 + 114, 1092); c.scale(kk, kk)
        rr(c, -114, -96 + 8, 228, 192, 34, P('#000000', 90, blur=16)); rr(c, -114, -96, 228, 192, 34, P('#ffffff'))
        c.drawCircle(0, -24, 50, P(TEAL)); icon(c, ic, 0, -24, 62, '#ffffff'); text(c, lab, 0, 70, 40, INK, 900, 'c')
        c.drawCircle(-78, -62, 22, P(INK)); text(c, str(i + 1), -78, -51, 28, '#ffffff', 900, 'c'); c.restore()


def a_ranks(c, k):
    for i, rk in enumerate(RANKS):
        kk = ease(k * 2.4 - i * .2)
        if kk <= 0: continue
        x = 60 + i * 194; hgt = (92 + i * 26) * kk; col = GOLD if i == 4 else (TEAL if i == 0 else '#1f8f86')
        rr(c, x, 1196 - hgt, 182, hgt, 16, P(col))
        if kk > .9:
            text(c, str(i + 1), x + 91, 1196 - hgt + 44, 40, INK if i in (0, 4) else '#ffffff', 900, 'c')
            text(c, rk, x + 91, 1180, fit(rk, 28, 166), INK if i in (0, 4) else '#ffffff', 900, 'c')
    if k > .25: pill(c, 151, 1060, 'YOU START HERE', '#ffffff', INK, 22, pop((k - .25) * 3))


def a_modes(c, k):
    for i, (ic, lab) in enumerate(MODES):
        kk = pop(k * 2.4 - i * .22)
        if kk <= 0: continue
        first = i == 0
        c.save(); c.translate(60 + (i % 2) * 490 + 235, 1040 + (i // 2) * 108); c.scale(kk, kk)
        rr(c, -235, -46 + 8, 470, 92, 30, P('#000000', 90, blur=14)); rr(c, -235, -46, 470, 92, 30, P(GOLD if first else '#ffffff'))
        c.drawCircle(-184, 0, 34, P(INK if first else TEAL)); icon(c, ic, -184, 0, 42, GOLD if first else '#ffffff')
        text(c, lab, -134, 16, 44, INK, 900); c.restore()


ANS = [(a_patients, '163 patients. All waiting.'), (a_moves, 'You work it out. 4 moves.'),
       (a_ranks, '5 ranks. Intern to ED Director.'), (a_modes, '4 ways to play. Start in Career.')]


def f_hook(c, t):
    back(c, t); brand_bar(c)
    k = pop((t + .2) / .45)
    for j, (lab, col, x, y, rot) in enumerate((('TRUE', TEAL, 330, 440, -6), ('FALSE', RED, 730, 640, 5))):
        wob = math.sin(t * 7 + j * 2) * 2.5
        c.save(); c.translate(x, y); c.rotate(rot + wob); c.scale(k, k); w = tw(lab, 150, 900) + 90
        rr(c, -w / 2, -106 + 12, w, 212, 50, P('#000000', 100, blur=22)); rr(c, -w / 2, -106, w, 212, 50, P(col)); text(c, lab, 0, 54, 150, '#ffffff', 900, 'c'); c.restore()
    text(c, 'or', 250, 680, 120, '#ffffff', 900, 'c', shadow=.4)
    a = 255 * ease((t + .1) / .4)
    text(c, 'ER edition.', 540, 862, 112, GOLD, 900, 'c', a=a, shadow=.4)
    text(c, '4 questions about Day 1.', 540, 936, 54, '#bfe9e4', 800, 'c', a=a)
    c.drawCircle(540, 1300, 250, P(TEAL, 46, blur=80))
    doctor(c, 540, 1560, .72, 'intern', t, la=150 - math.sin(t * 6) * 10 if t > .9 else 12, ra=-150 + math.sin(t * 6) * 10 if t > .9 else -12, mood='ok')
    pill(c, 540, 1610, 'Dr John Smith', '#ffffff', INK, 34)
    if t > 1.5: pill(c, 540, 1024, 'Think fast.', GOLD, INK, 52, pop((t - 1.5) / .3))


def question(i):
    l1, l2, ans, REV, D, tint, _, _ = QS[i]; afn, ahead = ANS[i]
    def f(c, t):
        back(c, t, tint); brand_bar(c)
        text(c, 'True or false?', 540, 360, 64, GOLD, 900, 'c', shadow=.4)
        for j in range(4):  # which question we are on
            rr(c, 372 + j * 88, 392, 72, 14, 7, P(GOLD if j <= i else '#ffffff', 255 if j <= i else 60))
        k = pop(t / .35); open_ = t < REV; kr = (t - REV) / .3
        shake = math.sin(t * 60) * 7 * clamp(1 - (t - REV) / .25) if t >= REV else 0
        c.save(); c.translate(540 + shake, 640); c.scale(k, k); c.translate(-540, -640)
        rr(c, 60, 452 + 14, 960, 380, 50, P('#000000', 100, blur=26)); rr(c, 60, 452, 960, 380, 50, P('#ffffff'))
        if not open_: rr(c, 60, 452, 960, 380, 50, P(TEAL if ans else RED, stroke=12))
        text(c, l1, 540, 566, fit(l1, 96, 880), INK, 900, 'c'); text(c, l2, 540, 672, fit(l2, 96, 880), INK, 900, 'c')
        if open_:   # the fuse: burns down until the answer
            fr = 1 - t / REV; col = RED if fr < .34 else (GOLD if fr < .67 else TEAL)
            rr(c, 120, 760, 840, 30, 15, P('#dfe7ee')); rr(c, 120, 760, max(30, 840 * fr), 30, 15, P(col))
            c.drawCircle(120 + max(30, 840 * fr) - 6, 775, 22 + 5 * math.sin(t * 30), P('#ffd774', 230)); c.drawCircle(120 + max(30, 840 * fr) - 6, 775, 10, P('#ffffff'))
        c.restore()
        stamp(c, 780, 790, ans, kr)
        if not open_:
            ka = clamp((t - REV - .12) / 1.0)
            text(c, ahead, 540, 972, fit(ahead, 60, 960), '#ffffff', 900, 'c', a=255 * ease(ka * 4), shadow=.4)
            afn(c, ka)
        buttons(c, t, None if open_ else ans, clamp(kr))
        doctor(c, 912, 1566, .52, OUT[i], t + i, la=10, ra=(-12 if open_ else -150 + math.sin(t * 7) * 12), mood='ok' if open_ else 'happy')
        if open_:
            n = max(1, math.ceil(REV - t)); fr2 = (REV - t) % 1
            text(c, str(n), 440, 1190, 300 * (1 + .25 * fr2), '#ffffff', 900, 'c', a=40 + 90 * fr2)
            for j in range(3):
                p = .5 + .5 * math.sin(t * 6 - j * 1.1); text(c, '?', 866 + j * 44, 1230 - j * 16 - p * 10, 50 + j * 8, GOLD, 900, 'c', a=255 * (.4 + .6 * p))
    return f


SC = [(f_hook, D_HOOK)] + [(question(i), QS[i][4]) for i in range(4)] + [(cta2('Free to play? True.', 'Your first shift is waiting.'), D_CTA)]
ST = [sum(d for _, d in SC[:i]) for i in range(len(SC))]   # scene start times

VOICE = [(0.1, 'True or false? E R edition.', 2.2)]
for i, q in enumerate(QS):
    VOICE += [(ST[i + 1] + .12, q[6], q[3] - .2), (ST[i + 1] + q[3] + .02, q[7], q[4] - q[3] - .12)]
VOICE += [(ST[5] + .2, 'Bedside Bay. Play free.', D_CTA - .5)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'pop'), (.3, 'pop'), (1.5, 'ding')]
    for i, q in enumerate(QS):
        s = ST[i + 1]; n = int(q[3] / .25)
        cues += [(s, 'whoosh')] + [(s + .3 + j * .25, 'tick') for j in range(n - 1)]
        cues += [(s + q[3], 'impact'), (s + q[3] + .05, 'ding' if q[2] else 'beep')] + [(s + q[3] + .3 + j * .1, 'pop') for j in range(4)]
    cues += [(ST[5] - .6, 'riser'), (ST[5], 'cash')]
    return sound.build(wav, sum(d for _, d in SC), 'bright', drop=ST[1], lift=ST[3], cta=ST[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if 0 < i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.0), (0, 2.2), (1, 0.4), (1, 2.3), (1, 3.4), (2, 1.0), (2, 2.3), (2, 3.6), (3, 1.0), (3, 2.0), (3, 3.6), (4, 1.0), (4, 2.1), (4, 3.3), (5, 0.5), (5, 2.8)]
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
