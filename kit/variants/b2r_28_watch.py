"""Broke to Rich variant 28 — "Dr John Smith's watch at every rank." The climb told through what is on his wrist: a
big close-up of his arm reaches into frame in that rank's sleeve while he stands behind it, and the career card climbs
with every cut. Intern: a watch drawn on in pen. Resident: a plastic digital watch with a cracked screen. Registrar: a
plain steel watch. Consultant: a dress watch on a leather strap. ED Director: the gold watch.
The watches and the bank amounts after the $2,000 start are illustrative. No real brands. Music: bright.
Video: python3 b2r_28_watch.py <out.mp4>     Preview: python3 b2r_28_watch.py preview <sheet.jpg>
One frame: python3 b2r_28_watch.py frame <scene> <t> <out.jpg>"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 905, 1236
WX, WY = 350, 810                      # centre of the watch
ARM = 236                              # thickness of the arm in the close-up
BG = [['#2a333f', '#12161c'], ['#0f5f58', '#08302d'], ['#1d4f8a', '#0c2444'], ['#3a2a1a', '#17100a'], ['#3a1f66', '#8a3f6f', '#f0946a']]
GLOW = ['#9fb2c2', TEAL, '#6ab0ff', '#e3b04a', GOLD]
SLEEVE = ['#8fbdb6', '#17a394', '#2f8f9d', '#ffffff', '#25303d']
NAME = ['Drawn on. In pen.', 'Plastic. Cracked.', 'Steel. His first real one.', 'Leather strap. Classic.', 'The gold watch.']
INKB = '#2747a6'


def hands(c, t, r, col, sec=None, hh=10.15):
    """Hour, minute and (optional) ticking second hand."""
    for ang, ln, w in ((hh / 12 * 360, r * .5, r * .09), ((hh % 1) * 360, r * .76, r * .06)):
        a = math.radians(ang - 90); c.drawLine(0, 0, math.cos(a) * ln, math.sin(a) * ln, P(col, stroke=w))
    if sec:
        a = math.radians(int(t * 2) * 6 * 3 - 90); c.drawLine(-math.cos(a) * r * .16, -math.sin(a) * r * .16, math.cos(a) * r * .84, math.sin(a) * r * .84, P(sec, stroke=r * .03))
    c.drawCircle(0, 0, r * .07, P(col))


def marks(c, r, col, w=6, n=12, ln=.14):
    for j in range(n):
        a = j * 2 * math.pi / n; big = j % 3 == 0
        c.drawLine(math.cos(a) * r * (1 - ln * (1.5 if big else 1)), math.sin(a) * r * (1 - ln * (1.5 if big else 1)), math.cos(a) * r * .93, math.sin(a) * r * .93, P(col, stroke=w * (1.5 if big else 1), cap=False))


def w_pen(c, t):
    p = P(INKB, 235, stroke=9)
    for sx in (-1, 1):                                                                              # the "strap": two wobbly lines each side
        for off in (-58, 58):
            q = skia.Path(); q.moveTo(off + sx * 4, sx * 104); q.quadTo(off + 12, sx * 150, off - 4, sx * (ARM / 2 - 4)); c.drawPath(q, p)
    o = skia.Path(); o.moveTo(102, -6)                                                             # a circle that does not quite close
    o.cubicTo(108, 62, 56, 110, -8, 104); o.cubicTo(-70, 100, -112, 50, -104, -12); o.cubicTo(-98, -72, -44, -110, 14, -102); o.cubicTo(64, -96, 96, -62, 108, -18)
    c.drawPath(o, p)
    c.drawLine(0, 0, -34, -44, p); c.drawLine(0, 0, 58, -26, p); c.drawCircle(0, 0, 9, P(INKB))
    text(c, '12', 0, -62, 34, INKB, 900, 'c', a=230); text(c, '6', 0, 88, 34, INKB, 900, 'c', a=230)
    c.drawLine(120, 60, 150, 66, P(INKB, 150, stroke=7))                                           # a smudge


def w_plastic(c, t):
    rr(c, -76, -ARM / 2 - 8, 152, ARM + 16, 14, P('#20262d'))
    for j in range(4): c.drawCircle(0, 76 + j * 12 if j < 3 else -100, 5, P('#0c1014'))
    rr(c, -128, -112 + 8, 256, 224, 40, P('#000000', 90, blur=12))
    rr(c, -128, -112, 256, 224, 40, P('#2c343d')); rr(c, -128, -112, 256, 224, 40, P('#12161b', stroke=7))
    for bx, by in ((-140, -40), (-140, 40), (128, -40), (128, 40)): rr(c, bx, by - 14, 12, 28, 4, P('#596673'))   # buttons
    rr(c, -98, -76, 196, 140, 14, P('#a9b8a0')); rr(c, -98, -76, 196, 140, 14, P('#12161b', stroke=5))
    blink = int(t * 2) % 2
    text(c, '3' + (':' if blink else ' ') + '07', 0, 22, 84, '#1e2a22', 900, 'c'); text(c, 'AM', 50, 52, 22, '#1e2a22', 900); text(c, 'ALARM', -84, -44, 20, '#1e2a22', 900)
    cr = skia.Path(); cr.moveTo(98, -62); cr.lineTo(30, -24); cr.lineTo(50, 6); cr.lineTo(-20, 40); cr.lineTo(-40, 64)
    cr.moveTo(30, -24); cr.lineTo(-10, -50); cr.moveTo(50, 6); cr.lineTo(92, 28)
    c.drawPath(cr, P('#ffffff', 220, stroke=5)); c.drawPath(cr, P('#12161b', 120, stroke=2))
    text(c, 'WATER RESIST', 0, 96, 18, '#8a9bab', 900, 'c')


def w_steel(c, t):
    rr(c, -70, -ARM / 2 - 8, 140, ARM + 16, 12, grad(-70, 0, 70, 0, ['#8a9bab', '#e9edf1', '#8a9bab']))
    for j in range(-4, 5):
        if abs(j) > 1: c.drawLine(-70, j * 30, 70, j * 30, P('#5b6672', 160, stroke=4, cap=False))
    c.drawCircle(4, 10, 128, P('#000000', 90, blur=12))
    rr(c, 118, -16, 26, 32, 8, P('#aab7c3'))                                                        # crown
    c.drawCircle(0, 0, 126, grad(-126, -126, 126, 126, ['#f4f7fa', '#8a9bab'])); c.drawCircle(0, 0, 104, P('#ffffff')); c.drawCircle(0, 0, 104, P('#5b6672', stroke=4))
    marks(c, 100, INK); hands(c, t, 100, INK, '#e5484d')
    text(c, 'QUARTZ', 0, 52, 18, '#8a9bab', 900, 'c')


def w_leather(c, t):
    rr(c, -62, -ARM / 2 - 8, 124, ARM + 16, 12, grad(-62, 0, 62, 0, ['#5a3418', '#8a5428', '#5a3418']))
    for sx in (-48, 48):
        for j in range(-6, 7):
            if abs(j) > 3: c.drawLine(sx, j * 18 - 5, sx, j * 18 + 5, P('#e6c58f', 220, stroke=4))
    c.drawCircle(4, 10, 122, P('#000000', 90, blur=12))
    rr(c, 112, -13, 22, 26, 7, P('#d9b45a'))
    c.drawCircle(0, 0, 120, grad(-120, -120, 120, 120, ['#f3dc9a', '#b58a2c'])); c.drawCircle(0, 0, 106, P('#fbf5e6')); c.drawCircle(0, 0, 106, P('#b58a2c', stroke=3))
    for j, s in enumerate(('XII', 'III', 'VI', 'IX')):
        a = j * math.pi / 2 - math.pi / 2; text(c, s, math.cos(a) * 76, math.sin(a) * 76 + 12, 32, '#3a2a1a', 900, 'c')
    marks(c, 104, '#3a2a1a', 4, ln=.08); hands(c, t, 96, '#3a2a1a', '#b58a2c')
    c.drawCircle(0, 44, 22, P('#b58a2c', 120, stroke=3))


def w_gold(c, t):
    g = ['#fff0b8', '#f5b83d', '#b9841f', '#ffe9a8']
    rr(c, -82, -ARM / 2 - 10, 164, ARM + 20, 14, grad(-82, 0, 82, 0, g))
    for j in range(-4, 5):
        if abs(j) > 1: c.drawLine(-82, j * 30, 82, j * 30, P('#8a6412', 170, stroke=4, cap=False))
    for sx in (-28, 28): c.drawLine(sx, -ARM / 2 - 10, sx, ARM / 2 + 10, P('#8a6412', 90, stroke=3, cap=False))
    c.drawCircle(0, 0, 190, P(GOLD, 70, blur=50))
    c.drawCircle(4, 10, 140, P('#000000', 100, blur=12))
    rr(c, 128, -18, 30, 36, 9, P('#f5b83d'))
    c.drawCircle(0, 0, 138, grad(-138, -138, 138, 138, g))
    for j in range(24):                                                                             # fluted bezel
        a = j * math.pi / 12; c.drawLine(math.cos(a) * 112, math.sin(a) * 112, math.cos(a) * 134, math.sin(a) * 134, P('#8a6412', 150, stroke=4, cap=False))
    c.drawCircle(0, 0, 108, grad(0, -108, 0, 108, ['#123c33', '#07201b'])); c.drawCircle(0, 0, 108, P('#ffe9a8', stroke=4))
    marks(c, 104, '#ffe9a8', 7); hands(c, t, 98, '#ffe9a8', '#ffffff')
    text(c, 'J. S.', 0, 56, 24, '#ffe9a8', 900, 'c')
    for j in range(7):
        a = j * 2 * math.pi / 7 + t * 1.1; sparkle(c, math.cos(a) * 250, math.sin(a) * 200, 34 * abs(math.sin(t * 3 + j * 1.3)), 255, '#fff6d8')


WATCH = [w_pen, w_plastic, w_steel, w_leather, w_gold]


def arm(c, i, t, k):
    """Close-up of his forearm reaching in from the left; k = 0..1 entrance."""
    c.save(); c.translate(WX - (1 - k) * 760, WY + math.sin(t * 2.2) * 5); c.rotate(-7); c.scale(1.22, 1.22)
    h = ARM / 2
    rr(c, -700, -h + 18, 1010, ARM, h, P('#000000', 90, blur=22))
    rr(c, -330, -h, 560, ARM, 60, P(SKIN))                                                           # wrist
    c.drawRect(skia.Rect.MakeXYWH(-330, h - 34, 520, 34), P(SKIN_D, 110))
    rr(c, 150, -h - 6, 200, ARM + 12, 96, P(SKIN))                                                   # hand, loosely closed
    for j in range(4): rr(c, 262, -h + 4 + j * 58, 96, 54, 27, P(SKIN)); c.drawLine(276, -h + 59 + j * 58, 340, -h + 59 + j * 58, P(SKIN_D, 200, stroke=4)) if j < 3 else None
    th = skia.Path(); th.moveTo(170, -h + 6); th.quadTo(230, -h - 46, 286, -h - 8); c.drawPath(th, P(SKIN, stroke=52)); c.drawLine(206, -h + 22, 262, -h + 20, P(SKIN_D, 200, stroke=4))
    sl = SLEEVE[i]                                                                                   # sleeve
    c.drawRect(skia.Rect.MakeXYWH(-900, -h - 14, 680, ARM + 28), P(sl))
    c.drawRect(skia.Rect.MakeXYWH(-900, h - 26, 680, 40), P('#000000', 34))
    if i == 0:
        for wx in (-560, -440, -320): c.drawLine(wx, -h + 20, wx + 30, h - 30, P('#000000', 28, stroke=6))   # wrinkles
    if i == 3: c.drawRect(skia.Rect.MakeXYWH(-232, -h - 14, 12, ARM + 28), P('#d5dde5'))
    if i == 4:
        rr(c, -236, -h - 8, 66, ARM + 16, 10, P('#ffffff')); c.drawCircle(-204, h - 40, 11, P(GOLD)); c.drawCircle(-204, h - 40, 5, P('#8a6412'))   # cuff + cufflink
    WATCH[i](c, t)
    c.restore()


def stage(c, i, t, k=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, BG[i]))
    for j in range(9):                                                                              # soft spotlight rays behind the wrist
        a = j * math.pi / 4.5 + t * .12; p = skia.Path(); p.moveTo(WX, WY)
        p.lineTo(WX + math.cos(a) * 1500, WY + math.sin(a) * 1500); p.lineTo(WX + math.cos(a + .2) * 1500, WY + math.sin(a + .2) * 1500); p.close()
        c.drawPath(p, P('#ffffff', 9 if i < 4 else 16))
    c.drawCircle(WX, WY, 400, P(GLOW[i], 60 if i < 4 else 90, blur=110))
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 70))
    doctor(c, DX, FOOT, .78, OUT[i], t, la=10, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else -12, mood='tired' if i == 0 else ('ok' if i == 1 else 'happy'))
    arm(c, i, t, k)


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    stage(c, 0, t, ease((t + .25) / .6))
    title2(c, 'Dr John Smith’s watch', 'at every rank.', 356, size=92, sub_size=92)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .7: pill(c, 330, 1140, 'Intern: drawn on in pen', GOLD, INK, 40, pop((t - .7) / .3))
    if t > 1.5: badge(c, 0, pop((t - 1.5) / .35))


def _rank(i):
    def f(c, t):
        stage(c, i, t, ease(t / .45))
        k = ease(t / .3)
        title2(c, RANKS[i], NAME[i], 356, dy=(1 - k) * -30, a=255 * k, size=108, sub_size=74)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .25: badge(c, i, pop((t - .25) / .35))
    return f


SC = [(e_hook, 3.0)] + [(_rank(i), 2.7 if i < 4 else 3.3) for i in range(1, 5)] + [(cta2('Start with a pen.', 'Climb to ED Director.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, "Doctor John Smith's watch, at every rank.", 2.7), (T[1] + .2, 'Resident. Plastic, and cracked.', 2.3), (T[2] + .2, 'Registrar. Real steel.', 2.3),
         (T[3] + .2, 'Consultant. A leather strap.', 2.3), (T[4] + .2, 'E.D. Director. Solid gold.', 2.9), (T[5] + .15, 'Start with a pen. Bedside Bay. Play free.', 3.1)]


def soundtrack(wav):
    import sound
    st = T[1:5]
    cues = [(.02, 'whoosh'), (.7, 'pop'), (1.5, 'ding')] + [(1.0 + j * .5, 'tick') for j in range(4)] + [(s - .2, 'whoosh') for s in st] + [(s + .25, 'pop') for s in st]
    cues += [(s + .5, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .9, 'cash') for s in st] + [(s + 1.6 + j * .5, 'tick') for s in st[:3] for j in range(2)]
    cues += [(T[4] + 1.4, 'ding'), (T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'bright', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 2.4), (1, 0.2), (1, 2.3), (2, 2.3), (3, 2.3), (4, 0.6), (4, 3.0), (5, 2.5)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 5)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
