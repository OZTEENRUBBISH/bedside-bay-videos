"""Full Game variant 42 — "Unscramble. ER edition." A word game put to the viewer (in the style of "True or false?",
"Odd one out", "What comes next?" and "Match them up. ER edition." with a new mechanic): three rounds, each a row of
jumbled letter tiles over empty slots with a hint and a timer; then the letters drop into the slots one by one.
Round 1: a move (EXAMINE, one of Talk / Examine / Tests / Treat). Round 2: a rank (REGISTRAR, rank 3 of 5).
Round 3: a mode (CAREER, one of the 4 modes). Dr John Smith hosts. Music: bright. Only facts listed in CLAUDE.md.
Video: python3 fullgame_42_unscramble.py <out.mp4>
Preview: ... preview <sheet.jpg>     One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *

TCOL = [TEAL, '#f5b83d', '#ff7a59', '#b58cff', '#3a8fd6']
# (question, hint, answer, jumbled, line after the reveal, background)
ROUNDS = [('Unscramble the move.', 'HINT: 1 of your 4 moves', 'EXAMINE', 'MIEXANE', 'Talk. Examine. Tests. Treat.', ['#0f5a7a', '#06202e']),
          ('Unscramble the rank.', 'HINT: rank 3 of 5', 'REGISTRAR', 'TRAGRISER', 'Intern. Resident. Registrar.', ['#6b2d7a', '#210c2b']),
          ('Unscramble the mode.', 'HINT: 1 of the 4 modes', 'CAREER', 'RECARE', 'Career. Climb to ED Director.', ['#0b6b4a', '#052a1f'])]
DH, DR, DC = 2.6, 4.4, 3.4
REV = 2.3       # when the letters start dropping in each round
STEP = .13


def mapping(ans, jum):
    """m[j] = slot in the answer for jumbled tile j (first free slot holding that letter)."""
    used = set(); m = []
    for ch in jum:
        k = next(i for i, a in enumerate(ans) if a == ch and i not in used); used.add(k); m.append(k)
    return m


def stage(c, t, cols):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, cols))
    for j in range(14):      # faint letters drifting down
        x = 70 + (j * 211) % 980; y = (j * 190 + t * (40 + (j % 3) * 18)) % 2100 - 100
        c.save(); c.translate(x, y); c.rotate((j * 37) % 50 - 25); text(c, 'BEDSIDEBAYERXQ'[j], 0, 0, 120, '#ffffff', 900, 'c', a=14); c.restore()
    c.drawCircle(540, 880, 620, P('#ffffff', 16, blur=140))


def ltile(c, cx, cy, w, ch, col, rot=0.0, k=1.0, lit=0.0):
    h = w * 1.18
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(k, k)
    rr(c, -w / 2, -h / 2 + 8, w, h, w * .2, P('#000000', 90, blur=14)); rr(c, -w / 2, -h / 2, w, h, w * .2, P('#ffffff'))
    rr(c, -w / 2, h / 2 - w * .16, w, w * .16, w * .08, P(col))
    if lit > 0: rr(c, -w / 2, -h / 2, w, h, w * .2, P(GOLD, 255 * lit, stroke=9))
    text(c, ch, 0, w * .26, w * .78, INK, 900, 'c'); c.restore()


def s_hook(c, t):
    stage(c, t, ['#8a3a12', '#2a1005']); brand_bar(c)
    title2(c, 'Unscramble.', 'ER edition.', 420, size=140, sub_size=104)
    ans, jum = 'DOCTOR', 'TCODRO'; m = mapping(ans, jum); w = 140; x0 = 540 - (len(ans) - 1) * (w + 14) / 2
    ph = eio(((t % 1.3) - .35) / .45)
    for j, ch in enumerate(jum):
        xa, xb = x0 + j * (w + 14), x0 + m[j] * (w + 14)
        ltile(c, lerp(xa, xb, ph), 760 - math.sin(ph * math.pi) * (50 + 30 * (j % 2)), w, ch, TCOL[j % 5], (1 - ph) * ((j * 53) % 22 - 11), 1.0, ph if ph > .98 else 0)
    if t > .8: pill(c, 540, 960, '3 rounds. Beat the timer.', GOLD, INK, 52, pop((t - .8) / .3))
    doctor(c, 540, 1740, .82, 'resident', t, la=150 - math.sin(t * 5) * 14, ra=-150 + math.sin(t * 5) * 14, mood='happy')


def _round(i):
    q, hint, ans, jum, sub, cols = ROUNDS[i]; n = len(ans); m = mapping(ans, jum)
    w = min(132, 1000 / n - 10); gap = w + 10; x0 = 540 - (n - 1) * gap / 2
    YT, YS = 760, 1010      # jumbled row, slots row
    def f(c, t):
        stage(c, t, cols); brand_bar(c)
        pill(c, 540, 356, f'ROUND {i + 1} OF 3', GOLD, INK, 36)
        text(c, q, 540, 490, fit(q, 88), '#ffffff', 900, 'c', shadow=.35)
        pill(c, 540, 590, hint, '#ffffff', INK, 40, pop((t - .3) / .3))
        for s in range(n):      # empty slots
            rr(c, x0 + s * gap - w / 2, YS - w * .59, w, w * 1.18, w * .2, P('#ffffff', 26)); rr(c, x0 + s * gap - w / 2, YS - w * .59, w, w * 1.18, w * .2, P('#ffffff', 120, stroke=4))
        order = sorted(range(n), key=lambda j: m[j])
        for j in range(n):
            k = pop((t - .05 * j) / .3)
            if k <= 0: continue
            g = eio((t - REV - m[j] * STEP) / .32)
            xa, xb = x0 + j * gap, x0 + m[j] * gap
            wob = math.sin(t * 6 + j * 1.7) * 5 * (1 - g)
            ltile(c, lerp(xa, xb, g), lerp(YT + wob, YS, g) - math.sin(g * math.pi) * 40, w, jum[j], TCOL[j % 5], (1 - g) * ((j * 53) % 22 - 11), k, clamp((t - REV - m[j] * STEP - .3) / .1) * clamp((REV + n * STEP + 1.2 - t) / .3, .0, 1))
        if t < REV:
            rr(c, 140, 1150, 800, 22, 11, P('#ffffff', 70)); rr(c, 140, 1150, 800 * clamp(1 - (t - .3) / (REV - .3)), 22, 11, P(GOLD))
        else:
            text(c, sub, 540, 1190, fit(sub, 68, 980), GOLD, 900, 'c', a=255 * ease((t - REV - n * STEP - .2) / .3), shadow=.35)
        done = t > REV + n * STEP + .2
        doctor(c, 540, 1740, .56, ['resident', 'surgeon', 'director'][i], t, la=150 if done else 10, ra=-150 if done else -12, mood='happy' if done else 'ok')
    return f


SC = [(s_hook, DH)] + [(_round(i), DR) for i in range(3)] + [(cta2('163 patients. 5 ranks. 4 modes.', 'No letters missing.'), DC)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(.1, 'Unscramble. E.R. edition.', DH - .3),
         (T[1] + .15, 'One of your four moves.', REV - .3), (T[1] + REV + .15, 'Examine. Got it?', DR - REV - .3),
         (T[2] + .15, 'Nine letters. A rank.', REV - .3), (T[2] + REV + .15, 'Registrar. Rank three.', DR - REV - .3),
         (T[3] + .15, 'Six letters. A mode.', REV - .3), (T[3] + REV + .15, 'Career. The big one.', DR - REV - .3),
         (T[4] + .15, 'Too easy? Bedside Bay. Play free.', DC - .5)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'whoosh'), (.35, 'pop'), (.8, 'pop'), (1.65, 'pop')]
    for i in range(3):
        s = T[1 + i]; n = len(ROUNDS[i][2])
        cues += [(s - .15, 'whoosh'), (s + .1, 'pop')] + [(s + .5 + j * .25, 'tick') for j in range(6)] + [(s + REV - .6, 'riser')]
        cues += [(s + REV + a * STEP + .3, 'pop') for a in range(n)] + [(s + REV + n * STEP + .35, 'cash')]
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
        pts = [(0, 0.0), (0, 1.0), (0, 2.0), (1, 0.2), (1, 1.6), (1, 2.8), (1, 4.2), (2, 1.5), (2, 3.0), (2, 4.2), (3, 1.5), (3, 4.2), (4, 3.0)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 5)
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
