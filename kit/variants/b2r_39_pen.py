"""Broke to Rich variant 39 — "Dr John Smith's pen at every rank." In the style of the watch (854 views), alarm and
stethoscope videos: one everyday thing upgrading rank by rank, the rank name as the headline, with a new object and a
new stage. The pen is always signing: on a form on a clipboard it writes "J. Smith" again on every cut while he stands
beside it and the career card climbs. Intern: a borrowed stick pen, chewed, on a string with a FRONT DESK tag.
Resident: a four-colour click pen (the signature comes out in four colours). Registrar: steel, with his name on it.
Consultant: a fountain pen. ED Director: gold, with its own case.
The pens and the bank amounts after the $2,000 start are illustrative. No real brands. Music: upbeat.
Video: python3 b2r_39_pen.py <out.mp4>     Preview: python3 b2r_39_pen.py preview <sheet.jpg>
One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 900, 1236
PX, PY, PW, PH = 56, 880, 640, 300          # the form on the clipboard
SX, SY = 150, 1088                          # where the signature starts (baseline)
ANG = -62                                   # the pen leans up and to the right
BG = [['#40454d', '#17191e'], ['#0f5c57', '#062a2a'], ['#27408f', '#0c1638'], ['#6b2a55', '#200a1b'], ['#3a2a08', '#7a5a12', '#e3b04a']]
GLOW = ['#9fb2c2', '#4fd1c1', '#7f9bff', '#f08ac4', GOLD]
NAME = ['Borrowed. Chewed.', 'Four colours. Feels powerful.', 'Steel. His name on it.', 'A fountain pen. Signs slowly.', 'Gold. It has its own case.']
INKC = ['#2747a6', None, '#1c2f5e', '#111827', '#111827']
PAPER = ['#f1ead8', '#ffffff', '#ffffff', '#fbf6ea', '#fffaf0']
FOUR = ['#d5444a', '#2f9e5b', '#2747a6', '#111827']
SIG = 'J. Smith'


def pen(c, i, t):
    """The pen along +x: tip at (0, 0), far end at about x = 520."""
    if i == 0:      # clear stick pen, chewed blue cap end, on a string
        c.drawLine(470, 0, 560 + math.sin(t * 2.4) * 14, 150, P('#8a6a3c', stroke=4))
        tip = skia.Path(); tip.moveTo(0, 0); tip.lineTo(58, -13); tip.lineTo(58, 13); tip.close(); c.drawPath(tip, P('#c9a24a'))
        rr(c, 56, -17, 400, 34, 6, P('#dfeaf2', 235)); rr(c, 56, -17, 400, 34, 6, P('#7d8f9e', stroke=3)); rr(c, 70, -5, 330, 10, 5, P('#2747a6'))
        c.drawLine(70, -11, 440, -11, P('#ffffff', 200, stroke=3))
        cap = skia.Path(); cap.moveTo(452, -19); cap.lineTo(505, -19); cap.lineTo(498, -8); cap.lineTo(512, -2); cap.lineTo(500, 6); cap.lineTo(510, 19); cap.lineTo(452, 19); cap.close()
        c.drawPath(cap, P('#2f5fc4')); c.drawPath(cap, P('#1b3a80', stroke=3))
        for bx in (466, 480): c.drawArc(skia.Rect.MakeXYWH(bx, -10, 16, 16), 20, 200, False, P('#1b3a80', stroke=3))      # bite marks
    elif i == 1:    # fat four-colour click pen
        tip = skia.Path(); tip.moveTo(0, 0); tip.lineTo(64, -18); tip.lineTo(64, 18); tip.close(); c.drawPath(tip, P('#b9c2ca'))
        rr(c, 60, -30, 250, 60, 16, P('#ffffff')); rr(c, 60, -30, 250, 60, 16, P('#8a9bab', stroke=3))
        rr(c, 300, -32, 200, 64, 18, P('#2f7fc4')); rr(c, 300, -32, 200, 64, 18, P('#17487a', stroke=3))
        for j, col in enumerate(FOUR):
            on = int(t / .42) % 4 == j; x = 470 - (26 if on else 0); y = -44 + j * 0 - (0 if j < 2 else 0)
            yy = (-46, -46, 30, 30)[j]; xx = x - (0, 60, 0, 60)[j]
            rr(c, xx, yy, 44, 16, 6, P(col)); rr(c, xx, yy, 44, 16, 6, P('#000000', 70, stroke=2))
        rr(c, 110, -22, 120, 8, 4, P('#dfe7ee'))
    else:           # metal pens: steel, fountain, gold
        body = [None, None, ['#f4f7fa', '#8fa3b5'], ['#3a1420', '#12060b'], ['#fff0b8', '#d99a1f']][i]
        trim = [None, None, '#5b7083', '#e3b04a', '#8a6412'][i]
        if i == 4: c.drawCircle(260, 0, 300, P(GOLD, 60, blur=60))
        if i == 3 or i == 4:    # nib
            nib = skia.Path(); nib.moveTo(0, 0); nib.lineTo(70, -22); nib.lineTo(96, -22); nib.lineTo(96, 22); nib.lineTo(70, 22); nib.close()
            c.drawPath(nib, grad(0, -22, 0, 22, ['#fff0b8', '#d99a1f'])); c.drawPath(nib, P('#8a6412', stroke=3)); c.drawLine(12, 0, 70, 0, P('#8a6412', stroke=3)); c.drawCircle(72, 0, 5, P('#8a6412'))
            x0 = 92
        else:
            tip = skia.Path(); tip.moveTo(0, 0); tip.lineTo(66, -16); tip.lineTo(66, 16); tip.close(); c.drawPath(tip, P('#8fa3b5')); x0 = 62
        rr(c, x0, -24, 130, 48, 10, grad(0, -24, 0, 24, ['#59636e', '#1f2730'] if i == 2 else body)); rr(c, x0, -24, 130, 48, 10, P(trim, stroke=3))
        rr(c, x0 + 122, -28, 520 - x0 - 122, 56, 16, grad(0, -28, 0, 28, body)); rr(c, x0 + 122, -28, 520 - x0 - 122, 56, 16, P(trim, stroke=3))
        c.drawLine(x0 + 140, -18, 500, -18, P('#ffffff', 150 if i != 3 else 70, stroke=4))
        rr(c, x0 + 118, -30, 14, 60, 5, P(trim)); rr(c, 330, -44, 170, 14, 7, P(trim)); c.drawCircle(334, -37, 9, P(trim))                # ring + clip
        if i == 2: text(c, 'Dr J. Smith', 330, 12, 30, '#44586b', 900, 'c')
        if i == 3: rr(c, 500, -22, 18, 44, 6, P('#e3b04a'))
        if i == 4:
            text(c, 'J.S.', 330, 12, 32, '#8a6412', 900, 'c'); c.drawCircle(520, 0, 14, P('#ffffff')); c.drawCircle(520, 0, 14, P('#8a6412', stroke=3))
            for j in range(6):
                a = j * math.pi / 3 + t * 1.2; sparkle(c, 260 + math.cos(a) * 300, math.sin(a) * 120, 30 * abs(math.sin(t * 3 + j * 1.3)), 255, '#fff6d8')


def form(c, i, t, w0):
    """The clipboard with the form, the signature written so far and the pen. w0 = when the writing starts."""
    c.save(); c.rotate(-2.5, PX + PW / 2, PY + PH / 2)
    if i == 4:      # its own case, open behind the form
        rr(c, PX + 60, PY - 96, PW - 120, 110, 22, P('#000000', 80, blur=14)); rr(c, PX + 60, PY - 104, PW - 120, 110, 22, grad(0, PY - 104, 0, PY, ['#4a1522', '#2a0a12']))
        rr(c, PX + 84, PY - 84, PW - 168, 62, 31, P('#7a1f2e')); rr(c, PX + 60, PY - 104, PW - 120, 110, 22, P(GOLD, stroke=5)); text(c, 'ITS OWN CASE', PX + PW / 2, PY - 42, 28, '#ffe9a8', 900, 'c')
    rr(c, PX - 16, PY - 14 + 14, PW + 32, PH + 36, 26, P('#000000', 90, blur=18))
    rr(c, PX - 16, PY - 14, PW + 32, PH + 36, 26, P(['#8a6a3c', '#8a6a3c', '#2f3b47', '#3a1a12', '#1b1b1f'][i]))
    rr(c, PX, PY, PW, PH, 10, P(PAPER[i]))
    if i == 4: rr(c, PX + 8, PY + 8, PW - 16, PH - 16, 6, P(GOLD, stroke=4))
    if i == 0:      # a torn corner and a coffee ring
        tc = skia.Path(); tc.moveTo(PX + PW - 90, PY); tc.lineTo(PX + PW, PY); tc.lineTo(PX + PW, PY + 70); tc.close(); c.drawPath(tc, P('#8a6a3c'))
        c.drawCircle(PX + PW - 150, PY + 120, 44, P('#b98d5a', 110, stroke=8))
    rr(c, PX + PW / 2 - 90, PY - 34, 180, 52, 14, P('#b9c2ca' if i < 4 else GOLD)); c.drawCircle(PX + PW / 2, PY - 10, 10, P('#5b6672'))        # the clip
    text(c, 'SIGN HERE', PX + 40, PY + 74, 34, '#8a9bab', 900); text(c, 'x', PX + 44, SY + 4, 54, '#d5444a', 900)
    c.drawLine(PX + 84, SY + 22, PX + PW - 50, SY + 22, P('#b9c6d1', stroke=4, cap=False))
    size = 118; full = tw(SIG, size, 900); dur = 1.9 if i == 3 else 1.25
    k = eio((t - w0) / dur); wr = full * k
    c.save(); c.translate(SX, SY); c.skew(-.28, 0)
    if i == 1:
        for j, col in enumerate(FOUR):
            a, b = full * j / 4, min(wr, full * (j + 1) / 4)
            if b > a:
                c.save(); c.clipRect(skia.Rect.MakeLTRB(a - 4, -size, b, 50)); text(c, SIG, 0, 0, size, col, 900); c.restore()
    else:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-10, -size, wr, 50)); text(c, SIG, 0, 0, size, INKC[i], 900); c.restore()
    c.restore()
    tx = SX + wr * .93 + 8; ty = SY - 26 + (math.sin(t * 22) * 16 if 0 < k < 1 else math.sin(t * 2.2) * 5 - (18 if k >= 1 else 0))
    c.drawOval(skia.Rect.MakeXYWH(tx - 6, SY + 4, 150, 26), P('#000000', 50, blur=10))
    c.save(); c.translate(tx, ty); c.rotate(ANG + (math.sin(t * 22) * 2 if 0 < k < 1 else 0)); c.scale(.9, .9); pen(c, i, t); c.restore()
    if i == 0:      # the tag at the end of the string
        c.save(); c.translate(tx + 330, ty - 310); c.rotate(8 + math.sin(t * 2.4) * 5)
        rr(c, -96, -40, 192, 96, 10, P('#000000', 70, blur=8)); rr(c, -96, -46, 192, 96, 10, P('#f4e7c4')); c.drawCircle(-76, -26, 8, P('#8a6a3c', stroke=4))
        text(c, 'FRONT DESK', 6, -2, 26, '#b3261e', 900, 'c'); text(c, 'do not take', 6, 28, 22, '#6b5a3a', 800, 'c'); c.restore()
    c.restore()


def stage(c, i, t, w0=.35):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, BG[i]))
    for j in range(7):      # soft diagonal bands drifting behind everything
        x = ((j * 260 + t * 60) % 1820) - 500; p = skia.Path(); p.moveTo(x, 0); p.lineTo(x + 120, 0); p.lineTo(x - 480, H); p.lineTo(x - 600, H); p.close()
        c.drawPath(p, P('#ffffff', 8 if i < 4 else 14))
    c.drawCircle(380, 960, 420, P(GLOW[i], 60 if i < 4 else 90, blur=110))
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 70))
    doctor(c, DX, FOOT, .78, OUT[i], t, la=10, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else -12, mood='tired' if i == 0 else ('ok' if i == 1 else 'happy'))
    form(c, i, t, w0)


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    stage(c, 0, t, .5)
    title2(c, 'Dr John Smith’s pen', 'at every rank.', 350, size=104, sub_size=100)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .8: pill(c, 320, 578, 'Intern: borrowed. Chewed.', GOLD, INK, 40, pop((t - .8) / .3))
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


SC = [(e_hook, 3.5)] + [(_rank(i), 2.9 if i < 4 else 3.5) for i in range(1, 5)] + [(cta2('Start with a borrowed pen.', 'Climb to ED Director.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, "Doctor John Smith's pen, at every rank.", 3.1), (T[1] + .2, 'Resident. Four colours. Feels powerful.', 2.6), (T[2] + .2, 'Registrar. Steel, with his name on it.', 2.6),
         (T[3] + .2, 'Consultant. A fountain pen. Signs slowly.', 2.6), (T[4] + .2, 'E.D. Director. Gold. It has its own case.', 3.2), (T[5] + .15, 'Start with a borrowed pen. Bedside Bay. Play free.', 3.1)]


def soundtrack(wav):
    import sound
    st = T[1:5]
    cues = [(.02, 'whoosh'), (.5, 'tick'), (.8, 'pop'), (1.5, 'ding'), (2.3, 'tick'), (2.75, 'tick')] + [(s - .2, 'whoosh') for s in st] + [(s + .05, 'impact') for s in st]
    cues += [(s + .35, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .9, 'cash') for s in st] + [(s + 1.7, 'pop') for s in st]
    cues += [(T[4] + 2.4, 'ding'), (T[5] - 1.0, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'upbeat', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.0), (0, 3.0), (1, 0.2), (1, 1.0), (1, 2.6), (2, 2.5), (3, 1.4), (3, 2.7), (4, 0.9), (4, 3.2), (5, 2.5)]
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
