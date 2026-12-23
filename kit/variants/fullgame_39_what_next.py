"""Full Game variant 39 — "What comes next? ER edition." A game put to the viewer (in the style of "True or false?",
"Higher or lower?", "Odd one out" and "Put them in order. ER edition." with a new mechanic): three rounds, each a
numbered chain that ends in a gold question mark, three answer buttons (A, B, C) and a timer; then the right button
turns teal and its answer drops into the gap.
Round 1: the four moves (Talk, Examine, Tests, then Treat). Round 2: the four modes (Career, Quick shift, Case
practice, then First aid). Round 3: the five ranks (Intern, Resident, Registrar, Consultant, then ED Director).
The wrong answers are obvious jokes. Dr John Smith hosts. Music: upbeat. Only facts listed in CLAUDE.md.
Video: python3 fullgame_39_what_next.py <out.mp4>
Preview: ... preview <sheet.jpg>     One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *

# (tag, the chain so far, three answers, index of the right one, line after the reveal, colours)
ROUNDS = [('THE 4 MOVES', ['Talk', 'Examine', 'Tests'], ['Nap', 'Treat', 'Guess'], 1, 'Treat. Move number 4.', ['#0b5f6b', '#052a33']),
          ('THE 4 MODES', ['Career', 'Quick shift', 'Case practice'], ['First aid', 'Golf day', 'Day off'], 0, 'First aid. Mode number 4.', ['#6b3a0b', '#2b1605']),
          ('THE 5 RANKS', ['Intern', 'Resident', 'Registrar', 'Consultant'], ['Retire', 'Captain', 'ED Director'], 2, 'ED Director. The top rank.', ['#4a2d8f', '#170c38'])]
DH, DR, DC = 2.4, 4.6, 3.4
REV = 2.6       # when the answer is shown in each round
Y0 = 548


def stage(c, t, cols):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, cols))
    for j in range(12):      # big faint question marks drifting up
        y = (j * 331 - t * 60) % 2100 - 120; text(c, '?', 60 + (j * 397) % 960, y, 170 + (j % 3) * 60, '#ffffff', 900, 'c', a=14)
    c.drawCircle(540, 900, 620, P('#ffffff', 16, blur=140))


def row(c, y, h, lab, num, kind, k):
    """kind: 'known' | 'gap' (gold, question mark) | 'filled' (the answer, teal frame)."""
    w = 900
    c.save(); c.translate(540, y + h / 2); c.scale(k, k)
    rr(c, -w / 2, -h / 2 + 8, w, h, 30, P('#000000', 90, blur=16)); rr(c, -w / 2, -h / 2, w, h, 30, P(GOLD if kind == 'gap' else '#ffffff'))
    if kind == 'filled': rr(c, -w / 2, -h / 2, w, h, 30, P(TEAL, stroke=10))
    c.drawCircle(-w / 2 + 76, 0, 42, P(TEAL if kind == 'filled' else INK)); text(c, str(num), -w / 2 + 76, 19, 54, '#ffffff', 900, 'c')
    if kind == 'gap': text(c, '?  ?  ?', -w / 2 + 160, 26, 76, INK, 900)
    else:
        s = fit(lab, 66, w - 260); text(c, lab, -w / 2 + 160, s * .36, s, INK, 900)
    if kind == 'filled': check(c, w / 2 - 70, 4, 20, TEAL, 9)
    c.restore()


def option(c, x, y, lab, letter, state, k):
    """state: 0 waiting, 1 right, -1 wrong."""
    w, h = 300, 150; a = 110 if state < 0 else 255
    c.save(); c.translate(x + w / 2, y + h / 2); c.scale(k, k)
    rr(c, -w / 2, -h / 2 + 8, w, h, 30, P('#000000', 90 * a / 255, blur=14)); rr(c, -w / 2, -h / 2, w, h, 30, P(TEAL if state > 0 else '#ffffff', a))
    fg = '#ffffff' if state > 0 else INK
    text(c, letter, 0, -22, 34, GOLD if state > 0 else '#5b7083', 900, 'c', a=a)
    s = fit(lab, 50, w - 36); text(c, lab, 0, 38, s, fg, 900, 'c', a=a)
    c.restore()


def s_hook(c, t):
    stage(c, t, ['#0f3d7a', '#081a38']); brand_bar(c)
    title2(c, 'What comes next?', 'ER edition.', 410, size=124, sub_size=104)
    for j, lab in enumerate(('1', '2', '?')):
        cx = 250 + j * 290; k = pop((t + .2 - j * .08) / .3) * ((1 + .08 * math.sin(t * 8)) if j == 2 else 1)
        c.save(); c.translate(cx, 770); c.scale(k, k)
        rr(c, -115, -105 + 10, 230, 210, 40, P('#000000', 80, blur=16)); rr(c, -115, -105, 230, 210, 40, P(GOLD if j == 2 else '#ffffff'))
        text(c, lab, 0, 56, 160, INK, 900, 'c'); c.restore()
        if j < 2: text(c, '>', cx + 145, 800, 90, '#ffffff', 900, 'c', a=200)
    if t > .7: pill(c, 540, 1000, '3 rounds. Beat the timer.', GOLD, INK, 52, pop((t - .7) / .3))
    doctor(c, 540, 1640, .8, 'resident', t, la=150 - math.sin(t * 5) * 14, ra=-150 + math.sin(t * 5) * 14, mood='happy')


def _round(i):
    tag, chain, opts, right, sub, cols = ROUNDS[i]; n = len(chain) + 1; h = 112; step = h + 20; bot = Y0 + n * step
    def f(c, t):
        stage(c, t, cols); brand_bar(c)
        pill(c, 540, 350, f'ROUND {i + 1} OF 3  ·  {tag}', GOLD, INK, 36)
        text(c, 'What comes next?', 540, 484, 92, '#ffffff', 900, 'c', shadow=.35)
        done = t > REV
        for r in range(n):
            k = pop((t - .12 * r) / .3)
            if k <= 0: continue
            if r < n - 1: row(c, Y0 + r * step, h, chain[r], r + 1, 'known', k)
            elif done: row(c, Y0 + r * step, h, opts[right], r + 1, 'filled', pop((t - REV) / .35))
            else: row(c, Y0 + r * step, h, '', r + 1, 'gap', k * (1 + .025 * math.sin(t * 9)))
        for j in range(3):
            k = pop((t - .7 - j * .1) / .3)
            if k > 0: option(c, 60 + j * 330, bot + 24, opts[j], 'ABC'[j], (1 if j == right else -1) if done else 0, k * (1 + .1 * pop((t - REV) / .3) if done and j == right else 1))
        if not done:
            rr(c, 140, bot + 206, 800, 22, 11, P('#ffffff', 70)); rr(c, 140, bot + 206, 800 * clamp(1 - (t - .6) / (REV - .6)), 22, 11, P(GOLD))
        else:
            text(c, sub, 540, bot + 244, fit(sub, 62, 960), GOLD, 900, 'c', a=255 * ease((t - REV - .2) / .3), shadow=.35)
        doctor(c, 540, min(bot + 610, 1800), .44, 'resident', t, la=150 if done else 10, ra=-150 if done else -12, mood='happy' if done else 'ok')
    return f


SC = [(s_hook, DH)] + [(_round(i), DR) for i in range(3)] + [(cta2('163 patients. 5 ranks. 4 modes.', 'What comes next is up to you.'), DC)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(.1, 'What comes next? E.R. edition.', DH - .3),
         (T[1] + .15, 'Talk. Examine. Tests. Then what?', REV - .3), (T[1] + REV + .1, 'Treat. Move number four.', DR - REV - .25),
         (T[2] + .15, 'Three modes down. Name the fourth.', REV - .3), (T[2] + REV + .1, 'First aid. Four modes.', DR - REV - .25),
         (T[3] + .15, 'Four ranks down. What is the fifth?', REV - .3), (T[3] + REV + .1, 'E.D. Director. The top.', DR - REV - .25),
         (T[4] + .15, 'Your next move? Bedside Bay. Play free.', DC - .5)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'whoosh'), (.7, 'pop')]
    for i in range(3):
        s = T[1 + i]; n = len(ROUNDS[i][1])
        cues += [(s - .15, 'whoosh')] + [(s + .12 * r, 'pop') for r in range(n)] + [(s + .9 + j * .25, 'tick') for j in range(6)] + [(s + REV - .6, 'riser'), (s + REV, 'cash'), (s + REV + .4, f'step:{i + 2}')]
    cues += [(T[4] - .8, 'riser'), (T[4], 'impact')]
    return sound.build(wav, T[5], 'upbeat', drop=T[1], lift=T[3], cta=T[4], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.6), (1, 0.2), (1, 1.6), (1, 2.8), (1, 4.2), (2, 1.5), (2, 3.2), (3, 1.5), (3, 2.9), (3, 4.2), (4, 3.0)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 6)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        import sound; print('voice engine:', sound.LAST_ENGINE, 'overruns:', sound.OVERRUNS, 'length:', T[5])
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
