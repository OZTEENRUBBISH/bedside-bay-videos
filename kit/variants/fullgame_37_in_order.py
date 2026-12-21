"""Full Game variant 37 — "Put them in order. ER edition." A game put to the viewer (in the style of "True or false?",
"Higher or lower?" and "Odd one out. ER edition." with a new mechanic): three rounds, each a shuffled stack of rows
with question marks while a timer drains; then the rows slide into the right order, turn teal and get numbered.
Round 1: the four moves (Talk, Examine, Tests, Treat). Round 2: the five ranks (Intern, Resident, Registrar,
Consultant, ED Director). Round 3: three numbers, smallest first (4 modes, 5 ranks, 163 patients).
Dr John Smith hosts. Music: bright. Only facts listed in CLAUDE.md.
Video: python3 fullgame_37_in_order.py <out.mp4>
Preview: ... preview <sheet.jpg>     One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *

# (question, rows in the right order, the shuffled order shown first (indexes into the right order), line after the reveal, colours)
ROUNDS = [('Put the 4 moves in order.', ['Talk', 'Examine', 'Tests', 'Treat'], [3, 0, 2, 1], 'Talk first. Treat last.', ['#0b6b5a', '#05332a']),
          ('Put the 5 ranks in order.', ['Intern', 'Resident', 'Registrar', 'Consultant', 'ED Director'], [3, 0, 4, 2, 1], 'Intern up to ED Director.', ['#1f4a8f', '#0c1638']),
          ('Smallest number first.', ['4 modes', '5 ranks', '163 patients'], [2, 0, 1], 'Yes. 163 patients.', ['#7a2d6b', '#260c2b'])]
DH, DR, DC = 2.6, 4.6, 3.4
REV = 2.5       # when the rows start sliding into place in each round
Y0 = 560


def stage(c, t, cols):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, cols))
    for j in range(9):      # diagonal stripes drifting sideways
        x = (j * 220 + t * 50) % 1980 - 450; c.drawLine(x, 0, x + 520, H, P('#ffffff', 9, stroke=70, cap=False))
    c.drawCircle(540, 900, 620, P('#ffffff', 16, blur=140))


def row(c, y, h, lab, num, done, k, wob=0.0):
    w = 900
    c.save(); c.translate(540, y + h / 2); c.rotate(wob); c.scale(k, k)
    rr(c, -w / 2, -h / 2 + 8, w, h, 34, P('#000000', 90, blur=16)); rr(c, -w / 2, -h / 2, w, h, 34, P('#ffffff'))
    if done > 0: rr(c, -w / 2, -h / 2, w, h, 34, P(TEAL, 255 * done, stroke=10))
    c.drawCircle(-w / 2 + 84, 0, 50, P(TEAL if done > .5 else INK))
    text(c, str(num) if done > .5 else '?', -w / 2 + 84, 22, 62, '#ffffff', 900, 'c')
    s = fit(lab, 72, w - 240); text(c, lab, -w / 2 + 170, s * .36, s, INK, 900)
    if done > .5: check(c, w / 2 - 70, 4, 20, TEAL, 9)
    else:
        for j in range(3): rr(c, w / 2 - 96, -20 + j * 16, 50, 7, 3, P('#c4cdd6'))      # drag handle
    c.restore()


def s_hook(c, t):
    stage(c, t, ['#8f5a1f', '#2b1a08']); brand_bar(c)
    title2(c, 'Put them in order.', 'ER edition.', 410, size=124, sub_size=104)
    for j, n in enumerate((3, 1, 2)):      # three numbered blocks that keep swapping places
        ph = eio((t * 1.1) % 1); a = [0, 1, 2]; sw = int(t * 1.1) % 2
        if sw == 0: x = {0: lerp(0, 1, ph), 1: lerp(1, 0, ph), 2: 2}[j]
        else: x = {0: 1, 1: lerp(0, 2, ph), 2: lerp(2, 0, ph)}[j] if int(t * 1.1) % 4 == 1 else {0: lerp(1, 0, ph), 1: lerp(0, 1, ph), 2: 2}[j]
        cx = 250 + x * 290; cy = 770 - math.sin(ph * math.pi) * (40 if j != 2 or sw else 0)
        rr(c, cx - 115, cy - 105 + 10, 230, 210, 40, P('#000000', 80, blur=16)); rr(c, cx - 115, cy - 105, 230, 210, 40, P('#ffffff'))
        text(c, str(n), cx, cy + 56, 160, INK, 900, 'c')
    if t > .8: pill(c, 540, 1000, '3 rounds. Beat the timer.', GOLD, INK, 52, pop((t - .8) / .3))
    doctor(c, 540, 1640, .8, 'resident', t, la=150 - math.sin(t * 5) * 14, ra=-150 + math.sin(t * 5) * 14, mood='happy')


def _round(i):
    q, labs, shuf, sub, cols = ROUNDS[i]; n = len(labs); h = 150 if n > 3 else 172; step = h + 24; bot = Y0 + n * step
    def f(c, t):
        stage(c, t, cols); brand_bar(c)
        pill(c, 540, 356, f'ROUND {i + 1} OF 3', GOLD, INK, 36)
        text(c, q, 540, 486, fit(q, 88), '#ffffff', 900, 'c', shadow=.35)
        for pos, r in sorted(enumerate(shuf), key=lambda pr: -pr[1]):      # r = the row's right place; pos = where it starts
            k = pop((t - .07 * pos) / .3)
            if k <= 0: continue
            m = eio((t - REV - r * .12) / .45); y = lerp(Y0 + pos * step, Y0 + r * step, m)
            wob = math.sin(t * 9 + pos * 2) * 1.6 if t < REV and t > .5 else 0
            row(c, y, h, labs[r], r + 1, clamp((t - REV - r * .12 - .3) / .2), k, wob)
        if t < REV:
            rr(c, 140, bot + 14, 800, 22, 11, P('#ffffff', 70)); rr(c, 140, bot + 14, 800 * clamp(1 - (t - .3) / (REV - .3)), 22, 11, P(GOLD))
        else:
            text(c, sub, 540, bot + 62, fit(sub, 66, 960), GOLD, 900, 'c', a=255 * ease((t - REV - .5) / .3), shadow=.35)
        done = t > REV + .6
        doctor(c, 540, bot + 400, .46, 'resident', t, la=150 if done else 10, ra=-150 if done else -12, mood='happy' if done else 'ok')
    return f


SC = [(s_hook, DH)] + [(_round(i), DR) for i in range(3)] + [(cta2('163 patients. 5 ranks. 4 modes.', 'Start at number one: Intern.'), DC)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(.1, 'Put them in order. E.R. edition.', DH - .3),
         (T[1] + .15, 'Four moves. Which comes first?', REV - .3), (T[1] + REV + .1, 'Talk first. Treat last.', DR - REV - .25),
         (T[2] + .15, 'Five ranks. Bottom to top.', REV - .3), (T[2] + REV + .1, 'Intern, up to E.D. Director.', DR - REV - .25),
         (T[3] + .15, 'Three numbers. Smallest first.', REV - .3), (T[3] + REV + .1, 'Yes. That many patients.', DR - REV - .25),
         (T[4] + .15, 'Three for three? Bedside Bay. Play free.', DC - .5)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'whoosh'), (.8, 'pop')]
    for i in range(3):
        s = T[1 + i]; n = len(ROUNDS[i][1])
        cues += [(s - .15, 'whoosh'), (s + .1, 'pop')] + [(s + .5 + j * .25, 'tick') for j in range(7)] + [(s + REV - .5, 'riser'), (s + REV, 'whoosh')]
        cues += [(s + REV + .3 + r * .12, f'step:{min(r, 4)}') for r in range(n)] + [(s + REV + .9, 'ding')]
    cues += [(T[4] - .8, 'riser'), (T[4], 'impact')]
    return sound.build(wav, T[5], 'bright', drop=T[1], lift=T[3], cta=T[4], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.6), (1, 0.2), (1, 1.6), (1, 2.75), (1, 4.2), (2, 1.5), (2, 2.8), (2, 4.2), (3, 1.5), (3, 4.2), (4, 3.0)]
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
