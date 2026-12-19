"""Broke to Rich variant 40 — "Dr John Smith's headphones at every rank." In the style of the watch (854 views), alarm,
stethoscope and pen videos: one everyday thing upgrading rank by rank, the rank name as the headline, with a new object
and a new stage. The headphones sit big on the left pumping to a beat with notes floating up while he nods beside them
and the career card climbs. Intern: tangled wired earbuds, one side dead. Resident: wireless buds, one already lost.
Registrar: over-ear. Consultant: noise cancelling (the noise bounces off). ED Director: gold, on their own stand.
The headphones and the bank amounts after the $2,000 start are illustrative. No real brands. Music: bright.
Video: python3 b2r_40_headphones.py <out.mp4>     Preview: python3 b2r_40_headphones.py preview <sheet.jpg>
One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 890, 1236
CX, CY = 360, 930
BG = [['#3b3f47', '#15171c'], ['#0b5a6b', '#052a33'], ['#3b2a8f', '#120c38'], ['#0f5a3c', '#06241a'], ['#3a2a08', '#7a5a12', '#e3b04a']]
GLOW = ['#9fb2c2', '#4fd1e0', '#9a8bff', '#5fe0a0', GOLD]
NAME = ['Tangled. One side works.', 'Wireless. One already lost.', 'Over-ear. Real bass.', 'Noise cancelling. Silence.', 'Gold. On their own stand.']


def note(c, x, y, s, col, a=255):
    c.save(); c.translate(x, y); c.rotate(-18)
    c.drawOval(skia.Rect.MakeXYWH(-s * .5, -s * .32, s, s * .64), P(col, a)); c.restore()
    c.drawLine(x + s * .42, y - s * .1, x + s * .42, y - s * 1.5, P(col, a, stroke=s * .16))
    c.drawLine(x + s * .42, y - s * 1.5, x + s * .95, y - s * 1.15, P(col, a, stroke=s * .2))


def notes(c, i, t, x0, n=4):
    for j in range(n):
        ph = (t * .55 + j / n) % 1
        note(c, x0 + j * 90 + math.sin(t * 2 + j) * 22, CY - 190 - ph * 330, 30 + j % 2 * 10, GLOW[i] if i < 4 else '#fff6d8', 255 * (1 - ph) * clamp(ph * 6))


def bud(c, x, y, col, edge, dead=False):
    rr(c, x - 13, y, 26, 96, 12, P(col)); rr(c, x - 13, y, 26, 96, 12, P(edge, stroke=3))
    c.drawCircle(x, y, 40, P(col)); c.drawCircle(x, y, 40, P(edge, stroke=4)); c.drawCircle(x, y, 16, P(edge, 120))
    if dead:
        c.drawLine(x - 54, y - 54, x + 54, y + 54, P('#e5484d', stroke=14)); c.drawLine(x + 54, y - 54, x - 54, y + 54, P('#e5484d', stroke=14))


def cans(c, i, t):
    """Over-ear headphones centred on (0, 0), about 520 wide."""
    body = [None, None, ['#3d4651', '#161b22'], ['#ffffff', '#cfd8df'], ['#fff0b8', '#d99a1f']][i]
    trim = [None, None, '#7f9bff', '#3aa76d', '#8a6412'][i]
    if i == 4:      # the stand
        c.drawCircle(0, 0, 330, P(GOLD, 70, blur=70))
        rr(c, -16, -150, 32, 400, 12, grad(-16, 0, 16, 0, ['#f6f1e4', '#b9b2a0'])); c.drawOval(skia.Rect.MakeXYWH(-150, 226, 300, 60), grad(0, 226, 0, 286, ['#f6f1e4', '#a59d88']))
        rr(c, -70, -176, 140, 40, 20, P('#f6f1e4'))
    c.drawArc(skia.Rect.MakeXYWH(-205, -250, 410, 470), 180, 180, False, P('#000000', 70, stroke=54, blur=10))
    p = grad(0, -250, 0, 0, body); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(46); p.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawArc(skia.Rect.MakeXYWH(-205, -250, 410, 470), 180, 180, False, p)
    c.drawArc(skia.Rect.MakeXYWH(-180, -226, 360, 440), 205, 130, False, P(trim, stroke=8))
    for sx in (-1, 1):
        c.save(); c.scale(sx, 1)
        rr(c, 150, -70, 118, 250, 48, grad(150, 0, 268, 0, body)); rr(c, 150, -70, 118, 250, 48, P(trim, stroke=6))
        rr(c, 128, -50, 44, 210, 22, P('#2a323c' if i != 4 else '#5a3d0a')); c.drawCircle(214, 55, 30, P(trim, 200)); c.drawCircle(214, 55, 12, P(body[0]))
        c.restore()
    if i == 3:      # noise bouncing off
        for j in range(3):
            ph = (t * .9 + j / 3) % 1
            for sx in (-1, 1):
                x = sx * (470 - ph * 150); a = 255 * (1 - ph)
                c.drawLine(x, -40 + j * 60, x + sx * 60, -40 + j * 60, P('#ffffff', a, stroke=10))
        c.drawCircle(0, 40, 250, P('#5fe0a0', 90, stroke=6))
    if i == 4:
        for j in range(6):
            a = j * math.pi / 3 + t * 1.2; sparkle(c, math.cos(a) * 330, math.sin(a) * 250, 34 * abs(math.sin(t * 3 + j * 1.3)), 255, '#fff6d8')


def thing(c, i, t):
    k = 1 + .035 * abs(math.sin(t * math.pi * 2.2))      # pumping to the beat
    c.save(); c.translate(CX, CY); c.rotate(math.sin(t * 2.2) * 2.5); c.scale(k, k)
    if i == 0:
        w = skia.Path(); w.moveTo(-10, 300); w.cubicTo(-240, 200, 220, 150, -60, 60); w.cubicTo(-300, -30, 200, -60, -20, 10); w.cubicTo(-200, 80, 120, 120, -150, -150)
        c.drawPath(w, P('#e9edf1', stroke=9))
        w2 = skia.Path(); w2.moveTo(-20, 10); w2.cubicTo(140, 60, -40, -120, 150, -150); c.drawPath(w2, P('#e9edf1', stroke=9))
        rr(c, -22, 290, 26, 70, 8, P('#b9c2ca'))
        bud(c, -150, -190, '#f4f7fa', '#8a9bab'); bud(c, 150, -190, '#d5dbe1', '#8a9bab', dead=True)
        c.restore(); notes(c, i, t, 150, 2)
        pill(c, CX + 170, CY - 60, 'dead', '#e5484d', '#ffffff', 34); return
    if i == 1:
        rr(c, -190, 20 + 14, 380, 230, 70, P('#000000', 80, blur=16)); rr(c, -190, 20, 380, 230, 70, P('#ffffff')); rr(c, -190, 20, 380, 230, 70, P('#9fb2c2', stroke=5))
        c.save(); c.translate(-190, 20); c.rotate(-24); rr(c, 0, -120, 380, 120, 56, P('#eef2f6')); rr(c, 0, -120, 380, 120, 56, P('#9fb2c2', stroke=5)); c.restore()
        c.drawCircle(0, 216, 9, P('#3aa76d'))
        c.drawCircle(-90, 110, 52, P('#dfe7ee')); bud(c, -90, 70, '#ffffff', '#8a9bab')
        c.drawCircle(90, 110, 52, P('#dfe7ee')); c.drawCircle(90, 110, 52, P('#e5484d', stroke=6)); text(c, '?', 90, 144, 92, '#e5484d', 900, 'c')
        c.restore(); notes(c, i, t, 170, 3); return
    cans(c, i, t); c.restore()
    if i != 3: notes(c, i, t, 220)


def stage(c, i, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, BG[i]))
    for j in range(5):      # sound rings spreading from the headphones
        ph = (t * .5 + j / 5) % 1
        c.drawCircle(CX, CY, 120 + ph * 760, P('#ffffff', 34 * (1 - ph), stroke=6))
    c.drawCircle(CX, CY, 400, P(GLOW[i], 60 if i < 4 else 90, blur=110))
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 70))
    c.save(); c.translate(0, abs(math.sin(t * math.pi * 2.2)) * -10)        # nodding along
    doctor(c, DX, FOOT, .78, OUT[i], t, la=10, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else -12, mood='tired' if i == 0 else ('ok' if i == 1 else 'happy')); c.restore()
    thing(c, i, t)


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    stage(c, 0, t)
    title2(c, 'Dr John Smith’s headphones', 'at every rank.', 350, size=104, sub_size=100)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .8: pill(c, 360, 578, 'Intern: tangled. One side works.', GOLD, INK, 38, pop((t - .8) / .3))
    if t > 1.5: badge(c, 0, pop((t - 1.5) / .35))


def _rank(i):
    def f(c, t):
        stage(c, i, t)
        k = ease(t / .3)
        title2(c, RANKS[i], NAME[i], 356, dy=(1 - k) * -30, a=255 * k, size=108, sub_size=70)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .25: badge(c, i, pop((t - .25) / .35))
    return f


SC = [(e_hook, 3.4)] + [(_rank(i), 3.0 if i < 4 else 3.6) for i in range(1, 5)] + [(cta2('Start with one working earbud.', 'Climb to ED Director.'), 3.8)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.1, "Doctor John Smith's headphones, at every rank.", 3.2), (T[1] + .2, 'Resident. Wireless. One already lost.', 2.7), (T[2] + .2, 'Registrar. Over-ear. Real bass.', 2.7),
         (T[3] + .2, 'Consultant. Noise cancelling. Total silence.', 2.7), (T[4] + .2, 'E.D. Director. Gold. On their own stand.', 3.3), (T[5] + .15, 'Start with one working earbud. Bedside Bay. Play free.', 3.4)]


def soundtrack(wav):
    import sound
    st = T[1:5]
    cues = [(.02, 'whoosh'), (.8, 'pop'), (1.5, 'ding'), (2.4, 'beep')] + [(s - .2, 'whoosh') for s in st] + [(s + .05, 'impact') for s in st]
    cues += [(s + .35, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .9, 'cash') for s in st] + [(s + 1.9, 'pop') for s in st]
    cues += [(T[4] + 2.6, 'ding'), (T[5] - 1.0, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'bright', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.0), (0, 3.0), (1, 0.2), (1, 1.6), (2, 1.0), (2, 2.5), (3, 1.4), (3, 2.7), (4, 0.9), (4, 3.2), (5, 2.5)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 6)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        import sound; print('voice engine:', sound.LAST_ENGINE, 'overruns:', sound.OVERRUNS)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
