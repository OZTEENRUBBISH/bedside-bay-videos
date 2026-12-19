"""Broke to Rich variant 41 — "Dr John Smith's business card at every rank." One everyday thing upgrading rank by rank
(the style of the watch and alarm videos) on a new stage: a spotlight on one card that flips over to the next one on
every cut while he stands beside it and the career card climbs. Intern: a sticky note, handwritten. Resident: printed at
home, cut by hand, a bit crooked. Registrar: a real card. Consultant: thick, dark, embossed. ED Director: gold, it just
says "Smith." The cards and the bank amounts after the $2,000 start are illustrative. No real brands. Music: upbeat.
Video: python3 b2r_41_business_card.py <out.mp4>     Preview: python3 b2r_41_business_card.py preview <sheet.jpg>
One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 900, 1236
CX, CY = 370, 900
BG = [['#4a3b2a', '#17120c'], ['#234a6b', '#0a1a2c'], ['#0f5c57', '#062a2a'], ['#3a2352', '#120a1e'], ['#3a2a08', '#7a5a12', '#e3b04a']]
GLOW = ['#ffe27a', '#8fc3ff', '#4fd1c1', '#c9a2ff', GOLD]
NAME = ['A sticky note. Handwritten.', 'Home printed. Cut by hand.', 'A real card. Spelled right.', 'Thick. Embossed. Heavy.', 'Gold. It just says Smith.']
CW, CH = 600, 350


def hand(c, s, x, y, size, col, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.skew(-.22, 0); text(c, s, 0, 0, size, col, 700, 'c'); c.restore()


def bcard(c, i, t):
    """The card centred on (0, 0)."""
    if i == 0:
        rr(c, -210, -200 + 14, 420, 420, 6, P('#000000', 80, blur=18)); c.drawRect(skia.Rect.MakeXYWH(-210, -210, 420, 420), grad(0, -210, 0, 210, ['#ffe97a', '#f7d63e']))
        fold = skia.Path(); fold.moveTo(210, 130); fold.lineTo(210, 210); fold.lineTo(130, 210); fold.close(); c.drawPath(fold, P('#d9b21f'))
        c.drawRect(skia.Rect.MakeXYWH(-210, -210, 420, 56), P('#f2cc2a'))
        hand(c, 'John', 0, -50, 120, '#2747a6', -4); hand(c, '(the intern)', 0, 40, 58, '#2747a6', -3); hand(c, 'ask someone else', 0, 130, 44, '#b3261e', -2)
        c.drawLine(-120, 150, 120, 142, P('#b3261e', stroke=4)); return
    if i == 1:
        pth = skia.Path(); pth.moveTo(-300, -160); pth.lineTo(290, -178); pth.lineTo(304, 168); pth.lineTo(-288, 180); pth.close()
        c.save(); c.translate(0, 12); c.drawPath(pth, P('#000000', 80, blur=16)); c.restore(); c.drawPath(pth, P('#fbfaf5'))
        dash = P('#9aa7b3', stroke=4, cap=False); dash.setPathEffect(skia.DashPathEffect.Make([16, 12], 0)); c.drawPath(pth, dash)
        c.save(); c.rotate(4); text(c, 'Dr John Smith', 10, -20, 70, '#222a33', 800, 'c'); text(c, 'Resident', 10, 56, 50, '#5b7083', 700, 'c')
        c.drawRect(skia.Rect.MakeXYWH(-250, 96, 520, 10), P('#111111', 60)); c.restore()        # a printer streak
        text(c, 'low ink', 190, -110, 30, '#b3261e', 800, 'c'); return
    if i == 2:
        rr(c, -CW / 2, -CH / 2 + 14, CW, CH, 18, P('#000000', 90, blur=18)); rr(c, -CW / 2, -CH / 2, CW, CH, 18, P('#ffffff'))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-CW / 2, -CH / 2, CW, CH), 18, 18), True); c.drawRect(skia.Rect.MakeXYWH(-CW / 2, -CH / 2, 36, CH), P(TEAL)); c.restore()
        text(c, 'Dr John Smith', -220, -20, 72, INK, 900); text(c, 'Registrar', -220, 50, 50, TEAL_D, 800); text(c, 'Emergency', -220, 106, 38, '#5b7083', 700)
        c.drawCircle(220, -100, 34, P(TEAL)); check(c, 220, -100, 16, '#ffffff', 7); return
    if i == 3:
        for d in range(5, 0, -1): rr(c, -CW / 2, -CH / 2 + d * 5, CW, CH, 18, P('#0a0d14'))        # thick edge
        rr(c, -CW / 2, -CH / 2 + 34, CW, CH, 18, P('#000000', 90, blur=20)); rr(c, -CW / 2, -CH / 2, CW, CH, 18, grad(-CW / 2, -CH / 2, CW / 2, CH / 2, ['#27324a', '#111827']))
        rr(c, -CW / 2 + 16, -CH / 2 + 16, CW - 32, CH - 32, 10, P('#c9d2e3', 90, stroke=3))
        for dy, col in ((3, '#000000'), (-2, '#8a97b3'), (0, '#e7ecf5')): text(c, 'Dr John Smith', 0, -14 + dy, 74, col, 900, 'c')
        text(c, 'CONSULTANT', 0, 62, 40, '#c9d2e3', 800, 'c'); c.drawLine(-120, 92, 120, 92, P('#c9d2e3', 160, stroke=3)); return
    c.drawCircle(0, 0, 360, P(GOLD, 70, blur=70))
    rr(c, -CW / 2, -CH / 2 + 16, CW, CH, 22, P('#000000', 90, blur=20)); rr(c, -CW / 2, -CH / 2, CW, CH, 22, grad(-CW / 2, -CH / 2, CW / 2, CH / 2, ['#fff3c4', '#e3b04a', '#b8860b']))
    rr(c, -CW / 2 + 14, -CH / 2 + 14, CW - 28, CH - 28, 12, P('#8a6412', stroke=4))
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-CW / 2, -CH / 2, CW, CH), 22, 22), True)
    x = ((t * 420) % 1300) - 650; sh = skia.Path(); sh.moveTo(x, -CH); sh.lineTo(x + 90, -CH); sh.lineTo(x - 60, CH); sh.lineTo(x - 150, CH); sh.close(); c.drawPath(sh, P('#ffffff', 120)); c.restore()
    text(c, 'Smith.', 0, 44, 132, '#5a3d0a', 900, 'c')
    for j in range(6):
        a = j * math.pi / 3 + t * 1.2; sparkle(c, math.cos(a) * 360, math.sin(a) * 240, 32 * abs(math.sin(t * 3 + j * 1.3)), 255, '#fff6d8')


def stage(c, i, t, flip0=0.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, BG[i]))
    cone = skia.Path(); cone.moveTo(CX - 60, 0); cone.lineTo(CX + 60, 0); cone.lineTo(CX + 430 + math.sin(t * 1.3) * 16, 1210); cone.lineTo(CX - 430 + math.sin(t * 1.3) * 16, 1210); cone.close()
    c.drawPath(cone, grad(0, 0, 0, 1210, ['#ffffff', GLOW[i]], 38))
    for j in range(16):      # dust in the light
        ph = (t * .12 + j * .0625) % 1; c.drawCircle(CX - 300 + (j * 137) % 600, 1180 - ph * 800, 4 + j % 3 * 2, P('#ffffff', 110 * math.sin(ph * math.pi)))
    c.drawOval(skia.Rect.MakeXYWH(CX - 430, 1150, 860, 110), P(GLOW[i], 70, blur=30))
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 80))
    doctor(c, DX, FOOT, .78, OUT[i], t, la=10, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else -12, mood='tired' if i == 0 else ('ok' if i == 1 else 'happy'))
    k = clamp((t - flip0) / .5); sx = abs(math.cos((1 - ease(k)) * math.pi * 1.5))       # the card spins in
    c.save(); c.translate(CX, CY + math.sin(t * 2.2) * 10 - (1 - ease(k)) * 60); c.rotate((-5, 3, -3, 2, -2)[i] + math.sin(t * 1.7) * 1.5); c.scale(max(.02, sx), 1)
    bcard(c, i, t); c.restore()


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    stage(c, 0, t, -1)
    title2(c, 'Dr John Smith’s business card', 'at every rank.', 350, size=104, sub_size=100)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .8: pill(c, 370, 578, 'Intern: a sticky note.', GOLD, INK, 42, pop((t - .8) / .3))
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


SC = [(e_hook, 3.4)] + [(_rank(i), 3.0 if i < 4 else 3.7) for i in range(1, 5)] + [(cta2('Start with a sticky note.', 'Climb to ED Director.'), 3.8)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.1, "Doctor John Smith's business card, at every rank.", 3.2), (T[1] + .2, 'Resident. Home printed. Cut by hand.', 2.7), (T[2] + .2, 'Registrar. A real card. Spelled right.', 2.7),
         (T[3] + .2, 'Consultant. Thick. Embossed. Heavy.', 2.7), (T[4] + .2, 'E.D. Director. Gold. It just says Smith.', 3.4), (T[5] + .15, 'Start with a sticky note. Bedside Bay. Play free.', 3.4)]


def soundtrack(wav):
    import sound
    st = T[1:5]
    cues = [(.02, 'whoosh'), (.8, 'pop'), (1.5, 'ding')] + [(s - .2, 'riser') for s in st[3:]] + [(s, 'whoosh') for s in st] + [(s + .45, 'impact') for s in st]
    cues += [(s + .6, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + 1.0, 'cash') for s in st] + [(s + 2.0, 'tick') for s in st]
    cues += [(T[4] + 2.7, 'ding'), (T[5] - 1.0, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'upbeat', drop=T[1], lift=T[4], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.0), (0, 3.0), (1, 0.2), (1, 1.6), (2, 1.0), (2, 2.5), (3, 0.3), (3, 2.7), (4, 0.9), (4, 3.2), (5, 2.5)]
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
