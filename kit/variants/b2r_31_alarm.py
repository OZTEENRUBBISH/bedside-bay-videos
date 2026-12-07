"""Broke to Rich variant 31 — "Dr John Smith's alarm at every rank." The climb told through what wakes him up and when:
the clock by his bed rings in the middle of the frame, the sky in the window behind it gets lighter with every
promotion, and the career card climbs with every cut. Intern: 4:30 AM on a cracked phone on a crate, night outside.
Resident: 5:15 AM on a plastic clock on a pile of textbooks. Registrar: 6:00 AM on a clock radio, dawn. Consultant:
7:00 AM on a sunrise lamp, sunrise. ED Director: no alarm at all, full morning over the skyline.
The clocks, the times and the bank amounts after the $2,000 start are illustrative. No real brands. Music: bright.
Video: python3 b2r_31_alarm.py <out.mp4>     Preview: python3 b2r_31_alarm.py preview <sheet.jpg>
One frame: python3 b2r_31_alarm.py frame <scene> <t> <out.jpg>"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 850, 1236
CX, CY = 300, 1030                      # centre of the clock
WALL = [['#2a333f', '#171c24'], ['#1d4a47', '#0c2725'], ['#27508a', '#132a4d'], ['#6a4526', '#2a1a0c'], ['#f1e7d6', '#cdb892']]
TIME = ['4:30', '5:15', '6:00', '7:00', 'OFF']
NAME = ['', '5:15 AM. Plastic clock.', '6:00 AM. Clock radio.', '7:00 AM. Sunrise lamp.', 'No alarm. Ever.']
SKY = [['#05080f', '#0e1522'], ['#0b1530', '#2c3558'], ['#2b2a5e', '#c7648a', '#f3a66b'], ['#f08c4a', '#ffd28a'], ['#58b5f0', '#d6f0ff']]
FRAME = ['#414c59', '#2f6d68', '#e9edf1', '#3a2210', '#ffffff']


def window(c, i, t):
    x, y, w, h = 70, 560, 460, 330
    rr(c, x - 16, y - 16, w + 32, h + 32, 14, P('#000000', 70, blur=14)); rr(c, x - 16, y - 16, w + 32, h + 32, 14, P(FRAME[i]))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h)); c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), grad(0, y, 0, y + h, SKY[i]))
    if i < 2:
        for j in range(14 if i == 0 else 6):
            sx = x + 30 + (j * 97) % (w - 60); sy = y + 24 + (j * 61) % (h - 120)
            c.drawCircle(sx, sy, 4, P('#ffffff', 150 + 100 * math.sin(t * 3 + j)))
    if i == 0: c.drawCircle(x + 350, y + 90, 44, P('#dfe6f0')); c.drawCircle(x + 368, y + 78, 38, P(SKY[0][0]))
    if i == 1: c.drawOval(skia.Rect.MakeXYWH(x - 60, y + h - 50, w + 120, 120), P('#5a6a9a', 120, blur=30))
    if i == 2: c.drawCircle(x + 230, y + h + 40, 90, P('#ffd28a', 150, blur=40))
    if i == 3: c.drawCircle(x + 230, y + h - 10, 150, P('#fff0b8', 120, blur=40)); c.drawCircle(x + 230, y + h - 10, 96, P('#fff4cf'))
    if i == 4:
        c.drawCircle(x + 360, y + 80, 110, P('#fff7d6', 150, blur=40)); c.drawCircle(x + 360, y + 80, 50, P('#fff7d6'))
    if i >= 1:                                                                                       # rooftops, then the skyline
        hs = [[60, 90, 50, 80, 70, 100, 60], [70, 110, 60, 90, 120, 80, 70], [90, 150, 80, 120, 170, 100, 90], [120, 210, 150, 250, 180, 230, 140]][i - 1]
        col = ['#070c18', '#1b1838', '#5a2a1c', '#2f6f9f'][i - 1]
        for j, bh in enumerate(hs):
            bx = x + j * 68 - 4; rr(c, bx, y + h - bh, 62, bh + 10, 4, P(col))
            if i == 4:
                for q in range(int(bh // 44)): rr(c, bx + 12, y + h - bh + 16 + q * 40, 14, 18, 2, P('#bfe3fa')); rr(c, bx + 36, y + h - bh + 16 + q * 40, 14, 18, 2, P('#bfe3fa'))
    c.restore()
    c.drawLine(x + w / 2, y, x + w / 2, y + h, P(FRAME[i], stroke=12, cap=False)); c.drawLine(x, y + h * .5, x + w, y + h * .5, P(FRAME[i], stroke=12, cap=False))
    rr(c, x - 30, y + h + 12, w + 60, 22, 6, P(FRAME[i])); rr(c, x - 30, y + h + 30, w + 60, 8, 4, P('#000000', 50))
    if i == 4:                                                                                       # curtains tied back
        for sx, x0 in ((1, x - 30), (-1, x + w + 30)):
            p = skia.Path(); p.moveTo(x0, y - 30); p.lineTo(x0 + sx * 110, y - 30); p.quadTo(x0 + sx * 90, y + h * .5, x0 + sx * 20, y + h * .62); p.lineTo(x0 + sx * 50, y + h + 20); p.lineTo(x0, y + h + 20); p.close()
            c.drawPath(p, P('#c9a15a')); c.drawPath(p, P('#8a6412', 120, stroke=4))
        rr(c, x - 50, y - 44, w + 100, 18, 9, P(GOLD))


def stand(c, i):
    """What the clock sits on. Top edge at y=1130."""
    y = 1130
    if i == 0:                                                                                       # upturned crate
        rr(c, 110, y, 380, 120, 8, P('#8a6a44'))
        for j in range(3): rr(c, 110, y + 8 + j * 38, 380, 26, 4, P('#a9865a')); c.drawLine(120, y + 34 + j * 38, 480, y + 34 + j * 38, P('#5c4326', stroke=4, cap=False))
        for x in (130, 470): c.drawCircle(x, y + 20, 5, P('#3a2a16')); c.drawCircle(x, y + 96, 5, P('#3a2a16'))
    elif i == 1:                                                                                     # textbooks
        for j, (col, dx, wd) in enumerate((('#b0343a', 0, 400), ('#2f6fb0', 18, 370), ('#e3b04a', -10, 410))):
            by = y + j * 38; rr(c, 100 + dx, by, wd, 36, 6, P(col)); rr(c, 100 + dx + wd - 26, by + 4, 20, 28, 3, P('#f4f1ea')); rr(c, 130 + dx, by + 12, 120, 10, 4, P('#ffffff', 120))
    else:
        col, top, leg = [('#8fa7c4', '#b9cbe0', '#5b7083'), ('#4a2c14', '#6b4220', '#2a180a'), ('#f4f4f6', '#ffffff', GOLD)][i - 2]
        rr(c, 80, y, 440, 26, 8, P(top)); rr(c, 100, y + 26, 400, 90, 6, P(col))
        rr(c, 120, y + 44, 360, 54, 8, P('#000000', 30)); rr(c, 270, y + 64, 60, 14, 7, P(GOLD if i >= 3 else '#ffffff'))
        if i == 4:
            for q in range(4): c.drawLine(140 + q * 90, y + 30, 190 + q * 90, y + 110, P('#c9cdd6', 120, stroke=3))
        for x in (104, 478): rr(c, x, y + 116, 18, 30, 4, P(leg))


def clock(c, i, t, ring):
    """The thing that wakes him. ring = 0..1 how hard it is ringing."""
    sh = math.sin(t * 46) * 9 * ring
    if ring > 0 and i < 4:
        for j in range(3):
            d = (t * 1.6 + j / 3) % 1
            for sgn in (-1, 1):
                c.drawArc(skia.Rect.MakeXYWH(CX - 250 - d * 90, CY - 150 - d * 60, 500 + d * 180, 300 + d * 120), -40 if sgn > 0 else 140, 80, False, P(GOLD, 230 * (1 - d) * ring, stroke=12))
    c.save(); c.translate(CX + sh, CY); c.rotate(math.sin(t * 46) * 2.5 * ring)
    w, h = 430, 190
    rr(c, -w / 2, -h / 2 + 12, w, h, 30, P('#000000', 100, blur=16))
    led = ['#ff5a50', '#ff3b30', '#5ff0de', '#ffc46b', GOLD][i]
    if i == 0:                                                                                       # cracked phone, leaning on its side
        rr(c, -w / 2, -h / 2, w, h, 30, P('#2a2f38')); rr(c, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 18, P('#0b1017'))
        text(c, 'ALARM', -w / 2 + 40, -h / 2 + 50, 22, '#8a9bab', 900); text(c, 'AM', w / 2 - 34, 62, 32, led, 900, 'r')
        cr = skia.Path(); cr.moveTo(w / 2 - 20, -h / 2 + 18); cr.lineTo(120, -30); cr.lineTo(150, 10); cr.lineTo(90, 50); cr.lineTo(110, h / 2 - 16)
        cr.moveTo(120, -30); cr.lineTo(60, -60); cr.moveTo(150, 10); cr.lineTo(190, 30); c.drawPath(cr, P('#ffffff', 190, stroke=4))
        c.drawCircle(-w / 2 + 28, 0, 6, P('#3a424d'))
    elif i == 1:                                                                                     # cheap plastic clock
        rr(c, -w / 2, -h / 2, w, h, 34, P('#e9edf1')); rr(c, -130, -h / 2 - 16, 260, 28, 10, P('#c3cfda')); text(c, 'SNOOZE', 0, -h / 2 + 4, 18, '#5b7083', 900, 'c')
        rr(c, -w / 2 + 26, -h / 2 + 26, w - 52, h - 52, 14, P('#12080a')); text(c, 'AM', w / 2 - 44, 50, 30, led, 900, 'r')
        for x in (-150, 150): rr(c, x - 24, h / 2 - 6, 48, 18, 6, P('#c3cfda'))
    elif i == 2:                                                                                     # clock radio
        rr(c, -w / 2, -h / 2, w, h, 26, P('#234a7a')); rr(c, -w / 2, h / 2 - 50, w, 50, 26, P('#183658'))
        rr(c, -w / 2 + 110, -h / 2 + 24, w - 136, h - 60, 12, P('#06131f')); text(c, 'AM', w / 2 - 36, 40, 24, led, 900, 'r')
        for a in range(4):
            for b in range(5): c.drawCircle(-w / 2 + 30 + a * 20, -h / 2 + 40 + b * 22, 5, P('#0f2a43'))
        c.drawCircle(w / 2 - 36, h / 2 - 25, 14, P('#bcd3ee'))
    elif i == 3:                                                                                     # sunrise lamp
        c.drawCircle(0, -h / 2 + 40, 190, P('#ffd28a', 90 + 40 * math.sin(t * 3), blur=60))
        dome = skia.Path(); dome.addArc(skia.Rect.MakeXYWH(-150, -h / 2 - 120, 300, 320), 180, 180); dome.close(); c.drawPath(dome, grad(0, -h / 2 - 120, 0, -h / 2 + 40, ['#fff4cf', '#ffb85a']))
        rr(c, -w / 2, -h / 2 + 30, w, h - 30, 26, P('#7a4622')); rr(c, -w / 2, h / 2 - 40, w, 40, 20, P('#5c3216'))
        rr(c, -150, -h / 2 + 50, 300, 100, 12, P('#1a0f06')); text(c, 'AM', 136, 44, 24, led, 900, 'r')
    else:                                                                                            # no alarm
        rr(c, -w / 2, -h / 2, w, h, 30, P('#16181d')); rr(c, -w / 2, -h / 2, w, h, 30, P(GOLD, stroke=10))
        rr(c, -w / 2 + 30, -h / 2 + 30, w - 60, h - 60, 14, P('#0a0b0e')); text(c, 'ALARM', -w / 2 + 50, 10, 26, '#8a9bab', 900)
        for j in range(6):
            a = j * math.pi / 3 + t * 1.1; sparkle(c, math.cos(a) * 290, math.sin(a) * 170 - 10, 30 * abs(math.sin(t * 3 + j * 1.3)), 255, '#fff6d8')
    if i == 3: text(c, TIME[i], -20, 44, 88, led, 900, 'c')
    elif i == 2: text(c, TIME[i], 16, 40, 100, led, 900, 'c')
    elif i == 4: text(c, TIME[i], 60, 44, 120, led, 900, 'c')
    elif i == 0: text(c, TIME[i], -50, 56, 116, led, 900, 'c')
    else: text(c, TIME[i], -20, 52, 128, led, 900, 'c')
    c.restore()


def stage(c, i, t, ring=0.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, 1240, WALL[i]))
    c.drawRect(skia.Rect.MakeLTRB(0, 1236, W, H), P(['#2e2620', '#3a2f26', '#5a4632', '#2a180a', '#e6dccb'][i])); c.drawRect(skia.Rect.MakeXYWH(0, 1228, W, 12), P('#000000', 50))
    if i == 4: c.drawCircle(300, 760, 460, P('#fff7d6', 70, blur=120))
    window(c, i, t); stand(c, i)
    doctor(c, DX, FOOT, .74, OUT[i], t, la=10, ra=(-150 + math.sin(t * 6) * 12) if i == 4 else -12, mood='tired' if i < 2 else 'happy')
    if i < 2:                                                                                        # still half asleep
        for j in range(3):
            u = (t * .5 + j / 3) % 1; text(c, 'z', DX + 110 + u * 70, 800 - u * 110, 40 + u * 34, '#ffffff', 900, a=220 * (1 - u))
    clock(c, i, t, ring)


def badge(c, i, k=1.0):
    c.save(); c.translate(960, 190); c.scale(k, k); c.drawCircle(0, 0, 54, P(GOLD)); text(c, f'{i + 1}', -12, 16, 50, INK, 900, 'c'); text(c, '/5', 22, 16, 30, INK, 900, 'c'); c.restore()


def rng(t, d=1.3):
    return clamp(1 - (t - d) / .4) if t > .1 else 0


def e_hook(c, t):
    stage(c, 0, t, clamp(1 - (t - 2.2) / .5))
    title2(c, 'Dr John Smith’s alarm', 'at every rank.', 356, size=92, sub_size=92)
    hud(c, 0, 2000, 1); brand_bar(c)
    if t > .7: pill(c, 300, 1186, 'Intern: 4:30 AM', GOLD, INK, 44, pop((t - .7) / .3))
    if t > 1.5: badge(c, 0, pop((t - 1.5) / .35))


def _rank(i):
    def f(c, t):
        stage(c, i, t, rng(t) if i < 4 else 0)
        k = ease(t / .3); dark = '#ffffff' if i < 4 else INK
        title2(c, RANKS[i], NAME[i], 356, col=dark, top_col=GOLD if i < 4 else '#b9841f', dy=(1 - k) * -30, a=255 * k, shadow=.35 if i < 4 else 0, size=108, sub_size=78)
        up = clamp((t - .35) / .5)
        hud(c, i, lerp(BANK[i - 1], BANK[i], eio((t - .35) / 1.2)), i + up, bump=math.sin(up * math.pi)); brand_bar(c)
        if t > .25: badge(c, i, pop((t - .25) / .35))
        if i == 4 and t > 1.2: pill(c, 300, 1186, 'He wakes up when he wants.', INK, '#ffffff', 34, pop((t - 1.2) / .3))
    return f


SC = [(e_hook, 3.2)] + [(_rank(i), 2.7 if i < 4 else 3.3) for i in range(1, 5)] + [(cta2('Start at 4:30 AM.', 'Climb to no alarm at all.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, "Doctor John Smith's alarm, at every rank.", 2.8), (T[1] + .2, 'Resident. Five fifteen.', 2.3), (T[2] + .2, "Registrar. Six o'clock.", 2.3),
         (T[3] + .2, 'Consultant. Seven.', 2.3), (T[4] + .2, 'E.D. Director. No alarm.', 2.9), (T[5] + .15, 'Sleep in at the top. Bedside Bay. Play free.', 3.15)]


def soundtrack(wav):
    import sound
    st = T[1:5]
    cues = [(.02 + j * .22, 'beep') for j in range(4)] + [(.7, 'pop'), (1.5, 'ding')] + [(s - .2, 'whoosh') for s in st]
    cues += [(s + .12 + j * .2, 'beep') for s in st[:3] for j in range(3)] + [(s + .5, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .8, 'cash') for s in st]
    cues += [(T[4] + 1.2, 'pop'), (T[4] + 2.2, 'ding'), (T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'bright', drop=T[1], lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .12)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 0.5), (0, 2.6), (1, 0.4), (1, 2.3), (2, 2.3), (3, 2.3), (4, 0.6), (4, 3.0), (5, 2.5)]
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
