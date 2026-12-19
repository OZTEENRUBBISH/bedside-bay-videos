"""Full Game variant 34 — "Higher or lower? ER edition." A game put to the viewer (in the style of "True or false? ER
edition.", 645 views): three rounds, each shows a wrong number for a fact about the game on a big dial with HIGHER and
LOWER buttons pulsing and a short timer; then the right button lights up and the dial rolls to the real number.
Round 1: patients in the game, 100? Higher: 163. Round 2: ranks to climb, 7? Lower: 5 (Intern to ED Director).
Round 3: moves per patient, 3? Higher: 4 (Talk, Examine, Tests, Treat). Dr John Smith hosts. Music: bright.
Only facts listed in CLAUDE.md. Video: python3 fullgame_34_higher_lower.py <out.mp4>
Preview: ... preview <sheet.jpg>     One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *

GREEN, RED = '#2fbf71', '#e5484d'
ROUNDS = [('Patients in the game:', 100, 163, 'All 163 are waiting.', ['#3b2a8f', '#120c38']),
          ('Ranks to climb:', 7, 5, 'Intern to ED Director.', ['#0b5a6b', '#052a33']),
          ('Moves per patient:', 3, 4, 'Talk. Examine. Tests. Treat.', ['#6b2a55', '#200a1b'])]
DH, DR, DC = 2.9, 4.3, 3.6
REV = 2.45       # when the answer lands in each round


def stage(c, t, cols):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, cols))
    for j in range(16):      # show lights turning behind everything
        a = j * math.pi / 8 + t * .2; p = skia.Path(); p.moveTo(540, 860); p.lineTo(540 + math.cos(a) * 2400, 860 + math.sin(a) * 2400); p.lineTo(540 + math.cos(a + .1) * 2400, 860 + math.sin(a + .1) * 2400); p.close()
        c.drawPath(p, P('#ffffff', 12))
    for j in range(9): c.drawCircle(60 + j * 120, 286, 12, P(GOLD if int(t * 5 + j) % 2 else '#ffffff', 220))


def arrow(c, up, s, col):
    p = skia.Path(); d = -1 if up else 1
    p.moveTo(0, d * s); p.lineTo(s * .9, 0); p.lineTo(s * .36, 0); p.lineTo(s * .36, -d * s * .8); p.lineTo(-s * .36, -d * s * .8); p.lineTo(-s * .36, 0); p.lineTo(-s * .9, 0); p.close(); c.drawPath(p, P(col))


def button(c, cx, cy, up, k, state):
    """state: 0 waiting, 1 the answer, -1 not the answer."""
    col = GREEN if up else RED; a = 90 if state < 0 else 255
    c.save(); c.translate(cx, cy); c.scale(k, k)
    if state > 0: c.drawCircle(0, 0, 240, P(GOLD, 110, blur=50))
    rr(c, -220, -120 + 12, 440, 240, 50, P('#000000', 90 * a / 255, blur=18)); rr(c, -220, -120, 440, 240, 50, P(col, a))
    if state > 0: rr(c, -220, -120, 440, 240, 50, P('#ffffff', stroke=12))
    c.save(); c.translate(-120, 0); arrow(c, up, 64, C('#ffffff', a)); c.restore()
    text(c, 'HIGHER' if up else 'LOWER', 60, 24, 62, '#ffffff', 900, 'c', a=a); c.restore()


def s_hook(c, t):
    stage(c, t, ['#27408f', '#0c1638']); brand_bar(c)
    title2(c, 'Higher or lower?', 'ER edition.', 400, size=120, sub_size=100)
    for up, x in ((True, 300), (False, 780)):
        dy = math.sin(t * 5 + (0 if up else math.pi)) * 30
        c.save(); c.translate(x, 780 + dy); c.drawCircle(0, 0, 150, P('#000000', 70, blur=20)); c.drawCircle(0, 0, 140, P(GREEN if up else RED)); arrow(c, up, 84, '#ffffff'); c.restore()
    doctor(c, 540, 1590, .8, 'resident', t, la=150 - math.sin(t * 5) * 14, ra=-150 + math.sin(t * 5) * 14, mood='happy')
    if t > .9: pill(c, 540, 1010, '3 rounds with Dr John Smith.', GOLD, INK, 50, pop((t - .9) / .3))


def _round(i):
    lab, guess, real, sub, cols = ROUNDS[i]; up = real > guess
    def f(c, t):
        stage(c, t, cols); brand_bar(c)
        pill(c, 540, 356, f'ROUND {i + 1} OF 3', GOLD, INK, 36)
        text(c, lab, 540, 478, fit(lab, 84), '#ffffff', 900, 'c', shadow=.35)
        done = t >= REV; k = pop((t - REV) / .35) if done else pop(t / .4)
        c.save(); c.translate(540, 800); c.scale(k, k)
        c.drawCircle(0, 12, 256, P('#000000', 80, blur=24)); c.drawCircle(0, 0, 250, P('#ffffff')); c.drawCircle(0, 0, 250, P(GOLD if done else '#c9d2e3', stroke=18))
        n = str(real if done else guess); text(c, n, 0, 90 if len(n) < 3 else 76, 300 if len(n) < 3 else 220, TEAL_D if done else INK, 900, 'c')
        if not done: text(c, '?', 190, -110, 120, GOLD, 900, 'c')
        c.restore()
        if not done:      # the timer
            rr(c, 140, 1090, 800, 22, 11, P('#ffffff', 70)); rr(c, 140, 1090, 800 * clamp(1 - (t - .3) / (REV - .3)), 22, 11, P(GOLD))
        else:
            text(c, sub, 540, 1120, fit(sub, 60, 960), '#ffffff', 900, 'c', a=255 * ease((t - REV - .15) / .3), shadow=.35)
        w = 1 + .05 * math.sin(t * 9)
        button(c, 290, 1300, True, (1.12 if up else .94) if done else w, (1 if up else -1) if done else 0)
        button(c, 790, 1300, False, (.94 if up else 1.12) if done else 2 - w, (-1 if up else 1) if done else 0)
        doctor(c, 150, 1010, .4, 'resident', t, la=10, ra=-150 if done else -12, mood='happy' if done else 'ok')
        if done:
            for j in range(8):
                a = j * math.pi / 4 + t
                if abs(math.sin(a)) < .62: sparkle(c, 540 + math.cos(a) * 330, 800 + math.sin(a) * 330, 30 * abs(math.sin(t * 4 + j)), 255, '#fff6d8')
    return f


SC = [(s_hook, DH)] + [(_round(i), DR) for i in range(3)] + [(cta2('163 patients. 5 ranks. 4 moves.', 'Got all three? Now run it.'), DC)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(.1, 'Higher or lower? E.R. edition.', DH - .3),
         (T[1] + .15, 'Patients in the game. One hundred?', REV - .3), (T[1] + REV + .05, 'Higher. One hundred and sixty-three.', DR - REV - .2),
         (T[2] + .15, 'Ranks to climb. Seven?', REV - .3), (T[2] + REV + .05, 'Lower. Five.', DR - REV - .2),
         (T[3] + .15, 'Moves per patient. Three?', REV - .3), (T[3] + REV + .05, 'Higher. Four.', DR - REV - .2),
         (T[4] + .15, 'Got all three? Bedside Bay. Play free.', DC - .5)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'whoosh'), (.9, 'pop')]
    for i in range(3):
        s = T[1 + i]; cues += [(s - .15, 'whoosh'), (s + .1, 'pop')] + [(s + .5 + j * .4, 'tick') for j in range(5)] + [(s + REV - .5, 'riser'), (s + REV, 'impact'), (s + REV + .1, f'step:{i + 2}'), (s + REV + .5, 'ding')]
    cues += [(T[4] - .8, 'riser'), (T[4], 'impact')]
    return sound.build(wav, T[5], 'bright', drop=T[1], lift=T[3], cta=T[4], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
        if 0 < i < 4: flash(c, t - REV, .16) if t >= REV else None
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.4), (1, 0.3), (1, 2.0), (1, 2.6), (1, 4.0), (2, 1.5), (2, 3.6), (3, 1.5), (3, 3.6), (4, 1.0), (4, 3.2)]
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
