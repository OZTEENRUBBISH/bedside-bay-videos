"""Full Game variant 32 — "2 truths. 1 lie. ER edition." A game put to the viewer with something moving the whole time:
three numbered statement cards deal in one by one while a spotlight ring keeps hopping between them and three answer
buttons pulse ("Spot the lie. Comment 1, 2 or 3."). 1: "163 patients are waiting." 2: "You start as the ED Director."
3: "Nobody tells you the diagnosis." Then the reveal: card 2 shakes and is stamped LIE (cards 1 and 3 get TRUE): you
start as the Intern. Then Dr John Smith climbs a five-step staircase, Intern to ED Director, changing outfit on every
step; then the two truths (a counter running to 163 over patient faces, the 4 moves); end card. Only facts from
CLAUDE.md. Music: upbeat.
Video: python3 fullgame_32_two_truths.py <out.mp4>     Preview: python3 fullgame_32_two_truths.py preview <sheet.jpg>
One frame: python3 fullgame_32_two_truths.py frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
import json

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
CASES = json.load(open(os.path.join(KIT, 'cases.json')))
MOVES = [('talk', 'Talk'), ('examine', 'Examine'), ('tests', 'Tests'), ('treat', 'Treat')]
RED = '#e5484d'
D0, D1, D2, D3, D4 = 7.6, 3.4, 3.3, 2.8, 2.7
CARDS = [('163 patients', 'are waiting.', True), ('You start as', 'the ED Director.', False), ('Nobody tells you', 'the diagnosis.', True)]
IN = [1.3, 3.2, 5.1]                    # when each card deals in
CY = [640, 900, 1160]                   # card centres


def back(c, t, tint=TEAL):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, ['#0a1a2c', '#0d3540']))
    c.drawCircle(540, 800, 600, P(tint, 34, blur=150))
    for i in range(10):                 # slow confetti drift, so the frame is never still
        x = (i * 263 + 90 + math.sin(t + i) * 30) % W; y = (i * 397 + 300 + t * (36 + i * 7)) % H
        c.save(); c.translate(x, y); c.rotate(t * 40 + i * 50); rr(c, -14, -6, 28, 12, 4, P((GOLD, TEAL, '#ffffff', RED)[i % 4], 46)); c.restore()


def stmt(c, i, k=1.0, state=None, t=0.0, strike=0.0):
    """Statement card i. state: None open | True | False."""
    l1, l2, _ = CARDS[i]; cy = CY[i]
    sh = math.sin(t * 55) * 9 * clamp(1 - t / .4) if state is False else 0
    c.save(); c.translate(540 + sh + (1 - ease(k)) * (1100 if i % 2 == 0 else -1100), cy); c.translate(-540, -cy)
    rr(c, 60, cy - 108 + 12, 960, 216, 44, P('#000000', 100, blur=22)); rr(c, 60, cy - 108, 960, 216, 44, P('#ffffff'))
    if state is not None: rr(c, 60, cy - 108, 960, 216, 44, P(TEAL if state else RED, stroke=11))
    c.drawCircle(160, cy, 64, P(GOLD if state is None else (TEAL if state else RED))); text(c, str(i + 1), 160, cy + 30, 84, INK if state is None else '#ffffff', 900, 'c')
    text(c, l1, 256, cy - 14, fit(l1, 66, 560), INK, 900); w2 = text(c, l2, 256, cy + 62, fit(l2, 66, 560), INK, 900)
    if strike > 0: c.drawLine(250, cy + 42, 250 + (w2 + 12) * clamp(strike), cy + 38, P(RED, stroke=10))
    c.restore()


def tag(c, cx, cy, ok, k):
    if k <= 0: return
    col = TEAL_D if ok else RED; lab = 'TRUE' if ok else 'LIE'; size = 56 if ok else 92
    s = lerp(2.4, 1, ease(k)); a = 255 * clamp(k * 3); w = tw(lab, size, 900) + 56; h = size + 44
    c.save(); c.translate(cx, cy); c.rotate(-8 if ok else 7); c.scale(s, s)
    rr(c, -w / 2, -h / 2 + 8, w, h, 20, P('#000000', a * .35, blur=14)); rr(c, -w / 2, -h / 2, w, h, 20, P('#ffffff', a)); rr(c, -w / 2 + 7, -h / 2 + 7, w - 14, h - 14, 14, P(col, a, stroke=8))
    text(c, lab, 0, size * .36, size, col, 900, 'c', a=a); c.restore()


def f_deal(c, t):
    back(c, t); brand_bar(c)
    title2(c, '2 truths. 1 lie.', 'Spot the lie. Comment 1, 2 or 3.', 356, size=116, sub_size=62, shadow=.45)
    n = sum(1 for x in IN if t >= x)
    for i in range(3):
        if t >= IN[i]: stmt(c, i, (t - IN[i]) / .35)
        else:                           # the empty slot, already there on frame 0
            cy = CY[i]; rr(c, 60, cy - 108, 960, 216, 44, P('#ffffff', 26)); rr(c, 60, cy - 108, 960, 216, 44, P('#ffffff', 90, stroke=5))
            c.drawCircle(160, cy, 64, P(GOLD, 200)); text(c, str(i + 1), 160, cy + 30, 84, INK, 900, 'c')
            p = .5 + .5 * math.sin(t * 7 - i); text(c, '?', 600, cy + 44, 130, '#ffffff', 900, 'c', a=70 + 120 * p)
    if n:                               # spotlight hopping between the cards on the table
        j = int(t / .42) % n; cy = CY[j]; rr(c, 48, cy - 120, 984, 240, 52, P(GOLD, 230, stroke=10))
    for j in range(3):                  # answer buttons
        s = 1 + .08 * math.sin(t * 8 - j * 2.1)
        c.save(); c.translate(170 + j * 200, 1450); c.scale(s, s)
        c.drawCircle(4, 8, 76, P('#000000', 90, blur=12)); c.drawCircle(0, 0, 76, P(TEAL)); c.drawCircle(0, 0, 76, P('#ffffff', stroke=7)); text(c, str(j + 1), 0, 34, 96, '#ffffff', 900, 'c'); c.restore()
    doctor(c, 900, 1640, .5, 'intern', t, la=10, ra=-150 + math.sin(t * 6) * 12, mood='ok')


def f_reveal(c, t):
    back(c, t, RED); brand_bar(c)
    title2(c, 'The lie? Number 2.', 'You start as the Intern.', 356, size=104, sub_size=80, shadow=.45)
    for i in range(3):
        st = CARDS[i][2]
        stmt(c, i, 1, st, t, strike=(t - .5) / .3 if not st else 0)
    tag(c, 896, CY[1] - 4, False, (t - .12) / .3)
    tag(c, 900, CY[0] - 96, True, (t - .9) / .3); tag(c, 900, CY[2] - 96, True, (t - 1.15) / .3)
    if t > 1.5: pill(c, 400, 1424, 'Day 1: Intern.', GOLD, INK, 68, pop((t - 1.5) / .3))
    doctor(c, 900, 1640, .5, 'intern', t, la=150, ra=-150, mood='tired')


def f_climb(c, t):
    back(c, t, GOLD); brand_bar(c)
    title2(c, '5 ranks to climb.', 'Intern to ED Director.', 356, size=108, sub_size=80, shadow=.45)
    HOP = .56; pos = clamp((t - .3) / HOP, 0, 4); i0 = int(pos); fr = pos - i0; base = 1560
    def top(i): return base - (150 + i * 150)
    for i in range(5):
        x = 60 + i * 194; col = GOLD if i == 4 else ('#17b3a3', '#149c8f', '#11857b', '#0e6f68')[i]
        rr(c, x, top(i), 182, base - top(i) + 20, 16, P(col)); rr(c, x, top(i), 182, 20, 10, P('#ffffff', 70))
        on = pos >= i - .05
        text(c, str(i + 1), x + 91, top(i) + 84, 60, INK if i == 4 else '#ffffff', 900, 'c', a=255 if on else 120)
        text(c, RANKS[i], x + 91, top(i) + 128, fit(RANKS[i], 30, 166), INK if i == 4 else '#ffffff', 900, 'c', a=255 if on else 120)
    c.drawRect(skia.Rect.MakeXYWH(0, base, W, H - base), P('#0a1a2c'))
    i1 = min(4, i0 + 1); e = eio(fr)
    x = lerp(151 + i0 * 194, 151 + i1 * 194, e); y = lerp(top(i0), top(i1), e) - math.sin(fr * math.pi) * 90
    idx = i1 if fr > .5 else i0
    doctor(c, x, y, .4, OUT[idx], t, la=(150 if pos >= 4 else 20), ra=(-150 if pos >= 4 else -20), mood='happy' if idx else 'ok')
    if pos >= 4:
        k = pop((t - .3 - 4 * HOP) / .3); sparkle(c, 780, top(4) - 330, 30 * k, 255, '#fff4cf'); sparkle(c, 1010, top(4) - 250, 22 * k, 255, '#fff4cf')
        pill(c, 440, 700, 'Career mode. Start at step 1.', '#ffffff', INK, 44, k)


def f_truths(c, t):
    back(c, t); brand_bar(c)
    title2(c, 'The other two? True.', '163 patients. 4 moves each.', 356, size=96, sub_size=76, shadow=.45)
    n = int(lerp(0, 163, ease(t / 1.2)))
    text(c, str(n), 540, 760, 300, GOLD, 900, 'c', shadow=.5); text(c, 'patients waiting', 540, 836, 60, '#ffffff', 900, 'c', shadow=.4)
    for i in range(6):
        kk = pop((t - .15 - i * .1) / .3)
        if kk <= 0: continue
        K = CASES[(i * 7 + 3) % len(CASES)]
        c.save(); c.translate(125 + i * 166, 980); c.scale(kk, kk); c.drawCircle(0, 8, 74, P('#000000', 80, blur=12))
        face(c, 0, 0, 70, K['skin'], K['hair'], K['style'], 'pain' if i % 2 else 'ok', t + i * 1.3); c.restore()
    for i, (ic, lab) in enumerate(MOVES):
        kk = pop((t - 1.0 - i * .16) / .3)
        if kk <= 0: continue
        c.save(); c.translate(60 + i * 244 + 114, 1240); c.scale(kk, kk)
        rr(c, -114, -100 + 8, 228, 200, 34, P('#000000', 90, blur=16)); rr(c, -114, -100, 228, 200, 34, P('#ffffff'))
        c.drawCircle(0, -26, 52, P(TEAL)); icon(c, ic, 0, -26, 64, '#ffffff'); text(c, lab, 0, 72, 40, INK, 900, 'c')
        c.drawCircle(-78, -66, 22, P(INK)); text(c, str(i + 1), -78, -55, 28, '#ffffff', 900, 'c'); c.restore()
    if t > 1.7: pill(c, 540, 1440, 'Nobody tells you the diagnosis.', GOLD, INK, 50, pop((t - 1.7) / .3))


SC = [(f_deal, D0), (f_reveal, D1), (f_climb, D2), (f_truths, D3), (cta2('No lie: it’s free to play.', 'Day 1 starts now.'), D4)]
ST = [sum(d for _, d in SC[:i]) for i in range(len(SC))]

VOICE = [(.1, 'Two truths, one lie.', 1.15), (IN[0] + .05, 'One. A hundred sixty-three patients.', 1.6), (IN[1] + .05, 'Two. You start as E D Director.', 1.6),
         (IN[2] + .05, 'Three. Nobody tells you the diagnosis.', 1.9),
         (ST[1] + .15, 'Two is the lie. You start as the Intern.', D1 - .4), (ST[2] + .2, 'Five ranks to climb.', D2 - .6),
         (ST[3] + .15, 'The other two are true.', D3 - .4), (ST[4] + .2, 'Bedside Bay. Play free.', D4 - .4)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'pop')] + [(x, 'whoosh') for x in IN] + [(x + .3, 'pop') for x in IN] + [(.42 * j, 'tick') for j in range(4, 18)]
    cues += [(ST[1] - .7, 'riser'), (ST[1] + .12, 'impact'), (ST[1] + .14, 'beep'), (ST[1] + .9, 'ding'), (ST[1] + 1.15, 'ding'), (ST[1] + 1.5, 'pop'), (ST[2], 'whoosh')]
    cues += [(ST[2] + .3 + .56 * (j + 1), f'step:{j + 1}') for j in range(4)] + [(ST[2] + .3 + 4 * .56, 'cash'), (ST[3], 'whoosh')]
    cues += [(ST[3] + .1 + j * .12, 'tick') for j in range(9)] + [(ST[3] + 1.0 + j * .16, 'pop') for j in range(4)] + [(ST[4] - .6, 'riser'), (ST[4], 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=IN[0], lift=ST[2], cta=ST[4], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if 0 < i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.6), (0, 3.4), (0, 5.2), (0, 6.6), (1, 0.3), (1, 1.2), (1, 3.2), (2, 0.5), (2, 1.7), (2, 3.3), (3, 0.6), (3, 2.8), (4, 2.6)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 7)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        import sound; print('ENGINE', sound.LAST_ENGINE, 'OVERRUNS', sound.OVERRUNS)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
