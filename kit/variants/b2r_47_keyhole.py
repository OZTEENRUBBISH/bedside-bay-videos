"""Broke to Rich variant 47 — "Guess the rank. You only get the keyhole." The climb as a guessing game put to the
viewer (a new treatment, not a "one thing at every rank" cut and not a "Don't blink" shot): a wooden door fills the
screen and Dr John Smith's life is only visible through its keyhole, sliding past (the rent notice and the noodle
cup; the monitor and the ER bed; the lit windows and the car). Five rank chips with a hopping gold ring and a timer
ask for the guess, then the keyhole opens over the whole scene with the answer and the career card:
round 1 Intern, round 2 Resident, round 3 ED Director. The scenes are the model's own (kit/scenes.py).
Bank amounts after the $2,000 start and the mansion/car are illustrative. Music: tense.
Video: python3 b2r_47_keyhole.py <out.mp4>     Preview: python3 b2r_47_keyhole.py preview <sheet.jpg>
One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *

KX, KY = 540, 900
# scene, rank, bank, keyhole pan from A to B (points of the scene shown behind the keyhole), answer line, guess time, total time
R = [(scenes.poor, 0, 2000, (905, 700), (900, 1120), 'Noodles for dinner. Again.', 3.4, 5.4),
     (lambda c, t: scenes.er(c, t, 'resident'), 1, 12500, (920, 690), (800, 960), 'Real patients now.', 2.6, 4.6),
     (lambda c, t: scenes.rich(c, t, False), 4, 2480000, (300, 760), (330, 1150), 'Yes. That’s his car.', 2.6, 5.0)]
CTA = 3.6
T = [0]
for r in R: T.append(T[-1] + r[7])


def keyhole(s):
    p = skia.Path(); p.addCircle(KX, KY, 190 * s)
    q = skia.Path(); q.moveTo(KX - 80 * s, KY + 110 * s); q.lineTo(KX + 80 * s, KY + 110 * s); q.lineTo(KX + 150 * s, KY + 340 * s); q.lineTo(KX - 150 * s, KY + 340 * s); q.close()
    p.addPath(q); return p


def door(c, s, t):
    kp = keyhole(s)
    c.save(); c.clipPath(kp, skia.ClipOp.kDifference, True)
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W, H, ['#6a4426', '#3a2414']))
    for i in range(9): c.drawLine(60 + i * 130, 0, 40 + i * 130, H, P('#000000', 22, stroke=5, cap=False))
    rr(c, 70, 520, 940, 1130, 30, P('#2c1a0d', 150, stroke=12)); rr(c, 84, 534, 912, 1102, 22, P('#8a5c36', 120, stroke=5))
    c.save(); c.translate(KX, KY); c.scale(s, s)                                    # brass plate around the keyhole
    rr(c, -250, -270 + 12, 500, 700, 120, P('#000000', 110, blur=22)); rr(c, -250, -270, 500, 700, 120, grad(-250, -270, 250, 430, ['#f3d27a', '#b98a2c']))
    rr(c, -232, -252, 464, 664, 104, P('#fff1b8', 130, stroke=5))
    for sy in (-216, 376): c.drawCircle(0, sy, 16, P('#8a6a1f')); c.drawLine(-9, sy, 9, sy, P('#5f4712', stroke=4))
    c.restore(); c.restore()
    c.drawPath(kp, P('#1a0f07', stroke=14 * min(s, 2)))


def ranks(c, y, t, pick=None, k=0.0):
    size = 30; ws = [tw(r, size, 900) + 36 for r in RANKS]; x = (W - sum(ws) - 4 * 10) / 2; hop = int(t * 5) % 5
    for i, r in enumerate(RANKS):
        on = (pick is None and i == hop)
        rr(c, x, y + 5, ws[i], 68, 34, P('#000000', 90, blur=10)); rr(c, x, y, ws[i], 68, 34, P(GOLD if on else '#ffffff'))
        text(c, r, x + ws[i] / 2, y + 45, size, INK, 900, 'c'); x += ws[i] + 10


def rnd(i):
    fn, rank, bank, A, B, line, G, D = R[i]
    def f(c, t):
        if t < G:
            u = eio(t / G); sx, sy = lerp(A[0], B[0], u), lerp(A[1], B[1], u); s = 1.0 + .03 * math.sin(t * 5)
        else:
            u = ease((t - G) / .55); v = ease((t - G) / .22); sx, sy = lerp(B[0], KX, v), lerp(B[1], KY, v); s = 1 + 6.4 * u * u * u
        c.drawRect(skia.Rect.MakeWH(W, H), P('#0b0f14')); c.save(); c.translate(KX - sx, KY - sy); fn(c, t); c.restore()
        if s < 7.3:
            c.save(); c.clipPath(keyhole(s), True); c.drawCircle(KX, KY + 60, 420 * s, P('#000000', 70 * clamp(1 - (s - 1)), stroke=120, blur=60)); c.restore()   # shade inside the hole
            door(c, s, t)
        if t < G:
            title2(c, 'Guess the rank.', 'You only get the keyhole.' if i == 0 else ('Round 2. Harder.' if i == 1 else 'Last one.'), 372, size=124, sub_size=80)
            pill(c, 540, 1368, f'ROUND {i + 1} OF 3', '#ffffff', INK, 36)
            ranks(c, 1430, t)
            rr(c, 140, 1540, 800, 22, 11, P('#ffffff', 70)); rr(c, 140, 1540, 800 * clamp(1 - t / (G - .1)), 22, 11, P(GOLD))
        else:
            tt = t - G; flash(c, tt, .3)
            a = 255 * ease(tt / .3)
            dark = fn is not R[1][0]
            title2(c, RANKS[rank] + '.', line, 372, a=a, size=140, sub_size=76, top_col=GOLD if dark else TEAL_D, col='#ffffff' if dark else INK, shadow=.45 if dark else 0)
            k = pop((tt - .25) / .4)
            if k > 0:
                c.save(); c.translate(490, 1375); c.scale(k, k); c.translate(-490, -1375)
                hud(c, rank, lerp(bank * .6, bank, eio((tt - .3) / 1.0)) if rank else bank, rank + 1, bump=abs(math.sin(tt * 9)) * .5 if tt < 1.4 else 0); c.restore()
            if rank == 4:
                for j in range(8):
                    ang = j * math.pi / 4 + tt; sparkle(c, 540 + math.cos(ang) * (300 + 80 * tt), 760 + math.sin(ang) * (300 + 80 * tt), 26, 255 * clamp(1.6 - tt), GOLD)
        brand_bar(c)
    return f


SC = [(rnd(i), R[i][7]) for i in range(3)] + [(cta2('Start behind door number one.', 'Climb to ED Director.'), CTA)]
G = [T[i] + R[i][6] for i in range(3)]

VOICE = [(.15, 'Guess the rank. You only get the keyhole.', R[0][6] - .3), (G[0] + .15, 'Intern. Noodles again.', R[0][7] - R[0][6] - .3),
         (T[1] + .15, 'Round two. Harder.', R[1][6] - .3), (G[1] + .15, 'Resident. Real patients now.', R[1][7] - R[1][6] - .2),
         (T[2] + .15, 'Last one.', R[2][6] - .3), (G[2] + .15, "E.D. Director. Yes, that's his car.", R[2][7] - R[2][6] - .2),
         (T[3] + .15, 'Start as the intern. Bedside Bay. Play free.', CTA - .4)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'pop')]
    for i in range(3):
        cues += [(T[i] + .5 + j * .4, 'tick') for j in range(int((R[i][6] - .9) / .4))] + [(G[i] - .8, 'riser'), (G[i], 'impact'), (G[i] + .3, f'step:{R[i][1]}'), (G[i] + .75, 'cash')]
        if i: cues += [(T[i] - .15, 'whoosh')]
    cues += [(T[3] - .3, 'whoosh'), (T[3], 'ding')]
    return sound.build(wav, T[3] + CTA, 'tense', drop=G[0], lift=T[2], cta=T[3], cues=cues, voice=VOICE)


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.7), (0, 3.3), (0, 3.6), (0, 5.2), (1, 0.1), (1, 2.5), (1, 2.8), (1, 4.4), (2, 0.2), (2, 2.5), (2, 4.8)]
        contact_sheet([frame(SC[i][0], t) for i, t in pts], sys.argv[2], 6)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(SC[int(sys.argv[2])][0], float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        import sound; print('voice engine:', sound.LAST_ENGINE, 'overruns:', sound.OVERRUNS, 'length:', T[3] + CTA)
        render_video(SC, out, wav); os.remove(wav)
