"""Full Game variant 40 — "Match them up. ER edition." A game put to the viewer (in the style of "True or false?",
"Odd one out", "Put them in order" and "What comes next? ER edition." with a new mechanic): three rounds, each two
columns of tiles with a timer; then coloured lines draw from every tile on the left to its match on the right.
Round 1: the four move icons to their names (Talk, Examine, Tests, Treat). Round 2: three numbers to what they count
(163 patients, 5 ranks, 4 modes). Round 3: three rungs of the ladder to their ranks (1st Intern, 3rd Registrar,
5th ED Director). Dr John Smith hosts. Music: upbeat. Only facts listed in CLAUDE.md.
Video: python3 fullgame_40_match.py <out.mp4>
Preview: ... preview <sheet.jpg>     One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *

LINE = [TEAL, '#f5b83d', '#ff7a59', '#b58cff']
MOVE_COL = [TEAL, '#3a8fd6', '#8a63d2', '#e5484d']
# (question, left tiles, right tiles as shown top to bottom, match[i] = row on the right for left row i, line after the reveal, colours)
ROUNDS = [('Match the icon to the move.', ['icon:talk', 'icon:examine', 'icon:tests', 'icon:treat'], ['Treat', 'Talk', 'Tests', 'Examine'], [1, 3, 2, 0],
           'Talk. Examine. Tests. Treat.', ['#0b4f8a', '#081a3a']),
          ('Match the number.', ['163', '5', '4'], ['ranks', 'modes', 'patients'], [2, 0, 1], '163 patients. 5 ranks. 4 modes.', ['#7a2d6b', '#260c2b']),
          ('Match the rank.', ['1st', '3rd', '5th'], ['Registrar', 'ED Director', 'Intern'], [2, 0, 1], 'Intern to ED Director.', ['#0b6b5a', '#05332a'])]
DH, DR, DC = 2.6, 4.6, 3.4
REV = 2.4       # when the lines start drawing in each round
Y0 = 580


def stage(c, t, cols):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, cols))
    for j in range(8):      # dots drifting upwards
        for i in range(5):
            c.drawCircle(110 + i * 215 + (j % 2) * 107, (j * 260 - t * 60) % 2080 - 80, 10, P('#ffffff', 14))
    c.drawCircle(540, 900, 620, P('#ffffff', 16, blur=140))


def ltile(c, cx, cy, w, h, lab, k, col, lit, mi=0, big=True):
    c.save(); c.translate(cx, cy); c.scale(k, k)
    rr(c, -w / 2, -h / 2 + 8, w, h, 34, P('#000000', 90, blur=16)); rr(c, -w / 2, -h / 2, w, h, 34, P('#ffffff'))
    if lit > 0: rr(c, -w / 2, -h / 2, w, h, 34, P(col, 255 * lit, stroke=11))
    if lab.startswith('icon:'):
        c.drawCircle(0, 0, h * .36, P(MOVE_COL[mi])); icon(c, lab[5:], 0, 0, h * .44, '#ffffff')
    else:
        s = fit(lab, 92 if big else 66, w - 50); text(c, lab, 0, s * .36, s, INK, 900, 'c')
    c.restore()


def s_hook(c, t):
    stage(c, t, ['#8f3a1f', '#2b0f08']); brand_bar(c)
    title2(c, 'Match them up.', 'ER edition.', 410, size=132, sub_size=104)
    ys = [700, 840, 980]; m = [[1, 2, 0], [2, 0, 1], [0, 1, 2]][int(t / .8) % 3]; ph = clamp((t % .8) / .45)
    for i in range(3):
        x0, y0, x1, y1 = 300, ys[i], 780, ys[m[i]]
        c.drawLine(x0, y0, lerp(x0, x1, eio(ph)), lerp(y0, y1, eio(ph)), P(LINE[i], stroke=14))
    for i in range(3):
        for x in (300, 780):
            c.drawCircle(x, ys[i], 46, P('#000000', 70, blur=10)); c.drawCircle(x, ys[i], 42, P('#ffffff')); c.drawCircle(x, ys[i], 20, P(LINE[i] if x == 300 else INK))
    if t > .8: pill(c, 540, 1120, '3 rounds. Beat the timer.', GOLD, INK, 52, pop((t - .8) / .3))
    doctor(c, 540, 1720, .78, 'resident', t, la=150 - math.sin(t * 5) * 14, ra=-150 + math.sin(t * 5) * 14, mood='happy')


def _round(i):
    q, left, right, match, sub, cols = ROUNDS[i]; n = len(left); h = 150 if n > 3 else 180; step = h + 26; bot = Y0 + n * step
    LX, LW, RX, RW = 220, 300, 720, 500
    def f(c, t):
        stage(c, t, cols); brand_bar(c)
        pill(c, 540, 356, f'ROUND {i + 1} OF 3', GOLD, INK, 36)
        text(c, q, 540, 490, fit(q, 88), '#ffffff', 900, 'c', shadow=.35)
        cy = lambda r: Y0 + r * step + h / 2
        lit_r = [0.0] * n
        for a in range(n):      # lines under the tiles' edges, from the left tile to its match
            m = eio((t - REV - a * .3) / .3)
            if m > 0:
                x0, y0, x1, y1 = LX + LW / 2, cy(a), RX - RW / 2, cy(match[a])
                c.drawLine(x0, y0, lerp(x0, x1, m), lerp(y0, y1, m), P('#000000', 70, stroke=22, blur=8))
                c.drawLine(x0, y0, lerp(x0, x1, m), lerp(y0, y1, m), P(LINE[a], stroke=16))
            lit_r[match[a]] = clamp((t - REV - a * .3 - .25) / .15)
        for a in range(n):
            k = pop((t - .06 * a) / .3)
            if k > 0: ltile(c, LX, cy(a), LW, h, left[a], k, LINE[a], clamp((t - REV - a * .3) / .15), a)
            k = pop((t - .15 - .06 * a) / .3); src = match.index(a)
            if k > 0: ltile(c, RX, cy(a), RW, h, right[a], k, LINE[src], lit_r[a], big=False)
            if t < REV and t > .4:      # open sockets waiting for a line
                c.drawCircle(LX + LW / 2, cy(a), 16, P(GOLD)); c.drawCircle(RX - RW / 2, cy(a), 16, P(GOLD))
        if t < REV:
            rr(c, 140, bot + 10, 800, 22, 11, P('#ffffff', 70)); rr(c, 140, bot + 10, 800 * clamp(1 - (t - .3) / (REV - .3)), 22, 11, P(GOLD))
        else:
            text(c, sub, 540, bot + 60, fit(sub, 64, 960), GOLD, 900, 'c', a=255 * ease((t - REV - n * .3) / .3), shadow=.35)
        done = t > REV + n * .3
        doctor(c, 540, bot + 400, .46, 'resident', t, la=150 if done else 10, ra=-150 if done else -12, mood='happy' if done else 'ok')
    return f


SC = [(s_hook, DH)] + [(_round(i), DR) for i in range(3)] + [(cta2('163 patients. 5 ranks. 4 modes.', 'Meet your match: the ER.'), DC)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(.1, 'Match them up. E.R. edition.', DH - .3),
         (T[1] + .15, 'Four icons. Four moves.', REV - .3), (T[1] + REV + .1, 'Talk. Examine. Tests. Treat.', DR - REV - .25),
         (T[2] + .15, 'Three numbers. Counting what?', REV - .3), (T[2] + REV + .1, 'Yes. That many patients.', DR - REV - .25),
         (T[3] + .15, 'Three ranks. Which is which?', REV - .3), (T[3] + REV + .1, 'Intern, up to E.D. Director.', DR - REV - .25),
         (T[4] + .15, 'All matched? Bedside Bay. Play free.', DC - .5)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'whoosh'), (.8, 'pop')]
    for i in range(3):
        s = T[1 + i]; n = len(ROUNDS[i][1])
        cues += [(s - .15, 'whoosh'), (s + .1, 'pop')] + [(s + .5 + j * .25, 'tick') for j in range(7)] + [(s + REV - .5, 'riser')]
        cues += [(s + REV + a * .3, 'whoosh') for a in range(n)] + [(s + REV + a * .3 + .28, f'step:{min(a, 4)}') for a in range(n)] + [(s + REV + n * .3 + .15, 'cash')]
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
        pts = [(0, 0.0), (0, 1.6), (1, 0.2), (1, 1.6), (1, 2.9), (1, 4.3), (2, 1.5), (2, 2.9), (2, 4.3), (3, 1.5), (3, 4.3), (4, 3.0)]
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
