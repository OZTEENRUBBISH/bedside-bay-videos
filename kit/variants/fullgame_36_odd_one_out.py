"""Full Game variant 36 — "Odd one out. ER edition." A game put to the viewer (in the style of "True or false? ER
edition." and "Higher or lower? ER edition."): three rounds, each a board of tiles where one is a fake and a gold
frame runs over them while a timer drains; then the fake is stamped out in red and the real ones turn teal.
Round 1: which is NOT a move? Talk, Examine, Panic, Tests, Treat. Round 2: which is NOT a rank? Intern, Resident,
Registrar, Wizard, Consultant, ED Director. Round 3: which is NOT a mode? Career, Quick shift, Case practice, Nap time,
First aid. Dr John Smith hosts. Music: upbeat. Only facts listed in CLAUDE.md (the fakes are shown as fakes).
Video: python3 fullgame_36_odd_one_out.py <out.mp4>
Preview: ... preview <sheet.jpg>     One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *

RED = '#e5484d'
ROUNDS = [('Which is NOT a move?', ['Talk', 'Examine', 'Panic', 'Tests', 'Treat'], 2, '4 real moves per patient.', ['#0b5a6b', '#052a33']),
          ('Which is NOT a rank?', ['Intern', 'Resident', 'Registrar', 'Wizard', 'Consultant', 'ED Director'], 3, '5 real ranks to climb.', ['#4a2a8f', '#170c38']),
          ('Which is NOT a mode?', ['Career', 'Quick shift', 'Case practice', 'Nap time', 'First aid'], 3, '4 real ways to play.', ['#8f3a2a', '#2b0f0a'])]
DH, DR, DC = 2.7, 4.5, 3.6
REV = 2.5       # when the fake is stamped out in each round


def stage(c, t, cols):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, cols))
    for j in range(7):      # soft dots drifting up
        for i in range(5):
            y = (i * 420 + j * 130 - t * 60) % 2100 - 90; c.drawCircle(80 + j * 160 + (40 if i % 2 else 0), y, 26 + (i + j) % 3 * 10, P('#ffffff', 12))
    c.drawCircle(540, 900, 620, P('#ffffff', 16, blur=140))


def spot(n, j):
    """Top-left of tile j on a board of n (two columns, the last one centred when n is odd)."""
    x = 305 if (n % 2 and j == n - 1) else 60 + (j % 2) * 490
    return x, 560 + (j // 2) * 220


def tile(c, x, y, lab, state, t, hot=False):
    """state: 0 waiting, 1 real, -1 the fake."""
    w, h = 470, 196
    c.save(); c.translate(x + w / 2, y + h / 2)
    if state < 0: c.rotate(math.sin(t * 40) * 5 * clamp(1 - (t - REV) / .5)); k = pop((t - REV) / .3) * .08 + 1; c.scale(k, k)
    rr(c, -w / 2, -h / 2 + 10, w, h, 40, P('#000000', 90, blur=18))
    rr(c, -w / 2, -h / 2, w, h, 40, P(RED if state < 0 else '#ffffff'))
    if state > 0: rr(c, -w / 2, -h / 2, w, h, 40, P(TEAL, stroke=10))
    if hot: rr(c, -w / 2, -h / 2, w, h, 40, P(GOLD, stroke=14))
    s = fit(lab, 68, w - 70)
    text(c, lab, 0, s * .36, s, '#ffffff' if state < 0 else INK, 900, 'c')
    if state < 0:
        c.drawLine(-tw(lab, s, 900) / 2 - 14, 0, tw(lab, s, 900) / 2 + 14, 0, P('#ffffff', stroke=10))
        c.save(); c.translate(0, 74); c.rotate(-4); rr(c, -150, -26, 300, 52, 12, P('#ffffff')); text(c, 'NOT IN THE GAME', 0, 11, 30, RED, 900, 'c'); c.restore()
    if state > 0:
        c.drawCircle(w / 2 - 44, -h / 2 + 44, 28, P(TEAL)); check(c, w / 2 - 44, -h / 2 + 46, 13, '#ffffff', 6)
    c.restore()


def s_hook(c, t):
    stage(c, t, ['#1f4a8f', '#0c1638']); brand_bar(c)
    title2(c, 'Odd one out.', 'ER edition.', 410, size=130, sub_size=104)
    for j in range(4):
        dy = math.sin(t * 5 + j * 1.3) * 22; fake = j == 2
        c.save(); c.translate(165 + j * 250, 760 + dy); c.rotate(8 if fake else 0)
        rr(c, -105, -95 + 10, 210, 190, 36, P('#000000', 80, blur=16)); rr(c, -105, -95, 210, 190, 36, P(RED if fake else '#ffffff'))
        if fake: text(c, '?', 0, 50, 140, '#ffffff', 900, 'c')
        else: c.drawCircle(0, 0, 50, P(TEAL)); check(c, 0, 4, 24, '#ffffff', 10)
        c.restore()
    if t > .8: pill(c, 540, 1000, '3 rounds. One fake in each.', GOLD, INK, 52, pop((t - .8) / .3))
    doctor(c, 540, 1640, .8, 'resident', t, la=150 - math.sin(t * 5) * 14, ra=-150 + math.sin(t * 5) * 14, mood='happy')


def _round(i):
    q, labs, odd, sub, cols = ROUNDS[i]; n = len(labs); bot = 560 + ((n + 1) // 2) * 220
    def f(c, t):
        stage(c, t, cols); brand_bar(c)
        pill(c, 540, 356, f'ROUND {i + 1} OF 3', GOLD, INK, 36)
        text(c, q, 540, 486, fit(q, 88), '#ffffff', 900, 'c', shadow=.35)
        done = t >= REV; hot = int(t * 5) % n if not done and t > .5 else -1
        for j, lab in enumerate(labs):
            k = pop((t - .06 * j) / .3)
            if k <= 0: continue
            x, y = spot(n, j); c.save(); c.translate(x + 235, y + 98); c.scale(k, k); c.translate(-x - 235, -y - 98)
            tile(c, x, y, lab, (-1 if j == odd else 1) if done else 0, t, hot == j); c.restore()
        if not done:
            rr(c, 140, bot + 20, 800, 22, 11, P('#ffffff', 70)); rr(c, 140, bot + 20, 800 * clamp(1 - (t - .3) / (REV - .3)), 22, 11, P(GOLD))
        else:
            text(c, sub, 540, bot + 60, fit(sub, 64, 960), GOLD, 900, 'c', a=255 * ease((t - REV - .15) / .3), shadow=.35)
        doctor(c, 540, bot + 400, .46, 'resident', t, la=150 if done else 10, ra=-150 if done else -12, mood='happy' if done else 'ok')
    return f


SC = [(s_hook, DH)] + [(_round(i), DR) for i in range(3)] + [(cta2('163 patients. 5 ranks. 4 modes.', 'No fakes. Come run it.'), DC)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(.1, 'Odd one out. E.R. edition.', DH - .3),
         (T[1] + .15, 'Which one is not a move?', REV - .3), (T[1] + REV + .05, 'Panic. Only four moves.', DR - REV - .2),
         (T[2] + .15, 'Which one is not a rank?', REV - .3), (T[2] + REV + .05, 'Wizard. Only five ranks.', DR - REV - .2),
         (T[3] + .15, 'Which one is not a mode?', REV - .3), (T[3] + REV + .05, 'Nap time. Sadly.', DR - REV - .2),
         (T[4] + .15, 'Three for three? Bedside Bay. Play free.', DC - .5)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'whoosh'), (.8, 'pop')]
    for i in range(3):
        s = T[1 + i]; cues += [(s - .15, 'whoosh'), (s + .1, 'pop')] + [(s + .5 + j * .2, 'tick') for j in range(9)] + [(s + REV - .5, 'riser'), (s + REV, 'impact'), (s + REV + .25, f'step:{i + 2}'), (s + REV + .7, 'ding')]
    cues += [(T[4] - .8, 'riser'), (T[4], 'impact')]
    return sound.build(wav, T[5], 'upbeat', drop=T[1], lift=T[3], cta=T[4], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
        if 0 < i < 4 and t >= REV: flash(c, t - REV, .16)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.6), (1, 0.2), (1, 1.6), (1, 2.6), (1, 4.2), (2, 1.5), (2, 3.6), (3, 1.5), (3, 3.6), (4, 1.0), (4, 3.2)]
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
