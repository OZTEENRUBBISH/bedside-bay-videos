"""Broke to Rich variant 25 — "The broke Intern looks in the mirror." A new treatment: the real Dr John Smith never
leaves his bare Day 1 room, but the cheap standing mirror beside him shows who he is going to be. A shine sweeps the
glass on every cut and the reflection is promoted: Resident (1 promotion away), Registrar (2), Consultant (3), then the
ED Director in a suit and gold watch (4), with the world behind the reflection upgrading too. The career card shows the
reflection's rank. Ends "Same doctor." and the Play free card.
The bank amounts after the $2,000 start are illustrative. Music: upbeat.
Video: python3 b2r_25_mirror.py <out.mp4>     Preview: python3 b2r_25_mirror.py preview <sheet.jpg>
One frame: python3 b2r_25_mirror.py frame <scene> <t> <out.jpg>"""
from common import *
from fullgame_02 import BANK, OUT

MX, MY, MW, MH = 64, 524, 540, 690          # mirror frame
IN = 24                                     # frame thickness
DX, FOOT = 846, 1218                        # the real Intern
RX, RFOOT = MX + MW / 2, MY + MH - 26       # the reflection
AWAY = ['', '1 promotion away.', '2 promotions away.', '3 promotions away.', '4 promotions away.']


def _glass(c, i, t):
    """What the mirror shows for rank i (drawn inside the clipped glass)."""
    x0, y0, w, h = MX + IN, MY + IN, MW - 2 * IN, MH - 2 * IN
    if i == 0:
        c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), grad(0, y0, 0, y0 + h, ['#3a4553', '#262e39']))
        c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h - 70, w, 70), P('#3a302a'))
    elif i == 1:      # the ER
        c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), grad(0, y0, 0, y0 + h, ['#e3f2f5', '#c6e2e8']))
        for k in range(3): rr(c, x0 + k * 40 - 6, y0 + 20, 44, h, 20, P('#35a39a' if k % 2 == 0 else '#2b8f87'))
        c.drawRect(skia.Rect.MakeXYWH(x0, y0 + 330, w, 12), P('#9fd4cf')); c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h - 70, w, 70), P('#aecbd4'))
        rr(c, x0 + 330, y0 + 60, 140, 100, 14, P('#0b1218'))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x0 + 338, y0 + 68, 124, 84)); scenes._ecg(c, x0 + 338, x0 + 462, y0 + 112, t, '#3ee08a', amp=26, w=4, speed=160, period=120); c.restore()
    elif i == 2:      # the operating theatre
        c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), grad(0, y0, 0, y0 + h, ['#10424d', '#07222a']))
        for k in range(6): c.drawLine(x0 + k * 98, y0, x0 + k * 98, y0 + h, P('#ffffff', 12, stroke=3))
        lx = x0 + w / 2; cone = skia.Path(); cone.moveTo(lx - 110, y0 + 70); cone.lineTo(lx + 110, y0 + 70); cone.lineTo(lx + 230, y0 + h); cone.lineTo(lx - 230, y0 + h); cone.close(); c.drawPath(cone, P('#c9f6fb', 30))
        c.drawOval(skia.Rect.MakeXYWH(lx - 124, y0 + 20, 248, 76), P('#c7d6de')); c.drawOval(skia.Rect.MakeXYWH(lx - 104, y0 + 36, 208, 52), P('#f3fdff'))
        c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h - 70, w, 70), P('#0a2c34'))
    elif i == 3:      # his own office
        c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), grad(0, y0, 0, y0 + h, ['#1d564d', '#0b2622']))
        rr(c, x0 + 300, y0 + 50, 170, 124, 8, P(GOLD)); rr(c, x0 + 312, y0 + 62, 146, 100, 4, P('#fdf9ee')); text(c, 'DIPLOMA', x0 + 385, y0 + 100, 22, INK, 900, 'c')
        c.drawLine(x0 + 340, y0 + 124, x0 + 430, y0 + 124, P('#9aa7b2', stroke=5)); c.drawCircle(x0 + 436, y0 + 146, 9, P('#e5484d'))
        c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h - 70, w, 70), P('#5a3319'))
    else:             # the mansion at sunset
        c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), grad(0, y0, 0, y0 + h - 60, ['#272b73', '#8a4a94', '#f2707a', '#ffc37d']))
        c.drawCircle(x0 + 370, y0 + 400, 150, P('#ffe2a6', 90, blur=50)); c.drawCircle(x0 + 370, y0 + 400, 80, P('#fff0c4'))
        rr(c, x0 + 250, y0 + 400, 260, 180, 6, P('#f4f0e8')); c.drawRect(skia.Rect.MakeXYWH(x0 + 236, y0 + 386, 288, 20), P('#34414f'))
        for wx in (x0 + 280, x0 + 400): rr(c, wx, y0 + 430, 80, 100, 4, P('#ffd98a'))
        c.drawRect(skia.Rect.MakeXYWH(x0, y0 + h - 70, w, 70), grad(0, y0 + h - 70, 0, y0 + h, ['#2e9f6b', '#1c7a50']))
        for k in range(7):
            q = (t * .45 + k * .137) % 1; cx = x0 + (k * 151 + 60) % w; cy = y0 + q * h
            c.drawCircle(cx, cy, 18, P(GOLD, 230 * (1 - q * .5))); c.drawCircle(cx, cy, 11, P('#ffd774', 230 * (1 - q * .5)))


def mirror(c, i, t, sweep=True):
    gold = i == 4
    if gold: rr(c, MX - 20, MY - 20, MW + 40, MH + 40, 60, P(GOLD, 120 + 40 * math.sin(t * 4), blur=40))
    rr(c, MX + 8, MY + 14, MW, MH, 44, P('#000000', 110, blur=24))
    for fx in (MX + 70, MX + MW - 100): rr(c, fx, MY + MH - 10, 30, 56, 8, P('#4a321e'))          # feet
    rr(c, MX, MY, MW, MH, 44, grad(MX, MY, MX + MW, MY + MH, ['#8a6238', '#5d3f22']))
    clip = skia.Path(); clip.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(MX + IN, MY + IN, MW - 2 * IN, MH - 2 * IN), 26, 26))
    c.save(); c.clipPath(clip, doAntiAlias=True)
    _glass(c, i, t)
    k = pop(t / .4) if (sweep and i) else 1
    c.save(); c.translate(RX, RFOOT); c.scale(k, k)
    doctor(c, 0, 0, .98, OUT[i], t, la=10, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else (-14 if i else -7), mood='tired' if i == 0 else 'happy', flip=True)
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(MX, MY, MW, MH), P('#bfe9f2', 26))                                # glass tint
    for off, wd in ((0, 70), (110, 26)):                                                           # fixed reflections
        g = skia.Path(); g.moveTo(MX + 60 + off, MY); g.lineTo(MX + 60 + off + wd, MY); g.lineTo(MX - 80 + off + wd, MY + 330); g.lineTo(MX - 80 + off, MY + 330); g.close(); c.drawPath(g, P('#ffffff', 34))
    if sweep and i and t < .55:                                                                    # the shine that changes him
        u = t / .55; sx = MX - 260 + u * (MW + 520)
        g = skia.Path(); g.moveTo(sx, MY); g.lineTo(sx + 170, MY); g.lineTo(sx - 110, MY + MH); g.lineTo(sx - 280, MY + MH); g.close(); c.drawPath(g, P('#ffffff', 230 * (1 - u * .5)))
    c.restore()
    rr(c, MX + IN, MY + IN, MW - 2 * IN, MH - 2 * IN, 26, P('#3d2914', stroke=6))
    c.save(); c.rotate(-32, MX + 40, MY + 40); rr(c, MX - 20, MY + 24, 130, 34, 4, P('#d9c39a', 235)); c.restore()     # tape on the corner
    if gold:
        for j in range(6):
            a = j * math.pi / 3 + t * 1.2; sparkle(c, MX + MW / 2 + math.cos(a) * (MW / 2 + 6), MY + MH / 2 + math.sin(a) * (MH / 2 + 6), 34 * abs(math.sin(t * 3 + j)), 255, '#fff6d8')


def room(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, 1200, ['#2a333f', '#1b212a']))
    c.drawRect(skia.Rect.MakeXYWH(0, 1150, W, H - 1150), P('#2e2620'))
    for k in range(6): c.drawLine(0, 1190 + k * 130, W, 1190 + k * 130, P('#241d18', stroke=4))
    c.drawRect(skia.Rect.MakeXYWH(0, 1136, W, 16), P('#39424e'))
    cr = skia.Path(); cr.moveTo(1030, 560); cr.lineTo(1000, 640); cr.lineTo(1035, 700); cr.lineTo(1010, 780); c.drawPath(cr, P('#141a21', stroke=5))
    ang = math.sin(t * 1.7) * 6
    c.save(); c.translate(690, 0); c.rotate(ang); c.drawLine(0, 0, 0, 540, P('#11161c', stroke=6)); rr(c, -14, 536, 28, 26, 5, P('#555f6b'))
    c.drawCircle(0, 586, 150, P('#ffe7a0', 46 + 10 * math.sin(t * 9), blur=60)); c.drawCircle(0, 586, 28, P('#fff0b8')); c.restore()
    cup = skia.Path(); cup.moveTo(968, 1108); cup.lineTo(1048, 1108); cup.lineTo(1036, 1190); cup.lineTo(980, 1190); cup.close()                    # instant noodles
    c.drawPath(cup, P('#f4f1ea')); rr(c, 962, 1098, 92, 16, 7, P('#e3ded3')); rr(c, 974, 1130, 68, 30, 2, P('#d64545'))


def scene(c, i, t, sweep=True, mood='tired'):
    room(c, t); mirror(c, i, t, sweep)
    doctor(c, DX, FOOT, 1.0, 'intern', t, la=7, ra=-7, mood=mood)


def e_hook(c, t):
    scene(c, 0, t, sweep=False)
    title2(c, 'The broke Intern', 'looks in the mirror.', 356, size=96, sub_size=84)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .5: pill(c, DX, 1244 - 720, 'Day 1', GOLD, INK, 40, pop((t - .5) / .3))
    if t > 1.5:
        k = pop((t - 1.5) / .35); c.save(); c.translate(RX, MY + 16); c.scale(k, k); c.drawCircle(0, 4, 54, P('#000000', 90, blur=10)); c.drawCircle(0, 0, 50, P(GOLD)); text(c, '?', 0, 25, 72, INK, 900, 'c'); c.restore()


def _rank(i):
    def f(c, t):
        late = i == 4 and t > 1.7
        scene(c, i, t, mood='ok' if late else 'tired')
        k = ease(t / .3)
        top = ('He sees the ' if i == 4 else 'He sees a ') + RANKS[i] + '.'
        title2(c, top, AWAY[i], 356, dy=(1 - k) * -30, a=255 * k, size=92, sub_size=76)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .3: pill(c, RX, MY + MH + 2, 'In the mirror: ' + RANKS[i], GOLD if i == 4 else TEAL, INK if i == 4 else '#ffffff', 36, pop((t - .3) / .3))
        if late: pill(c, DX, 1244 - 720, 'Same doctor.', GOLD, INK, 44, pop((t - 1.7) / .35))
        else: pill(c, DX, 1244 - 720, 'Day 1', '#ffffff', INK, 36)
    return f


SC = [(e_hook, 3.0)] + [(_rank(i), 2.7 if i < 4 else 3.3) for i in range(1, 5)] + [(cta2('Start as the broke Intern.', 'Become the doctor in the mirror.'), 3.4)]

VOICE = [(0.15, 'The broke intern looks in the mirror.', 2.7), (3.2, 'He sees a Resident.', 2.3), (5.9, 'Then a Registrar.', 2.3),
         (8.6, 'Then a Consultant.', 2.3), (11.3, 'Then the E.D. Director. Same doctor.', 2.9), (14.55, 'Be the doctor in the mirror. Bedside Bay. Play free.', 3.1)]


def soundtrack(wav):
    import sound
    st = [3.0, 5.7, 8.4, 11.1]
    cues = [(.05, 'pop'), (.5, 'pop'), (1.5, 'beep'), (1.9, 'riser')] + [(s - .05, 'whoosh') for s in st] + [(s + .4, 'ding') for s in st]
    cues += [(s + .55, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .9, 'cash') for s in st[1:]]
    cues += [(12.8, 'pop'), (13.3, 'riser'), (14.4, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=3.0, lift=11.1, cta=14.4, cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i == 5: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 2.4), (1, 0.2), (1, 2.3), (2, 2.3), (3, 2.3), (4, 0.6), (4, 3.0), (5, 2.5)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 5)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
