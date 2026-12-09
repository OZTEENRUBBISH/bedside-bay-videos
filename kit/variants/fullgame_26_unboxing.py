"""Full Game variant 26 — "Unboxing an entire ER." The whole game as a parcel addressed to Dr John Smith: the taped box
shakes on the table while he waits behind it, the tape peels off, and then one thing after another flies out of the
open box: the 163 patients (real faces from cases.json while a counter runs up), the four moves, the five ranks as a
staircase of badges, and the four ways to play as tickets with Career in gold; then the end card.
Only facts listed in CLAUDE.md. Music: bright.
Video: python3 fullgame_26_unboxing.py <out.mp4>      Preview: python3 fullgame_26_unboxing.py preview <sheet.jpg>
One frame: python3 fullgame_26_unboxing.py frame <scene> <t> <out.jpg>      Voice check: python3 fullgame_26_unboxing.py phonemes"""
from common import *
import json
from case import RED

CASES = json.load(open(os.path.join(KIT, 'cases.json')))
MOVES = [('talk', 'Talk', TEAL), ('examine', 'Examine', '#3a8fd6'), ('tests', 'Tests', '#8a63d2'), ('treat', 'Treat', RED)]
MODES = [('career', 'Career', GOLD), ('shift', 'Quick shift', TEAL), ('practice', 'Case practice', '#3a8fd6'), ('firstaid', 'First aid', RED)]
BOX, BOX_L, BOX_D, IN = '#c98f52', '#dfa868', '#a8733c', '#5e3d1c'
X0, X1, YT, YB, LIP = 240, 840, 1120, 1480, 90          # front face of the box; the opening sits LIP above it
MX, MY = 540, YT - LIP / 2                              # where things come out


def room(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, ['#0b2238', '#0e4b55']))
    c.drawCircle(540, 760, 560, P(TEAL, 30, blur=140))
    c.drawRect(skia.Rect.MakeXYWH(0, 1440, W, H - 1440), grad(0, 1440, 0, H, ['#9a6a3c', '#6e4826']))
    c.drawRect(skia.Rect.MakeXYWH(0, 1440, W, 14), P('#b98350'))
    for i in range(6): c.drawLine(0, 1500 + i * 80, W, 1510 + i * 80, P('#000000', 18, stroke=3, cap=False))


def poly(c, pts, p):
    pa = skia.Path(); pa.moveTo(*pts[0])
    for q in pts[1:]: pa.lineTo(*q)
    pa.close(); c.drawPath(pa, p)


def box_back(c, opened, glow=1.0):
    """Everything behind the things that fly out: shadow, back flap, the dark inside."""
    c.drawOval(skia.Rect.MakeXYWH(X0 - 60, YB - 40, X1 - X0 + 120, 90), P('#000000', 90, blur=22))
    if opened:
        poly(c, [(X0 + 60, YT - LIP), (X1 - 60, YT - LIP), (X1 - 30, YT - LIP - 120), (X0 + 30, YT - LIP - 120)], P(BOX_L))
        poly(c, [(X0, YT), (X1, YT), (X1 - 60, YT - LIP), (X0 + 60, YT - LIP)], P(IN))
        c.drawOval(skia.Rect.MakeXYWH(X0 + 40, YT - LIP - 60, X1 - X0 - 80, 200), P('#ffe9a8', 150 * glow, blur=50))


def box_front(c, opened, t, tape=1.0):
    """Front face, label and flaps, drawn over whatever is still inside."""
    rr(c, X0, YT, X1 - X0, YB - YT, 10, P(BOX)); rr(c, X0, YT, X1 - X0, 26, 6, P(BOX_D, 120))
    c.drawRect(skia.Rect.MakeXYWH(X0, YB - 30, X1 - X0, 30), P(BOX_D, 110))
    lx, ly, lw, lh = X0 + 70, YT + 76, X1 - X0 - 140, 222                           # shipping label
    rr(c, lx, ly, lw, lh, 14, P('#fdfbf5')); logo(c, lx + 20, ly + 20, 64); text(c, 'Bedside Bay', lx + 100, ly + 66, 44, INK, 900)
    c.drawLine(lx + 20, ly + 102, lx + lw - 20, ly + 102, P('#c9d2da', stroke=3))
    text(c, 'TO:  DR JOHN SMITH', lx + 22, ly + 146, 32, INK, 900); text(c, 'CONTENTS:  1 EMERGENCY ROOM', lx + 22, ly + 192, fit('CONTENTS:  1 EMERGENCY ROOM', 26, lw - 44), '#5b7083', 900)
    if opened:
        poly(c, [(X0, YT), (X0 + 60, YT - LIP), (X0 - 70, YT - LIP - 70), (X0 - 130, YT + 6)], P(BOX_L))
        poly(c, [(X1, YT), (X1 - 60, YT - LIP), (X1 + 70, YT - LIP - 70), (X1 + 130, YT + 6)], P(BOX_L))
        poly(c, [(X0, YT), (X1, YT), (X1 + 30, YT + 96), (X0 - 30, YT + 96)], P(BOX_L))   # front flap folded down
        c.drawLine(X0, YT, X1, YT, P(BOX_D, stroke=5, cap=False))
    else:
        poly(c, [(X0, YT), (X1, YT), (X1 - 60, YT - LIP), (X0 + 60, YT - LIP)], P(BOX_L))
        c.drawLine(MX, YT - LIP, MX, YT, P(BOX_D, stroke=4, cap=False))
        if tape > 0:
            a = 235 * clamp(tape * 3); dx = (1 - tape) * 260; c.save(); c.translate(dx, -(1 - tape) * 200); c.rotate((1 - tape) * 40, MX, YT)
            poly(c, [(MX - 34, YT), (MX + 34, YT), (MX + 28, YT - LIP), (MX - 28, YT - LIP)], P('#f3ead2', a)); rr(c, MX - 34, YT, 68, 70, 4, P('#f3ead2', a)); c.restore()


def fly(k, tx, ty, lift=260):
    """Path out of the box: k 0..1 -> (x, y, scale)."""
    e = ease(k); return lerp(MX, tx, e), lerp(MY, ty, e) - math.sin(clamp(k) * math.pi) * lift * .35, lerp(.25, 1, e)


def big(c, n, label, t):
    a = 255 * ease((t + .1) / .25); w1 = tw(n, 200, 900); w2 = tw(label, 76, 900); x = 540 - (w1 + 24 + w2) / 2
    text(c, n, x, 470, 200, GOLD, 900, a=a, shadow=.35); text(c, label, x + w1 + 24, 470, 76, '#ffffff', 900, a=a, shadow=.35)


def s_hook(c, t):
    room(c, t); brand_bar(c)
    text(c, 'Unboxing', 540, 420, 156, GOLD, 900, 'c', shadow=.35); text(c, 'an entire ER.', 540, 540, 108, '#ffffff', 900, 'c', shadow=.35)
    wave = math.sin(t * 7) * 12
    doctor(c, 540, 1330, .92, 'resident', t, la=150 - wave, ra=-150 + wave, mood='happy')
    sh = math.sin(t * 34) * (1.2 + 2.2 * clamp(t / 2.4)) * (1 if (t % .9) < .45 else .2)
    c.save(); c.rotate(sh, MX, YB); c.translate(0, -abs(sh) * 3)
    box_back(c, False); box_front(c, False, t, tape=1 - ease((t - 2.2) / .6)); c.restore()
    if t > .7: pill(c, 540, 660, 'It’s addressed to Dr John Smith', '#ffffff', INK, 40, pop((t - .7) / .3))
    for i in range(3):
        k = ((t * 1.3 + i / 3) % 1)
        for sx in (-1, 1): c.drawArc(skia.Rect.MakeXYWH(MX + sx * (330 + k * 40) - 40, YT + 60 + i * 90, 80, 80), 150 if sx < 0 else -30, 60, False, P('#ffffff', 200 * (1 - k), stroke=7))


def s_patients(c, t):
    room(c, t); brand_bar(c)
    n = int(lerp(0, 163, eio(t / 1.9))); big(c, str(n), 'patients', t)
    box_back(c, True)
    for i in range(11):
        K = CASES[(i * 5 + 1) % len(CASES)]; k = (t - .1 - i * .13) / .5
        if k <= 0: continue
        col, rw = i % 4, i // 4; tx = (150 + col * 260 if rw < 2 else 280 + col * 260); ty = 668 + rw * 140 + (22 if col % 2 else 0)
        x, y, s = fly(k, tx, ty); y += math.sin(t * 3 + i) * 8
        face(c, x, y, 70 * s, K['skin'], K['hair'], K['style'], 'pain' if i % 3 else 'ok', t + i)
    box_front(c, True, t)
    if t > 2.0: pill(c, 540, 548, 'Nobody tells you the diagnosis', '#ffffff', INK, 40, pop((t - 2.0) / .3))


def s_moves(c, t):
    room(c, t); brand_bar(c); big(c, '4', 'moves per patient', t)
    box_back(c, True)
    for i, (ic, lab, col) in enumerate(MOVES):
        k = (t - .15 - i * .42) / .45
        if k <= 0: continue
        x, y, s = fly(k, 290 + (i % 2) * 500, 640 + (i // 2) * 210)
        c.save(); c.translate(x, y); c.scale(s, s); c.rotate((1 - ease(k)) * 60 * (-1 if i % 2 else 1))
        rr(c, -230, -85 + 10, 460, 170, 40, P('#000000', 90, blur=18)); rr(c, -230, -85, 460, 170, 40, P(col))
        c.drawCircle(-140, 0, 58, P('#ffffff', 60)); icon(c, ic, -140, 0, 74); text(c, lab, -64, 24, fit(lab, 66, 270), '#ffffff', 900)
        c.restore()
    box_front(c, True, t)


def s_ranks(c, t):
    room(c, t); brand_bar(c); big(c, '5', 'ranks to climb', t)
    box_back(c, True)
    for i, r in enumerate(RANKS):
        k = (t - .15 - i * .34) / .45
        if k <= 0: continue
        top = i == 4; x, y, s = fly(k, 170 + i * 165, 890 - i * 76)
        w = tw(r, 44, 900) + 64
        c.save(); c.translate(x, y); c.scale(s, s)
        rr(c, -w / 2, -44 + 8, w, 88, 44, P('#000000', 90, blur=14)); rr(c, -w / 2, -44, w, 88, 44, P(GOLD if top else '#ffffff'))
        text(c, r, 0, 16, 44, INK, 900, 'c')
        c.drawCircle(-w / 2 + 6, -40, 26, P(INK)); text(c, str(i + 1), -w / 2 + 6, -28, 32, GOLD if top else '#ffffff', 900, 'c'); c.restore()
        if top and k > 1:
            for j in range(4): sparkle(c, x - 120 + j * 80, y + 84 + (j % 2) * 30, 16 + 8 * math.sin(t * 8 + j), 220, GOLD)
    box_front(c, True, t)


def s_modes(c, t):
    room(c, t); brand_bar(c); big(c, '4', 'ways to play', t)
    box_back(c, True)
    for i, (ic, lab, col) in enumerate(MODES):
        k = (t - .1 - i * .3) / .4
        if k <= 0: continue
        gold = i == 0; x, y, s = fly(k, 290 + (i % 2) * 500, 640 + (i // 2) * 210)
        c.save(); c.translate(x, y); c.scale(s, s); c.rotate((-3, 3, 2, -2)[i])
        rr(c, -230, -85 + 10, 460, 170, 26, P('#000000', 90, blur=18)); rr(c, -230, -85, 460, 170, 26, P(GOLD if gold else '#ffffff'))
        for sx in (-230, 230): c.drawCircle(sx, 0, 22, P('#0c3a48'))                         # ticket notches
        c.drawLine(-110, -70, -110, 70, P(INK, 60, stroke=4))
        c.drawCircle(-166, 0, 40, P(INK if gold else col)); icon(c, ic, -166, 0, 50, GOLD if gold else '#ffffff')
        text(c, lab, -86, 8 if gold else 22, fit(lab, 54, 280), INK, 900)
        if gold: text(c, 'START HERE', -86, 52, 28, '#6b4a00', 900)
        c.restore()
    box_front(c, True, t)


SC = [(s_hook, 3.2), (s_patients, 3.2), (s_moves, 3.3), (s_ranks, 3.2), (s_modes, 2.8), (cta2('The whole ER is in the box.', 'Open it as Dr John Smith.'), 3.3)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]
VOICE = [(.15, 'Unboxing an entire emergency room.', 2.8), (T[1] + .2, 'One hundred and sixty three patients.', 2.7),
         (T[2] + .2, 'Four moves. Talk. Examine. Tests. Treat.', 2.9), (T[3] + .2, 'Five ranks. Intern to E.D. Director.', 2.8),
         (T[4] + .2, 'Four ways to play.', 2.3), (T[5] + .3, 'Bedside Bay. Play free.', 2.8)]


def soundtrack(wav):
    import sound
    cues = [(.3 + i * .9, 'tick') for i in range(3)] + [(2.2, 'riser'), (T[1], 'impact')] + [(T[1] + .1 + i * .13, 'pop') for i in range(11)] + [(T[1] + 2.0, 'ding')]
    cues += [(T[2], 'whoosh')] + [(T[2] + .15 + i * .42, f'step:{i}') for i in range(4)]
    cues += [(T[3], 'whoosh')] + [(T[3] + .15 + i * .34, f'step:{i}') for i in range(5)] + [(T[3] + 1.9, 'cash')]
    cues += [(T[4], 'whoosh')] + [(T[4] + .1 + i * .3, 'pop') for i in range(4)] + [(T[5] - .7, 'riser'), (T[5], 'ding')]
    return sound.build(wav, T[6], 'bright', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def comp(i):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.5), (0, 2.9), (1, 0.5), (1, 3.0), (2, 1.0), (2, 3.1), (3, 1.2), (3, 3.0), (4, 0.6), (4, 2.6), (5, 3.0)]
        contact_sheet([frame(comp(i), t) for i, t in pts], sys.argv[2], 6)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(comp(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'
        for r in soundtrack(wav): print(r)
        render_video([(comp(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
