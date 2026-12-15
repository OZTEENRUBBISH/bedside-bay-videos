"""Broke to Rich variant 37 — "Rich doctor: loading..." The climb as a loading bar. One screen that never cuts away:
a big percentage and a progress bar creep up from 0%, an install checklist ticks off one line per rank (Intern:
mattress on the floor, Resident: a real bed, Registrar: first car, Consultant: house keys, ED Director: the mansion),
Dr John Smith changes outfit beside it at 25, 50 and 75%, and the career card climbs. Then the gag every loading bar
has: it races to 99% and sticks ("99%. One more shift.") before it finishes on ED Director with money raining.
A different treatment from the "one thing at every rank" cuts.
The checklist items and the bank amounts after the $2,000 start are illustrative. No real brands. Music: upbeat.
Video: python3 b2r_37_loading.py <out.mp4>     Preview: python3 b2r_37_loading.py preview <sheet.jpg>
One frame: ... frame <scene> <t> <out.jpg>     Voice check: ... phonemes"""
from common import *
from fullgame_02 import BANK, OUT

DX, FOOT = 835, 1236
BG = [['#2a333f', '#12161c'], ['#0f5f58', '#08302d'], ['#1d4f8a', '#0c2444'], ['#5a3a1a', '#1f1408'], ['#3a1f66', '#8a3f6f', '#f0946a']]
GLOW = ['#9fb2c2', TEAL, '#6ab0ff', '#e3b04a', GOLD]
ITEM = ['Mattress on the floor', 'A real bed', 'First car', 'House keys', 'The mansion']
STATUS = ['Installing: a real bed…', 'Installing: first car…', 'Installing: house keys…', 'Installing: the mansion…', 'Almost there…', 'Complete.']
DUR = [2.9, 2.6, 2.6, 2.6, 2.8, 3.0]       # hook, Resident, Registrar, Consultant, stuck at 99, ED Director
CTA = 3.4
T = [sum(DUR[:i]) for i in range(len(DUR) + 1)]


def pct(i, t):
    """Percentage shown in scene i at local time t."""
    if i == 0: return 12 * eio(t / 2.9)
    if i in (1, 2, 3):
        base = (12, 30, 55)[i - 1]; hit = 25 * i
        return lerp(base, hit, ease(t / .45)) + 5 * clamp((t - .45) / 2.2)
    if i == 4: return lerp(80, 99, ease(t / .8))
    return 100


def bar(c, p, t, stuck=False, done=False):
    x, y, w, h = 60, 556, 960, 76
    sh = math.sin(t * 46) * 7 if stuck else 0
    c.save(); c.translate(sh, 0)
    rr(c, x, y + 8, w, h, h / 2, P('#000000', 90, blur=16)); rr(c, x, y, w, h, h / 2, P('#ffffff', 46)); rr(c, x, y, w, h, h / 2, P('#ffffff', 150, stroke=5))
    fw = max(h, (w - 12) * p / 100)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 6, y + 6, fw, h - 12), (h - 12) / 2, (h - 12) / 2), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), grad(x, 0, x + w, 0, ['#ffd774', GOLD] if done else ['#1cd3bf', TEAL_D]))
    for j in range(-2, 30):                                                         # moving stripes
        sx = x + j * 56 + (t * 90) % 56; q = skia.Path(); q.moveTo(sx, y + h); q.lineTo(sx + 30, y); q.lineTo(sx + 54, y); q.lineTo(sx + 24, y + h); q.close()
        c.drawPath(q, P('#ffffff', 46))
    c.restore()
    for k in (25, 50, 75): c.drawLine(x + 6 + (w - 12) * k / 100, y + 14, x + 6 + (w - 12) * k / 100, y + h - 14, P('#ffffff', 120, stroke=4, cap=False))
    c.restore()


def checklist(c, i, t, stuck=False):
    """Five install rows; rows up to i are ticked (row i pops at local t=.3), the next one shows a spinner."""
    for j in range(5):
        y = 836 + j * 82; done = j < i or (j == i and t > .3) ; cur = (j == i + 1) or (j == i and not done)
        if stuck: cur = j == 4
        a = 255 if (done or cur) else 120
        rr(c, 50, y, 580, 70, 22, P('#000000', 70 if (done or cur) else 40))
        if done:
            k = pop((t - .3) / .3) if j == i else 1
            c.save(); c.translate(94, y + 35); c.scale(k, k); c.drawCircle(0, 0, 24, P(GOLD if j == 4 else TEAL)); check(c, 0, 1, 11, '#ffffff' if j < 4 else INK, 6); c.restore()
        elif cur:
            c.drawCircle(94, y + 35, 22, P('#ffffff', 60, stroke=6)); c.drawArc(skia.Rect.MakeXYWH(72, y + 13, 44, 44), (t * 420) % 360, 100, False, P('#ffffff', stroke=6))
        else:
            c.drawCircle(94, y + 35, 22, P('#ffffff', 70, stroke=6))
        text(c, RANKS[j].upper(), 136, y + 28, 20, GOLD if (done or cur) else '#ffffff', 900, a=a)
        text(c, ITEM[j], 136, y + 60, 33, '#ffffff', 800, a=a)


def money(c, t):
    for j in range(22):
        x = (j * 197 + 60) % W; sp = 520 + (j * 53) % 260; y = ((t * sp + j * 211) % 1500) - 80
        if y > 1230: continue
        c.save(); c.translate(x, y); c.rotate(math.sin(t * 3 + j) * 28)
        rr(c, -46, -24, 92, 48, 8, P('#2fae6b')); rr(c, -46, -24, 92, 48, 8, P('#e9fff2', 200, stroke=4)); c.drawCircle(0, 0, 13, P('#e9fff2')); text(c, '$', 0, 9, 24, '#1d7a48', 900, 'c')
        c.restore()


def stage(c, i, t, gt):
    """i = scene 0..5, t = local time, gt = time since the start of the video (for continuous motion)."""
    r = min(i, 3) if i < 5 else 4                                                   # rank on screen
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, BG[r]))
    for j in range(9):
        a = j * math.pi / 4.5 + gt * .12; p = skia.Path(); p.moveTo(DX, 900)
        p.lineTo(DX + math.cos(a) * 1700, 900 + math.sin(a) * 1700); p.lineTo(DX + math.cos(a + .2) * 1700, 900 + math.sin(a + .2) * 1700); p.close()
        c.drawPath(p, P('#ffffff', 9 if r < 4 else 18))
    c.drawCircle(DX, 930, 330, P(GLOW[r], 70 if r < 4 else 110, blur=110))
    c.drawRect(skia.Rect.MakeLTRB(0, 1206, W, H), grad(0, 1206, 0, H, ['#000000', '#000000'], 70))
    if i == 5:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 640, W, 1240)); money(c, gt); c.restore()      # bills fall out from under the bar, clear of the headline
    mood = 'tired' if (r == 0 or i == 4) else ('happy' if r >= 3 else 'ok')
    ra = (-150 + math.sin(gt * 7) * 14) if i == 5 else -12
    doctor(c, DX, FOOT, .92, OUT[r], gt, la=10, ra=ra, mood=mood)
    p = pct(i, t)
    # headline
    if i == 0: title2(c, 'Rich doctor:', 'loading' + '.' * (1 + int(gt * 2.5) % 3), 356, size=104, sub_size=104)
    elif i == 4: title2(c, 'Stuck at 99%.', 'One more shift.', 356, size=104, sub_size=92, top_col='#ff8a8a')
    elif i == 5: title2(c, 'ED Director.', 'Loaded.', 356, size=112, sub_size=104, dy=(1 - ease(t / .3)) * -30)
    else: title2(c, RANKS[i] + '.', ITEM[i] + '.', 356, size=112, sub_size=84, dy=(1 - ease(t / .3)) * -30, a=255 * ease(t / .3))
    bar(c, p, gt, stuck=(i == 4 and t > .8), done=i == 5)
    # big percentage + status
    bump = 1 + .12 * math.sin(clamp(t / .4) * math.pi) if i in (1, 2, 3, 5) else 1
    c.save(); c.translate(56, 806); c.scale(bump, bump)
    text(c, f'{int(p)}%', 0, 0, 132, GOLD if i == 5 else '#ffffff', 900, shadow=.4); c.restore()
    st = STATUS[min(i, 3)] if i < 4 else STATUS[i]
    if i == 4 and t < .8: st = STATUS[3]
    text(c, st, 64, 680, 36, '#ffffff', 800, a=230, shadow=.3)
    checklist(c, r if i != 4 else 3, t if i != 4 else 9, stuck=i == 4)
    if i == 5:
        for j in range(6):
            a = j * 2 * math.pi / 6 + gt; sparkle(c, DX + math.cos(a) * 210, 880 + math.sin(a) * 260, 30 * abs(math.sin(gt * 3 + j * 1.3)), 255, '#fff6d8')
    up = clamp((t - .35) / .5) if i in (1, 2, 3, 5) else 0
    ri = r; prev = max(ri - 1, 0)
    bank = BANK[ri] if i in (0, 4) else lerp(BANK[prev], BANK[ri], eio((t - .35) / 1.2))
    prog = ri + 1 if i in (0, 4) else ri + up
    hud(c, ri, bank, prog, bump=math.sin(up * math.pi)); brand_bar(c)


def _sc(i):
    def f(c, t):
        stage(c, i, t, T[i] + t)
        if i in (1, 2, 3): flash(c, t, .14)
        if i == 5: flash(c, t, .3)
    return f


SC = [(_sc(i), DUR[i]) for i in range(6)] + [(cta2('Your career is loading.', 'Start as the Intern.'), CTA)]
TT = T + [T[6] + CTA]

VOICE = [(.15, 'Rich doctor. Loading.', 2.5), (T[1] + .2, 'Resident. A real bed.', 2.2), (T[2] + .2, 'Registrar. First car.', 2.2),
         (T[3] + .2, 'Consultant. House keys.', 2.2), (T[4] + .2, 'Ninety nine percent. One more shift.', 2.5),
         (T[5] + .25, 'E.D. Director. Loaded.', 2.6), (T[6] + .15, 'Bedside Bay. Play free.', CTA - .4)]


def soundtrack(wav):
    import sound
    st = T[1:4]
    cues = [(.02, 'whoosh'), (.3, 'pop')] + [(.8 + j * .45, 'tick') for j in range(4)]
    cues += [(s - .2, 'whoosh') for s in st] + [(s + .3, 'pop') for s in st] + [(s + .5, f'step:{i + 1}') for i, s in enumerate(st)] + [(s + .9, 'cash') for s in st]
    cues += [(s + 1.5 + j * .4, 'tick') for s in st for j in range(2)]
    cues += [(T[4], 'riser'), (T[4] + .85, 'beep'), (T[4] + 1.35, 'beep'), (T[4] + 1.85, 'beep'), (T[5] - .9, 'riser'), (T[5], 'impact'), (T[5] + .3, 'step:4'), (T[5] + .7, 'cash'), (T[5] + 1.4, 'cash'),
             (T[6] - .3, 'whoosh'), (T[6], 'ding')]
    return sound.build(wav, TT[7], 'upbeat', drop=T[1], lift=T[3], cta=T[6], cues=cues, voice=VOICE)


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 2.5), (1, 0.25), (1, 2.3), (2, 2.3), (3, 2.3), (4, 0.4), (4, 2.2), (5, 0.5), (5, 2.7), (6, 2.5)]
        contact_sheet([frame(SC[i][0], t) for i, t in pts], sys.argv[2], 6)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(SC[int(sys.argv[2])][0], float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        import sound; print('voice engine:', sound.LAST_ENGINE, 'overruns:', sound.OVERRUNS)
        render_video(SC, out, wav); os.remove(wav)
