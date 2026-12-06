"""Broke to Rich variant 30 — "Dr John Smith's wallet at every rank." The climb told through what is in his wallet: it
opens in the middle of the frame while he stands beside it in that rank's outfit, and the career card climbs with every
cut. Intern: a grey fabric wallet with one bus ticket, one coin and a moth. Resident: two bills and a coffee stamp
card. Registrar: real leather and a real card. Consultant: thick, bills fanning out, barely closes. ED Director: black
with gold corners and the gold card.
The wallets and the bank amounts after the $2,000 start are illustrative. No real brands. Music: upbeat.
Video: python3 b2r_30_wallet.py <out.mp4>     Preview: python3 b2r_30_wallet.py preview <sheet.jpg>
One frame: python3 b2r_30_wallet.py frame <scene> <t> <out.jpg>"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 915, 1236
WX, WY = 362, 850                      # centre of the wallet
BG = [['#2f3640', '#14181e'], ['#14564f', '#082b28'], ['#1b4a82', '#0b2140'], ['#4a2f18', '#1a1008'], ['#2a1a55', '#7a3a6c', '#f0946a']]
GLOW = ['#9fb2c2', TEAL, '#6ab0ff', '#e3b04a', GOLD]
BODY = ['#8d9499', '#9a7650', '#234a7a', '#7a4622', '#16181d']
BODY_D = ['#72797e', '#7d5d3c', '#183658', '#5c3216', '#0a0b0e']
NBILL = [0, 2, 4, 7, 10]
NAME = ['One bus ticket. One coin.', 'Two bills. A coffee card.', 'Real leather. A real card.', 'Thick. Barely shuts.', 'The gold card.']
BILL, BILL_D = '#7fc48c', '#3f8a52'


def bill(c, x, y, ang, w=300, h=150):
    c.save(); c.translate(x, y); c.rotate(ang)
    rr(c, -w / 2, -h / 2, w, h, 10, P(BILL)); rr(c, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 6, P(BILL_D, stroke=4))
    c.drawCircle(0, 0, 38, P(BILL_D)); text(c, '$', 0, 20, 56, '#e6f6e6', 900, 'c')
    c.restore()


def card(c, x, y, w, h, cols, ang=0, chip=True, label=None):
    c.save(); c.translate(x, y); c.rotate(ang)
    rr(c, -w / 2, -h / 2 + 5, w, h, 16, P('#000000', 70, blur=6)); rr(c, -w / 2, -h / 2, w, h, 16, grad(-w / 2, -h / 2, w / 2, h / 2, cols))
    if chip: rr(c, -w / 2 + 22, -h / 2 + 30, 46, 36, 8, P('#ffe9a8')); rr(c, -w / 2 + 22, -h / 2 + 30, 46, 36, 8, P('#8a6412', 140, stroke=3))
    if label: text(c, label, w / 2 - 18, -h / 2 + 46, 22, '#ffffff', 900, 'r', a=230)
    c.restore()


def moth(c, x, y, t):
    f = .35 + .65 * abs(math.sin(t * 16))
    for sx in (-1, 1):
        w = skia.Path(); w.moveTo(x, y); w.quadTo(x + sx * 46 * f, y - 44, x + sx * 52 * f, y - 4); w.quadTo(x + sx * 40 * f, y + 30, x, y + 10); w.close()
        c.drawPath(w, P('#c9c2b6')); c.drawPath(w, P('#8a8378', stroke=3))
    c.drawOval(skia.Rect.MakeXYWH(x - 7, y - 16, 14, 36), P('#6b655c'))


def coin(c, x, y, r=34):
    c.drawCircle(x, y + 4, r, P('#000000', 70, blur=5)); c.drawCircle(x, y, r, P('#c9a24a')); c.drawCircle(x, y, r - 7, P('#e3c069')); text(c, '1', x, y + 15, 40, '#8a6412', 900, 'c')


def wallet(c, i, t, k):
    """Open bifold seen from the front; k = 0..1 opening / contents rising."""
    c.save(); c.translate(WX, WY + math.sin(t * 2.2) * 5); c.rotate(-4); s = (.2 + .8 * pop(k)) * 1.14; c.scale(s, s)
    w, h = 600, 330; top = -h / 2
    rise = ease((k - .35) / .65)
    n = NBILL[i]                                                                                     # bills, behind the body, peeking out of the top
    for j in range(n):
        u = (j + .5) / n - .5
        bill(c, u * (150 + n * 22), top + 96 - rise * (150 + (j % 2) * 16) + abs(u) * 60, u * (10 + n * 2.4))
    rr(c, -w / 2, top + 16, w, h, 40, P('#000000', 110, blur=22))
    rr(c, -w / 2, top, w, h, 40, P(BODY[i]))
    rr(c, -w / 2, top + h * .5, w, h * .5, 40, P(BODY_D[i], 120))
    c.drawLine(0, top + 6, 0, top + h - 6, P('#000000', 70, stroke=6, cap=False))                     # fold
    if i >= 2:                                                                                       # stitching
        st = P('#e6c58f' if i != 2 else '#bcd3ee', 210, stroke=4, cap=False)
        st.setPathEffect(skia.DashPathEffect.Make([14, 10], 0))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 + 16, top + 16, w - 32, h - 32), 28, 28), st)
    else:                                                                                            # worn fabric: weave lines, a patch
        for j in range(1, 8): c.drawLine(-w / 2 + 20, top + j * 40, w / 2 - 20, top + j * 40, P('#000000', 16, stroke=3, cap=False))
        if i == 0:
            c.save(); c.rotate(8, 190, top + 250); rr(c, 150, top + 220, 90, 70, 6, P('#b7a98f')); rr(c, 150, top + 220, 90, 70, 6, P('#5b5346', 200, stroke=3)); c.restore()
            rr(c, -w / 2 + 6, top + 120, 22, 90, 6, P('#5e6469'))                                     # hook-and-loop strip
    # left half: what he carries
    if i == 0:
        c.save(); c.rotate(-7, -160, top + 60); rr(c, -262, top + 20 - rise * 44, 204, 120, 8, P('#f3ead2')); rr(c, -262, top + 20 - rise * 44, 204, 120, 8, P('#b7a98f', stroke=3))
        text(c, 'BUS', -246, top + 66 - rise * 44, 38, '#5b5346', 900); text(c, '1 RIDE', -246, top + 100 - rise * 44, 26, '#8a7f6b', 900); c.restore()
    elif i == 1:
        c.save(); c.rotate(-5, -160, top + 60); y = top + 14 - rise * 40
        rr(c, -264, y, 212, 126, 10, P('#fdf6e3')); rr(c, -264, y, 212, 126, 10, P('#8a5a2c', stroke=3)); text(c, 'COFFEE CARD', -158, y + 34, 22, '#8a5a2c', 900, 'c')
        for q in range(10):
            cx, cy = -240 + (q % 5) * 41, y + 62 + (q // 5) * 36
            c.drawCircle(cx, cy, 13, P('#8a5a2c', 255 if q < 9 else 60, stroke=0 if q < 9 else 3))
        c.restore()
    elif i == 2:
        card(c, -158, top + 70 - rise * 36, 214, 132, ['#3a8fd6', '#1d4f8a'], -3, label='DEBIT')
    elif i == 3:
        card(c, -150, top + 44 - rise * 46, 214, 132, ['#e9edf1', '#8a9bab'], 4)
        card(c, -166, top + 84 - rise * 34, 214, 132, ['#3a8fd6', '#1d4f8a'], -3, label='DEBIT')
    else:
        card(c, -146, top + 30 - rise * 30, 214, 132, ['#e9edf1', '#8a9bab'], 5)
        card(c, -160, top + 62 - rise * 66, 222, 138, ['#fff0b8', '#f5b83d', '#b9841f'], -4)
        text(c, 'GOLD', -84, top + 34 - rise * 66, 26, '#7a5a10', 900, 'r')
    rr(c, -w / 2 + 22, top + 130, w / 2 - 40, h - 152, 22, P(BODY_D[i]))                               # the pocket in front of the cards
    c.drawLine(-w / 2 + 30, top + 132, -22, top + 132, P('#ffffff', 50, stroke=4, cap=False))
    if i == 4: text(c, 'J. S.', -160, top + 262, 44, GOLD, 900, 'c')
    if i == 0: coin(c, -110, top + 240)
    # right half: his ID behind a clear window
    rr(c, 26, top + 34, 250, 172, 16, P('#f4f7fa')); rr(c, 26, top + 34, 250, 172, 16, P('#000000', 70, stroke=4))
    hx, hy = 82, top + 98
    c.drawCircle(hx, hy, 36, P(SKIN)); hp = skia.Path(); hp.addArc(skia.Rect.MakeXYWH(hx - 38, hy - 42, 76, 60), 180, 180); hp.close(); c.drawPath(hp, P(HAIR))
    rr(c, hx - 34, hy + 40, 68, 30, 12, P([ '#8fbdb6', '#17a394', '#2f8f9d', '#ffffff', '#25303d'][i])); rr(c, hx - 34, hy + 40, 68, 30, 12, P('#000000', 40, stroke=3))
    text(c, 'DR JOHN SMITH', 132, top + 76, 17, '#5b7083', 900)
    text(c, RANKS[i], 132, top + 116, min(34, 34 * 132 / tw(RANKS[i], 34, 900)), INK, 900)
    rr(c, 132, top + 136, 120, 12, 6, P(GOLD if i == 4 else TEAL)); rr(c, 132, top + 160, 84, 10, 5, P('#c9d2da'))
    c.drawLine(40, top + 44, 110, top + 44, P('#ffffff', 170, stroke=5))
    rr(c, 26, top + 232, 250, 70, 18, P(BODY_D[i])); c.drawLine(34, top + 234, 268, top + 234, P('#ffffff', 50, stroke=4, cap=False))
    if i == 4:                                                                                       # gold corners
        for sx in (-1, 1):
            for sy in (-1, 1):
                g = skia.Path(); x0, y0 = sx * w / 2, top + (h if sy > 0 else 0)
                g.moveTo(x0 - sx * 70, y0); g.quadTo(x0, y0, x0, y0 - sy * 70); g.lineTo(x0 - sx * 22, y0 - sy * 22); g.close(); c.drawPath(g, P(GOLD))
        for j in range(7):
            a = j * 2 * math.pi / 7 + t * 1.1; sparkle(c, math.cos(a) * 360, math.sin(a) * 250 - 40, 34 * abs(math.sin(t * 3 + j * 1.3)), 255, '#fff6d8')
    c.restore()
    if i == 0 and k > .5:                                                                            # the moth leaves
        u = (t * .45) % 1.0
        moth(c, WX + 60 + u * 250 + math.sin(t * 5) * 30, WY - 190 - u * 150 + math.cos(t * 4) * 18, t)


def stage(c, i, t, k=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, BG[i]))
    for j in range(9):
        a = j * math.pi / 4.5 + t * .12; p = skia.Path(); p.moveTo(WX, WY)
        p.lineTo(WX + math.cos(a) * 1500, WY + math.sin(a) * 1500); p.lineTo(WX + math.cos(a + .2) * 1500, WY + math.sin(a + .2) * 1500); p.close()
        c.drawPath(p, P('#ffffff', 9 if i < 4 else 16))
    c.drawCircle(WX, WY, 420, P(GLOW[i], 60 if i < 4 else 90, blur=110))
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 70))
    doctor(c, DX, FOOT, .74, OUT[i], t, la=10, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else -12, mood='tired' if i == 0 else ('ok' if i == 1 else 'happy'))
    wallet(c, i, t, k)


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def e_hook(c, t):
    stage(c, 0, t, clamp((t + .3) / .9))
    title2(c, 'Dr John Smith’s wallet', 'at every rank.', 356, size=92, sub_size=92)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .8: pill(c, 372, 1150, 'Intern: one bus ticket', GOLD, INK, 40, pop((t - .8) / .3))
    if t > 1.5: badge(c, 0, pop((t - 1.5) / .35))


def _rank(i):
    def f(c, t):
        stage(c, i, t, clamp(t / .8))
        k = ease(t / .3)
        title2(c, RANKS[i], NAME[i], 356, dy=(1 - k) * -30, a=255 * k, size=108, sub_size=74)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .25: badge(c, i, pop((t - .25) / .35))
    return f


SC = [(e_hook, 3.0)] + [(_rank(i), 2.7 if i < 4 else 3.3) for i in range(1, 5)] + [(cta2('Start with a bus ticket.', 'Climb to ED Director.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, "Doctor John Smith's wallet, at every rank.", 2.7), (T[1] + .2, 'Resident. Two bills and a coffee card.', 2.35), (T[2] + .2, 'Registrar. Real leather.', 2.3),
         (T[3] + .2, 'Consultant. It barely shuts.', 2.3), (T[4] + .2, 'E.D. Director. The gold card.', 2.9), (T[5] + .15, 'Start with a bus ticket. Bedside Bay. Play free.', 3.15)]


def soundtrack(wav):
    import sound
    st = T[1:5]
    cues = [(.02, 'whoosh'), (.35, 'pop'), (.8, 'pop'), (1.5, 'ding'), (2.2, 'tick'), (2.5, 'tick')] + [(s - .2, 'whoosh') for s in st] + [(s + .2, 'pop') for s in st]
    cues += [(s + .5, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .75, 'cash') for s in st] + [(s + 1.5, 'cash') for s in st[2:]]
    cues += [(T[4] + 2.2, 'ding'), (T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'upbeat', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 0.5), (0, 2.4), (1, 0.3), (1, 2.3), (2, 2.3), (3, 2.3), (4, 0.6), (4, 3.0), (5, 2.5)]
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
