"""Full Game variant 16 — "Your locker is ready." The whole game found inside a new doctor's staff locker: the door with
the DR JOHN SMITH / INTERN name plate swings open on his first scrubs; taped inside is today's list (163 patients, every
diagnosis column blank); the four moves hang from the rail as four tags; the name plate is reprinted rank by rank from
Intern to ED Director while his outfit upgrades; the four modes are stuck on as stickers with Career marked START HERE;
then the end card. Only facts listed in CLAUDE.md.
Music: bright.
Video: python3 fullgame_16_locker.py <out.mp4>          Preview: python3 fullgame_16_locker.py preview <sheet.jpg>"""
from common import *
import json
from case import chip, card, TRI, RED
from fullgame_02 import OUT

CASES = {k['id']: k for k in json.load(open(os.path.join(KIT, 'cases.json')))}
LIST = ['lucy-grant', 'bob-harris', 'priya-sharma', 'graham-peters', 'rita-alvarez']
STEEL, STEEL_D, SHELL = '#6d8496', '#526779', '#2b3947'
IX, IY, IW, IH = 50, 530, 980, 960      # inside of the open locker


def room(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#0b1624', '#0e3a48']))
    c.drawCircle(540, 300, 420, P(TEAL, 30, blur=120))


def inside(c, t):
    """Looking into the open locker: steel back wall, vents, a soft shadow under the top edge."""
    room(c)
    rr(c, IX - 16, IY - 6, IW + 32, IH + 32, 28, P('#000000', 120, blur=26)); rr(c, IX - 16, IY - 16, IW + 32, IH + 32, 28, P(SHELL))
    rr(c, IX, IY, IW, IH, 14, grad(0, IY, 0, IY + IH, ['#62788b', '#44586a']))
    for i in range(7): rr(c, IX + 82 + i * 122, IY + 24, 86, 12, 6, P('#2b3947', 200))
    sp = skia.Paint(AntiAlias=True); sp.setShader(skia.GradientShader.MakeLinear(points=[skia.Point(0, IY), skia.Point(0, IY + 90)], colors=[C('#000000', 110), C('#000000', 0)]))
    c.drawRect(skia.Rect.MakeXYWH(IX, IY, IW, 90), sp)
    for sx in (IX + 6, IX + IW - 12): c.drawRect(skia.Rect.MakeXYWH(sx, IY + 14, 6, IH - 28), P('#ffffff', 22))


def plate(c, x, y, w, h, top, sub, col='#ffffff', fg=INK, sub_col=TEAL_D, a=255):
    """Name plate in a metal holder."""
    rr(c, x, y, w, h, 14, P(SHELL, a)); rr(c, x + 10, y + 10, w - 20, h - 20, 8, P(col, a))
    if sub:
        text(c, top, x + w / 2, y + h * .5, fit(top, h * .34, w - 60), fg, 900, 'c', a=a); text(c, sub, x + w / 2, y + h * .78, h * .2, sub_col, 900, 'c', a=a)
    else:
        text(c, top, x + w / 2, y + h * .64, fit(top, h * .42, w - 60), fg, 900, 'c', a=a)


def door(c, x, y, w, h, mine, t=0.0):
    rr(c, x, y, w, h, 16, grad(x, y, x + w, y + h, [STEEL, STEEL_D])); rr(c, x, y, w, h, 16, P('#34434f', stroke=8))
    for i in range(5): rr(c, x + w * .25, y + 70 + i * 34, w * .5, 14, 7, P('#34434f'))
    if mine:
        k = pop((t - .15) / .4)
        c.save(); c.translate(x + w / 2, y + 360); c.scale(k, k); plate(c, -w * .4, -90, w * .8, 180, 'DR JOHN SMITH', 'INTERN  ·  DAY 1'); c.restore()
        rr(c, x + w / 2 - 64, y + 14, 128, 44, 10, P(SHELL)); text(c, 'No. 163', x + w / 2, y + 46, 26, '#ffffff', 900, 'c')
    else:
        rr(c, x + w * .1, y + 270, w * .8, 180, 14, P(SHELL)); rr(c, x + w * .1 + 10, y + 280, w * .8 - 20, 160, 8, P('#93a5b4'))
        for j in range(2): rr(c, x + w * .1 + 40, y + 326 + j * 46, w * .8 - 160 - j * 80, 18, 9, P('#7b8e9e'))
    hx = x + w - 84; hy = y + h * .56
    rr(c, hx, hy, 40, 140, 12, P('#000000', 70, blur=6)); rr(c, hx - 4, hy - 6, 40, 140, 12, P('#c9d2da')); rr(c, hx + 6, hy + 8, 10, 112, 5, P('#ffffff', 150))
    if mine:   # padlock, popped open
        lx, ly = hx + 16, hy + 190; sw = math.sin(t * 9) * 4 if t < 1.1 else 0
        c.save(); c.translate(lx, ly); c.rotate(sw)
        c.drawArc(skia.Rect.MakeXYWH(-24, -58 - (16 if t > 1.1 else 0), 48, 70), 180, 180 if t <= 1.1 else 150, False, P('#c9d2da', stroke=12))
        rr(c, -36, -26, 72, 62, 12, P(GOLD)); c.drawCircle(0, 0, 9, P('#7a5a10')); rr(c, -4, 0, 8, 20, 3, P('#7a5a10')); c.restore()


def scrubs(c, cx, y, col='#8fbdb6', dk='#7aa9a3'):
    """Scrub top on a hanger."""
    c.drawArc(skia.Rect.MakeXYWH(cx - 16, y - 70, 32, 40), 150, 300, False, P('#c9d2da', stroke=8))
    hg = skia.Path(); hg.moveTo(cx - 150, y + 24); hg.lineTo(cx, y - 30); hg.lineTo(cx + 150, y + 24); c.drawPath(hg, P('#c9d2da', stroke=10))
    b = skia.Path(); b.moveTo(cx - 60, y - 8); b.lineTo(cx - 190, y + 50); b.lineTo(cx - 160, y + 150); b.lineTo(cx - 112, y + 126); b.lineTo(cx - 112, y + 420)
    b.lineTo(cx + 112, y + 420); b.lineTo(cx + 112, y + 126); b.lineTo(cx + 160, y + 150); b.lineTo(cx + 190, y + 50); b.lineTo(cx + 60, y - 8); b.lineTo(cx, y + 90); b.close()
    c.save(); c.translate(6, 10); c.drawPath(b, P('#000000', 80, blur=12)); c.restore(); c.drawPath(b, P(col))
    c.drawPath(b, P(dk, stroke=5)); rr(c, cx + 30, y + 150, 62, 70, 8, P(dk)); rr(c, cx - 92, y + 290, 70, 84, 8, P(dk))
    for wy, wx in ((230, -40), (262, 20), (330, 10)): c.drawLine(cx + wx, y + wy, cx + wx + 50, y + wy + 8, P('#000000', 30, stroke=4))


def l_hook(c, t):
    room(c)
    c.drawRect(skia.Rect.MakeLTRB(0, 1452, W, H), grad(0, 1452, 0, H, ['#0a141f', '#0b1c2a'])); c.drawLine(0, 1452, W, 1452, P('#1d3348', stroke=6, cap=False))
    X, Y, Wd, Ht = 230, 540, 580, 900
    for lx in (X - 600, X + 600): door(c, lx, Y, Wd, Ht, False)
    op = eio((t - 1.25) / .55)
    rr(c, X - 12, Y - 12, Wd + 24, Ht + 24, 22, P(SHELL))
    if op > 0:   # what is inside
        rr(c, X, Y, Wd, Ht, 12, grad(0, Y, 0, Y + Ht, ['#3a4d5e', '#27384a']))
        c.drawRect(skia.Rect.MakeXYWH(X, Y + 150, Wd, 16), P('#5f7487')); c.drawRect(skia.Rect.MakeXYWH(X, Y + 166, Wd, 10), P('#000000', 60))
        rr(c, X + 70, Y + 58, 170, 92, 10, P('#ffffff')); rr(c, X + 82, Y + 70, 50, 68, 6, P('#cfe6f2')); text(c, 'INTERN', X + 142, Y + 100, 22, INK, 900); rr(c, X + 142, Y + 114, 80, 12, 6, P('#c3cfda'))
        c.drawCircle(X + 420, Y + 110, 44, P('#000000', 0)); st = skia.Path(); st.moveTo(X + 380, Y + 60); st.cubicTo(X + 360, Y + 160, X + 470, Y + 160, X + 450, Y + 60)
        c.drawPath(st, P('#1c2530', stroke=9)); c.drawLine(X + 415, Y + 134, X + 470, Y + 126, P('#1c2530', stroke=9)); c.drawCircle(X + 484, Y + 124, 18, P('#c9d2da')); c.drawCircle(X + 484, Y + 124, 8, P('#7b8a97'))
        c.drawRect(skia.Rect.MakeXYWH(X + 40, Y + 210, Wd - 80, 12), P('#93a5b4'))
        scrubs(c, X + Wd / 2 + 40, Y + 290)
        for sx in (X + 120, X + 220): c.drawOval(skia.Rect.MakeXYWH(sx, Y + Ht - 70, 96, 44), P('#e9edf1')); c.drawOval(skia.Rect.MakeXYWH(sx + 8, Y + Ht - 62, 44, 20), P('#000000', 50))
        c.drawCircle(X + Wd / 2, Y + 420, 300, P('#ffe9a8', 50 * op, blur=90))
    c.save(); c.translate(X, 0); c.scale(1 - .84 * op, 1); c.translate(-X, 0)
    door(c, X, Y, Wd, Ht, True, t); rr(c, X, Y, Wd, Ht, 16, P('#000000', 120 * op)); c.restore()
    title2(c, 'Your locker is ready.', 'Day 1, Dr John Smith.', 372, size=100, sub_size=80)
    brand_bar(c)
    doctor(c, 918, 1560, .62, 'intern', t, la=10, ra=-150 + math.sin(t * 6) * 12 if t > 1.7 else -12, mood='happy' if t > 1.7 else 'ok')
    if t > 2.0:
        k = pop((t - 2.0) / .4); c.save(); c.translate(60, 1500); c.scale(k, k); chip(c, 0, 0, 'OPEN IT. THE WHOLE JOB IS INSIDE.', GOLD, INK, 30); c.restore()


def l_patients(c, t):
    inside(c, t); brand_bar(c); k0 = ease(t / .3)
    title2(c, '163 patients.', 'All on your list.', 372, a=255 * k0, dy=(1 - k0) * 30, size=112, sub_size=88)
    px, py, pw, ph = 110, 600, 860, 850
    c.save(); c.translate(0, (1 - k0) * 80); c.rotate(-1.2, 540, 1000)
    rr(c, px + 8, py + 14, pw, ph, 14, P('#000000', 100, blur=18)); rr(c, px, py, pw, ph, 14, P('#fffdf6'))
    rr(c, 440, py - 26, 200, 56, 12, P('#93a5b4')); rr(c, 480, py - 14, 120, 18, 9, P(SHELL))                    # clip
    n = int(round(163 * eio((t - .15) / 1.5)))
    text(c, 'TODAY’S LIST', px + 40, py + 92, 40, INK, 900); text(c, 'Dr John Smith  ·  Intern', px + 40, py + 132, 28, '#5b7083', 700)
    text(c, str(n), px + pw - 40, py + 112, 104, RED if n < 163 else TEAL_D, 900, 'r');
    c.drawLine(px + 30, py + 156, px + pw - 30, py + 156, P('#d9d2bf', stroke=4))
    text(c, 'TRIAGE', px + 632, py + 186, 20, '#8a9bab', 900, 'c'); text(c, 'DIAGNOSIS', px + 752, py + 186, 20, '#8a9bab', 900, 'c')
    for i, cid in enumerate(LIST):
        a0 = .35 + i * .24
        if t < a0: continue
        K = CASES[cid]; y = py + 200 + i * 112; k = ease((t - a0) / .3); a = 255 * k
        c.save(); c.translate((1 - k) * 60, 0)
        if i % 2 == 0: rr(c, px + 20, y, pw - 40, 104, 16, P('#f3eedd', a))
        face(c, px + 82, y + 52, 42, K['skin'], K['hair'], K['style'], 'pain' if i % 2 == 0 else 'ok', t + i)
        text(c, f"{K['name']}, {K['age']}", px + 144, y + 48, 38, INK, 900, a=a); text(c, K['problem'], px + 144, y + 86, 28, '#5b7083', 700, a=a)
        c.drawCircle(px + 632, y + 52, 28, P(TRI[K['triage']], a)); text(c, str(K['triage']), px + 632, y + 66, 38, INK if K['triage'] == 3 else '#ffffff', 900, 'c', a=a)
        rr(c, px + 692, y + 22, 120, 60, 14, P('#e6edf3', a)); text(c, '? ? ?', px + 752, y + 64, 34, '#8a9bab', 900, 'c', a=a)
        c.restore()
    if t > 1.75:
        k = pop((t - 1.75) / .4); c.save(); c.translate(540, py + 800); c.scale(k, k)
        text(c, '+ 158 more.  No diagnosis given.', 0, 0, 40, TEAL_D, 900, 'c'); c.restore()
    c.restore()


MOVES = [('talk', 'Talk', TEAL), ('examine', 'Examine', '#3a8fd6'), ('tests', 'Tests', '#8a63d2'), ('treat', 'Treat', RED)]


def l_moves(c, t):
    inside(c, t); brand_bar(c); k0 = ease(t / .3)
    title2(c, 'Four moves.', 'Every patient.', 372, a=255 * k0, dy=(1 - k0) * 30, size=112, sub_size=92)
    rr(c, 100, 640, 880, 24, 12, P('#000000', 70, blur=8)); rr(c, 100, 632, 880, 24, 12, P('#c9d2da')); rr(c, 110, 636, 860, 6, 3, P('#ffffff', 150))
    for i, (ic, lab, col) in enumerate(MOVES):
        a0 = .25 + i * .26
        if t < a0: continue
        lt = t - a0; x = 195 + i * 230; sw = math.sin(lt * 7) * 7 * math.exp(-lt * 2.2); k = ease(lt / .25)
        c.save(); c.translate(x, 644); c.rotate(sw); c.translate(0, (k - 1) * 200)
        c.drawArc(skia.Rect.MakeXYWH(-18, -24, 36, 44), 180, 250, False, P('#e9edf1', stroke=9)); c.drawLine(0, 20, 0, 74, P('#e9edf1', stroke=7))
        c.drawCircle(4, 184, 104, P('#000000', 90, blur=14)); c.drawCircle(0, 174, 104, P('#ffffff')); c.drawCircle(0, 174, 90, P(col)); icon(c, ic, 0, 174, 104)
        c.drawCircle(0, 88, 9, P(SHELL))
        w = tw(lab, 40, 900) + 44; rr(c, -w / 2, 296, w, 62, 31, P('#ffffff')); text(c, lab, 0, 340, 40, INK, 900, 'c')
        c.restore()
    if t > 1.45:
        k = pop((t - 1.45) / .4); K = CASES['bob-harris']
        c.save(); c.translate(540, 1250); c.scale(k, k); c.translate(-540, -1250)
        card(c, 100, 1090, 880, 320, 40)
        face(c, 232, 1250, 96, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, 'DIAGNOSIS', 370, 1170, 30, '#5b7083', 900)
        rr(c, 370, 1192, 560, 96, 22, P('#f3f6f9')); rr(c, 370, 1192, 560, 96, 22, P('#cfd9e2', stroke=4)); text(c, '?  ?  ?', 650, 1262, 62, '#8a9bab', 900, 'c')
        text(c, 'Nobody tells you. Work it out.', 370, 1352, 38, INK, 800)
        c.restore()


def l_ranks(c, t):
    inside(c, t); brand_bar(c); k0 = ease(t / .3)
    title2(c, 'Five ranks.', 'One name plate.', 372, a=255 * k0, dy=(1 - k0) * 30, size=112, sub_size=92)
    step = .5; cur = min(4, int(max(0, t - .35) / step)); lt = max(0, t - .35) - cur * step; top = cur == 4
    for i in range(5):
        y = 610 + (4 - i) * 166; on = i <= cur; here = i == cur
        k = pop(lt / .3) if (here and t >= .35) else 1
        c.save(); c.translate(320, y + 72); c.scale(k, k)
        if here: rr(c, -236, -78, 472, 156, 20, P(GOLD if top else '#ffffff', 150, blur=18))
        if on: plate(c, -226, -70, 452, 140, RANKS[i].upper(), 'DR JOHN SMITH', GOLD if i == 4 else '#ffffff', INK, '#7a5a10' if i == 4 else TEAL_D)
        else: plate(c, -226, -70, 452, 140, RANKS[i].upper(), '', '#7f93a4', '#56697a')
        c.restore()
        c.drawCircle(64, y + 72, 26, P(GOLD if (on and i == 4) else TEAL if on else '#44586a')); text(c, str(i + 1), 64, y + 85, 34, INK if (on and i == 4) else '#ffffff', 900, 'c')
    c.drawCircle(800, 1040, 240, P(GOLD if top else TEAL, 90, blur=90))
    doctor(c, 800, 1400, .92, OUT[cur], t, la=10, ra=-150 + math.sin(t * 6) * 10 if top else -12, mood='tired' if cur == 0 else 'happy')
    if cur > 0 and lt < .4:
        k = lt / .4
        for j in range(8):
            a = j * math.pi / 4 + t; sparkle(c, 800 + math.cos(a) * (200 + 80 * k), 1080 + math.sin(a) * (300 + 80 * k), 22, 255 * (1 - k), GOLD)
    pill(c, 800, 1450, f'RANK {cur + 1} OF 5', GOLD if top else '#ffffff', INK, 34)


SUB = [('shift', 'Quick shift', TEAL, -5), ('practice', 'Case practice', '#3a8fd6', 4), ('firstaid', 'First aid', RED, -3)]


def l_modes(c, t):
    inside(c, t); brand_bar(c); k0 = ease(t / .3)
    title2(c, 'Four ways to play.', 'Career comes first.', 372, a=255 * k0, dy=(1 - k0) * 30, size=104, sub_size=88)
    if t >= .2:
        k = pop((t - .2) / .4)
        c.save(); c.translate(540, 790); c.rotate(-3); c.scale(k, k); c.translate(-540, -790)
        card(c, 100, 610, 880, 360, 48, col=GOLD); rr(c, 116, 626, 848, 328, 36, P('#ffffff', 120, stroke=5))
        c.drawCircle(262, 790, 110, P(INK)); icon(c, 'career', 262, 790, 132)
        text(c, 'MODE 1', 410, 716, 32, '#7a5a10', 900); text(c, 'Career', 406, 822, 120, INK, 900)
        text(c, 'Intern to ED Director', 410, 886, 40, INK, 700)
        w = tw('START HERE', 28, 900) + 44; rr(c, 940 - w, 640, w, 56, 28, P(INK)); text(c, 'START HERE', 940 - w / 2, 678, 28, '#ffffff', 900, 'c')
        c.restore()
    for i, (ic, lab, col, rot) in enumerate(SUB):
        a0 = .7 + i * .3
        if t < a0: continue
        k = pop((t - a0) / .35); x = 220 + i * 320
        c.save(); c.translate(x, 1180); c.rotate(rot); c.scale(k, k)
        c.drawCircle(5, 12, 124, P('#000000', 100, blur=16)); c.drawCircle(0, 0, 124, P('#ffffff')); c.drawCircle(0, 0, 106, P(col)); icon(c, ic, 0, 0, 120)
        text(c, f'MODE {i + 2}', 0, 176, 24, '#cfd9e2', 900, 'c')
        w = tw(lab, 38, 900) + 40; rr(c, -w / 2, 192, w, 60, 30, P('#ffffff')); text(c, lab, 0, 234, 38, INK, 900, 'c'); c.restore()


SC = [(l_hook, 3.0), (l_patients, 3.0), (l_moves, 2.9), (l_ranks, 3.2), (l_modes, 2.8), (cta2('Your locker is waiting.', 'Start as an Intern.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, 'Your locker is ready, Doctor Smith.', 2.7), (T[1] + .2, 'One hundred and sixty-three patients. All on your list.', 2.7),
         (T[2] + .2, 'Four moves with every patient.', 2.5), (T[3] + .2, 'Five ranks. Intern to E.D. Director.', 2.8),
         (T[4] + .2, 'Four ways to play. Career comes first.', 2.5), (T[5] + .3, 'Bedside Bay. Play free.', 2.9)]


def soundtrack(wav):
    import sound
    cues = [(.15, 'pop'), (.5, 'tick'), (.7, 'tick'), (.9, 'tick'), (1.1, 'ding'), (1.25, 'whoosh'), (1.8, 'pop'), (2.0, 'pop'), (T[1] - .25, 'whoosh')]
    cues += [(T[1] + .35 + i * .24, 'pop') for i in range(5)] + [(T[1] + .2 + i * .12, 'tick') for i in range(12)] + [(T[1] + 1.75, 'ding'), (T[2] - .25, 'whoosh')]
    cues += [(T[2] + .25 + i * .26, 'pop') for i in range(4)] + [(T[2] + 1.45, 'ding'), (T[3] - .25, 'whoosh')]
    cues += [(T[3] + .35 + i * .5, f'step:{i}') for i in range(5)] + [(T[3] + 2.4, 'cash'), (T[4] - .25, 'whoosh')]
    cues += [(T[4] + .2, 'ding')] + [(T[4] + .7 + i * .3, 'pop') for i in range(3)] + [(T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'bright', drop=0.0, lift=T[3], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .16)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.0), (0, 1.6), (0, 2.8), (1, 0.7), (1, 2.8), (2, 0.9), (2, 2.7), (3, 0.5), (3, 3.0), (4, 0.6), (4, 2.6)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 6)
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
