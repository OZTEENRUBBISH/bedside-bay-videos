"""Broke to Rich variant 38 — "Dr John Smith's stethoscope at every rank." Planned extra from the 14 Dec review, in the
style of the watch (854 views) and alarm (551) videos: one everyday thing upgrading rank by rank, the rank name as the
headline, with a new object. The stethoscope hangs on a wall peg and swings the whole time while he stands beside it and
the career card climbs on every cut. Intern: a borrowed one held together with tape, with a BORROWED tag. Resident: his
own, with his name on a strip of tape. Registrar: steel, engraved J.S. Consultant: copper. ED Director: gold.
The stethoscopes and the bank amounts after the $2,000 start are illustrative. No real brands. Music: bright.
Video: python3 b2r_38_stethoscope.py <out.mp4>     Preview: python3 b2r_38_stethoscope.py preview <sheet.jpg>
One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 880, 1236
WX, WY = 330, 610                      # the wall peg
BG = [['#3a3f47', '#15181d'], ['#14506b', '#082634'], ['#3b2f7a', '#140f33'], ['#5a2430', '#1d0a10'], ['#0f4a3c', '#1f6b4f', '#e3b04a']]
GLOW = ['#9fb2c2', '#5cc0cc', '#9a8cff', '#f0946a', GOLD]
NAME = ['Borrowed. Held with tape.', 'His own. Name on tape.', 'Steel. Engraved.', 'Copper. Very serious.', 'Gold. Obviously.']
TUBE = ['#aab3ba', '#1f2a33', '#2456a6', '#7a1f2e', '#14181d']
METAL = [['#c3c9ce', '#7d868e'], ['#e3e8ec', '#8a9bab'], ['#ffffff', '#8fa3b5'], ['#f8cfa6', '#b5652c'], ['#fff0b8', '#d99a1f']]
TIP = ['#d9d2c4', '#4a5a6a', '#dfe7ee', '#f1e3d2', '#ffe9a8']
EDGE = ['#5b6672', '#5b6672', '#4a5f73', '#7a3f18', '#8a6412']


def steth(c, i, t):
    """Stethoscope draped over the peg at (0, 0): ear tubes on the left, chest piece on the right."""
    m = grad(-80, -80, 80, 80, METAL[i]); tube = P(TUBE[i], stroke=28)
    # shadow on the wall
    sh = skia.Path(); sh.moveTo(-108, 172); sh.cubicTo(-108, 42, -58, -18, 12, -18); sh.cubicTo(92, -18, 142, 52, 142, 182); sh.lineTo(142, 380)
    c.drawPath(sh, P('#000000', 70, stroke=30, blur=14)); c.drawCircle(142, 444, 84, P('#000000', 80, blur=16))
    # ear tubes (metal) + tips
    for ex, cx1, cx2 in ((-182, -128, -196), (-58, -112, -44)):
        q = skia.Path(); q.moveTo(-120, 150); q.cubicTo(cx1, 215, cx2, 235, ex, 332); c.drawPath(q, P(EDGE[i], stroke=17)); c.drawPath(q, P(METAL[i][0], stroke=10))
        c.save(); c.translate(ex, 346); c.rotate(-12 if ex < -100 else 12); c.drawOval(skia.Rect.MakeXYWH(-15, -20, 30, 40), P(TIP[i])); c.drawOval(skia.Rect.MakeXYWH(-15, -20, 30, 40), P(EDGE[i], 160, stroke=3)); c.restore()
    # rubber tube over the peg
    q = skia.Path(); q.moveTo(-120, 156); q.cubicTo(-120, 26, -70, -34, 0, -34); q.cubicTo(80, -34, 130, 36, 130, 166); q.lineTo(130, 368)
    c.drawPath(q, tube)
    hl = skia.Path(); hl.moveTo(-127, 150); hl.cubicTo(-127, 30, -74, -41, 0, -41); hl.cubicTo(60, -41, 100, -6, 118, 60); c.drawPath(hl, P('#ffffff', 60 if i else 90, stroke=5))
    rr(c, -134, 138, 28, 30, 8, m); rr(c, -134, 138, 28, 30, 8, P(EDGE[i], stroke=3))                 # junction
    # chest piece
    rr(c, 117, 352, 26, 34, 6, m); rr(c, 117, 352, 26, 34, 6, P(EDGE[i], stroke=3))
    if i == 4: c.drawCircle(130, 434, 150, P(GOLD, 80, blur=46))
    c.drawCircle(130, 434, 80, m); c.drawCircle(130, 434, 80, P(EDGE[i], stroke=4)); c.drawCircle(130, 434, 60, grad(70, 374, 190, 494, ['#ffffff', '#dfe7ee'] if i < 3 else [METAL[i][0], '#ffffff']))
    c.drawCircle(130, 434, 60, P(EDGE[i], 200, stroke=4)); c.drawArc(skia.Rect.MakeXYWH(84, 388, 92, 92), 200, 70, False, P('#ffffff', 220, stroke=7))
    if i == 0:
        for (tx, ty, ta) in ((-112, 60, -62), (128, 250, 0)):                                         # tape holding it together
            c.save(); c.translate(tx, ty); c.rotate(ta); rr(c, -22, -24, 44, 48, 5, P('#e8d9b0')); c.drawLine(-22, -8, 22, -8, P('#c9b98c', stroke=3, cap=False)); c.drawLine(-22, 8, 22, 8, P('#c9b98c', stroke=3, cap=False)); c.restore()
        cr = skia.Path(); cr.moveTo(96, 400); cr.lineTo(124, 428); cr.lineTo(112, 446); cr.lineTo(150, 476); c.drawPath(cr, P('#5b6672', 220, stroke=4))   # cracked
        c.drawLine(60, -20, 40, 96, P('#8a6a3c', stroke=4))                                              # string + paper tag
        c.save(); c.translate(36, 150); c.rotate(8 + math.sin(t * 2.6) * 5)
        rr(c, -84, -50, 168, 100, 10, P('#000000', 70, blur=8)); rr(c, -84, -54, 168, 100, 10, P('#f4e7c4')); c.drawCircle(0, -36, 8, P('#8a6a3c', stroke=4))
        text(c, 'BORROWED', 0, 2, 27, '#b3261e', 900, 'c'); text(c, 'please return', 0, 30, 20, '#6b5a3a', 800, 'c'); c.restore()
    if i == 1:
        c.save(); c.translate(130, 236); c.rotate(-4)                                                    # his name on masking tape
        rr(c, -6, -30, 190, 60, 6, P('#000000', 60, blur=6)); rr(c, -14, -32, 196, 60, 6, P('#f1e6c8')); text(c, 'J. SMITH', 84, 10, 34, '#2747a6', 900, 'c'); c.restore()
    if i >= 2: text(c, 'J.S.', 130, 448, 38, EDGE[i], 900, 'c')
    if i == 4:
        for j in range(7):
            a = j * 2 * math.pi / 7 + t * 1.1; sparkle(c, 10 + math.cos(a) * 240, 220 + math.sin(a) * 300, 32 * abs(math.sin(t * 3 + j * 1.3)), 255, '#fff6d8')


def hang(c, i, t, k):
    """The peg on the wall and the stethoscope swinging on it; k = 0..1 drop-in."""
    c.save(); c.translate(WX, WY)
    rr(c, -50, -92, 100, 100, 22, P('#000000', 80, blur=12)); rr(c, -50, -98, 100, 100, 22, P('#e9edf1' if i < 4 else '#fff0b8')); rr(c, -50, -98, 100, 100, 22, P('#000000', 40, stroke=4))
    c.save(); c.translate(0, -(1 - k) * 900); c.scale(1.22, 1.22); c.translate(0, -34); c.rotate(math.sin(t * 2.3) * (4 + 14 * (1 - k))); c.translate(0, 34)
    steth(c, i, t); c.restore()
    c.drawCircle(0, -48, 24, P('#2f3b47' if i < 4 else '#b9841f')); c.drawCircle(-6, -54, 8, P('#ffffff', 120))   # the peg, in front of the tube
    c.restore()


def stage(c, i, t, k=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, BG[i]))
    for j in range(9):
        a = j * math.pi / 4.5 + t * .12; p = skia.Path(); p.moveTo(WX, 900)
        p.lineTo(WX + math.cos(a) * 1500, 900 + math.sin(a) * 1500); p.lineTo(WX + math.cos(a + .2) * 1500, 900 + math.sin(a + .2) * 1500); p.close()
        c.drawPath(p, P('#ffffff', 9 if i < 4 else 16))
    c.drawCircle(WX + 40, 900, 400, P(GLOW[i], 60 if i < 4 else 90, blur=110))
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 70))
    doctor(c, DX, FOOT, .8, OUT[i], t, la=10, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else -12, mood='tired' if i == 0 else ('ok' if i == 1 else 'happy'))
    hang(c, i, t, k)


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    stage(c, 0, t, ease((t + .5) / .7))
    title2(c, 'Dr John Smith’s stethoscope', 'at every rank.', 350, size=92, sub_size=92)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .8: pill(c, 760, 560, 'Intern: borrowed', GOLD, INK, 42, pop((t - .8) / .3))
    if t > 1.5: badge(c, 0, pop((t - 1.5) / .35))


def _rank(i):
    def f(c, t):
        stage(c, i, t, ease((t + .12) / .32))
        k = ease(t / .3)
        title2(c, RANKS[i], NAME[i], 356, dy=(1 - k) * -30, a=255 * k, size=108, sub_size=74)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .25: badge(c, i, pop((t - .25) / .35))
    return f


SC = [(e_hook, 3.4)] + [(_rank(i), 2.7 if i < 4 else 3.3) for i in range(1, 5)] + [(cta2('Start with a borrowed one.', 'Climb to ED Director.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, "Doctor John Smith's stethoscope, at every rank.", 3.1), (T[1] + .2, 'Resident. His own, finally.', 2.3), (T[2] + .2, 'Registrar. Steel, and engraved.', 2.3),
         (T[3] + .2, 'Consultant. Copper. Very serious.', 2.3), (T[4] + .2, 'E.D. Director. Gold. Obviously.', 2.9), (T[5] + .15, 'Start with a borrowed one. Bedside Bay. Play free.', 3.1)]


def soundtrack(wav):
    import sound
    st = T[1:5]
    cues = [(.02, 'whoosh'), (.45, 'impact'), (.8, 'pop'), (1.5, 'ding')] + [(2.0 + j * .45, 'tick') for j in range(3)] + [(s - .2, 'whoosh') for s in st] + [(s + .3, 'pop') for s in st]
    cues += [(s + .5, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .9, 'cash') for s in st] + [(s + 1.7 + j * .45, 'tick') for s in st[:3] for j in range(2)]
    cues += [(T[4] + 1.5, 'ding'), (T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'bright', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 0.3), (0, 2.6), (1, 0.2), (1, 2.3), (2, 2.3), (3, 2.3), (4, 0.6), (4, 3.0), (5, 2.5)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 5)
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
