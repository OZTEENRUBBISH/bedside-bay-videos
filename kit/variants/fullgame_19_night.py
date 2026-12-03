"""Full Game variant 19 — "One hospital. Four floors. Tonight it's all yours." The whole game as a hospital building at
night, seen from the street: the windows light up floor by floor while Dr John Smith waves from the pavement, then the
camera climbs the outside wall and looks in through the lit windows of each floor. Floor 1: the 163 patients (five
real ones by first name and age, "+158 more"). Floor 2: the four moves. Floor 3: the four ways to play, Career in the
big gold window. Top floor: the five ranks, one window each, his outfit upgrading while the career card climbs.
Only facts listed in CLAUDE.md; the bank amounts after the $2,000 start are illustrative. Music: bright.
Video: python3 fullgame_19_night.py <out.mp4>          Preview: python3 fullgame_19_night.py preview <sheet.jpg>
One frame: python3 fullgame_19_night.py frame <scene> <t> <out.jpg>"""
from common import *
import json
from case import TRI, RED
from fullgame_02 import OUT, BANK

CASES = {k['id']: k for k in json.load(open(os.path.join(KIT, 'cases.json')))}
FACES = ['bob-harris', 'priya-sharma', 'kai-tanaka', 'rita-alvarez', 'ben-taylor']
WALLC, LEDGE, DARK = '#22344d', '#3d5677', '#141f33'
STARS = [(90, 560), (210, 300), (330, 610), (480, 90), (700, 560), (860, 330), (1000, 520), (960, 80), (60, 120), (620, 290)]


def sky(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#070b1a', '#141b3d', '#2b2350']))
    for i, (sx, sy) in enumerate(STARS): c.drawCircle(sx, sy, 4, P('#ffffff', 120 + 110 * math.sin(t * 3 + i)))


def win(c, x, y, w, h, lit=1.0, gold=False, on=False):
    """A window in the wall. lit 0..1 fades the light up."""
    if on: rr(c, x - 22, y - 22, w + 44, h + 44, 24, P(GOLD, 210, blur=20))
    if lit > 0: rr(c, x - 10, y - 10, w + 20, h + 20, 20, P('#ffd98a', 120 * lit, blur=40))
    rr(c, x - 12, y - 12, w + 24, h + 24, 18, P('#0c1422')); rr(c, x, y, w, h, 10, P('#1c2740'))
    if lit > 0: rr(c, x, y, w, h, 10, grad(0, y, 0, y + h, ['#ffe9a8', '#f5b83d'] if gold else ['#fff6dc', '#ffdf9c'], 255 * lit))
    rr(c, x - 22, y + h + 10, w + 44, 20, 8, P(LEDGE))


def building(c, t):
    """The whole hospital from the street. Floors light up from the ground."""
    bx, bw, gy, fh = 190, 660, 1420, 180
    c.drawRect(skia.Rect.MakeLTRB(0, gy, W, H), P('#0b1220')); c.drawRect(skia.Rect.MakeXYWH(0, gy, W, 8), P('#2a3b55'))
    rr(c, bx + 10, gy - 4 * fh - 6, bw, 4 * fh + 6, 8, P('#000000', 120, blur=30))
    rr(c, bx, gy - 4 * fh, bw, 4 * fh, 6, P(WALLC)); rr(c, bx - 16, gy - 4 * fh - 22, bw + 32, 28, 8, P(LEDGE))
    for i in range(4):
        y = gy - (i + 1) * fh; k = 1.0 if i == 0 else clamp((t - (.25 + i * .32)) / .22)
        if i: c.drawRect(skia.Rect.MakeXYWH(bx, y + fh - 5, bw, 5), P(DARK))
        for j in range(4):
            if i == 0 and j in (1, 2): continue
            x = bx + 50 + j * 150
            if k > 0: rr(c, x - 8, y + 34, 126, 116, 10, P('#ffd98a', 110 * k, blur=26))
            rr(c, x, y + 42, 110, 100, 6, P('#1c2740')); rr(c, x, y + 42, 110, 100, 6, P('#ffe6a8' if i < 3 else '#f5b83d', 255 * k))
            c.drawLine(x + 55, y + 42, x + 55, y + 142, P(WALLC, stroke=5, cap=False))
        ny = y + fh / 2; lit = k > .5
        c.drawCircle(110, ny, 44, P(GOLD if lit else '#ffffff', 255 if lit else 50)); text(c, str(i + 1), 110, ny + 19, 54, INK if lit else '#ffffff', 900, 'c')
        c.drawLine(158, ny, bx - 20, ny, P(GOLD if lit else '#ffffff', 255 if lit else 50, stroke=5))
    dx = bx + bw / 2                                                                                # entrance
    rr(c, dx - 150, gy - 148, 300, 20, 6, P(RED)); rr(c, dx - 110, gy - 128, 220, 128, 4, P('#fff6dc')); c.drawLine(dx, gy - 128, dx, gy, P(WALLC, stroke=6, cap=False))
    text(c, 'EMERGENCY', dx, gy - 156, 30, '#ffffff', 900, 'c')
    k = clamp((t - 1.5) / .2) * (1 if (t * 9) % 7 > .6 or t > 2.1 else .4)                          # roof sign flickers on
    sy = gy - 4 * fh - 132
    rr(c, dx - 110, sy, 220, 104, 16, P('#0c1422')); c.drawLine(dx - 60, sy + 104, dx - 60, sy + 112, P('#0c1422', stroke=10)); c.drawLine(dx + 60, sy + 104, dx + 60, sy + 112, P('#0c1422', stroke=10))
    if k > 0: rr(c, dx - 110, sy, 220, 104, 16, P(RED, 170 * k, blur=30))
    text(c, 'ER', dx + 26, sy + 80, 80, '#ff6b70' if k > 0 else '#4a2a33', 900, 'c', a=255 if k == 0 else 140 + 115 * k)
    c.drawLine(dx - 66, sy + 30, dx - 66, sy + 74, P('#ff6b70' if k > 0 else '#4a2a33', stroke=12, cap=False)); c.drawLine(dx - 88, sy + 52, dx - 44, sy + 52, P('#ff6b70' if k > 0 else '#4a2a33', stroke=12, cap=False))


def n_hook(c, t):
    sky(c, t)
    c.drawCircle(960, 600, 46, P('#f4f1d8')); c.drawCircle(980, 588, 40, P('#151c3e'))
    building(c, t)
    title2(c, 'One hospital. Four floors.', 'Tonight it’s all yours.', 364, size=100, sub_size=88)
    brand_bar(c)
    doctor(c, 968, 1480, .5, 'intern', t, la=10, ra=-150 + math.sin(t * 6) * 12, mood='happy', flip=True)


def facade(c, n, t):
    """Close on one floor's outside wall; slides up into view. Returns the slide progress."""
    sky(c, t)
    k = ease(t / .38)
    c.save(); c.translate(0, (1 - k) * 460)
    c.drawRect(skia.Rect.MakeLTRB(0, 520, W, 1380), P(WALLC))
    for q in range(14): c.drawLine(0, 560 + q * 62, W, 560 + q * 62, P('#ffffff', 9, stroke=3, cap=False))
    c.drawRect(skia.Rect.MakeXYWH(0, 520, W, 22), P(LEDGE)); c.drawRect(skia.Rect.MakeXYWH(0, 1358, W, 22), P(LEDGE))
    return k


def mini(c, n):
    """Which floor of four."""
    for i in range(4):
        on = i == n - 1; y = 1492 - i * 30
        rr(c, 470, y, 140, 22, 6, P(GOLD if on else '#ffffff', 255 if on else 70))
    text(c, 'FLOOR' if n < 4 else 'TOP', 440, 1470, 30, '#ffffff', 900, 'r'); text(c, f'{n} / 4', 640, 1470, 30, GOLD, 900)


def n_patients(c, t):
    k0 = facade(c, 1, t)
    for i in range(6):
        x = 60 + (i % 3) * 340; y = 572 + (i // 3) * 390; a0 = .25 + i * .13; lit = clamp((t - a0) / .2)
        win(c, x, y, 280, 330, lit, gold=i == 5)
        if lit <= 0: continue
        k = pop((t - a0) / .3)
        if i < 5:
            K = CASES[FACES[i]]
            face(c, x + 140, y + 140, 104 * k, K['skin'], K['hair'], K['style'], 'pain' if i % 2 == 0 else 'ok', t + i)
            c.drawCircle(x + 228, y + 222, 28, P(TRI[K['triage']])); c.drawCircle(x + 228, y + 222, 28, P('#ffffff', stroke=5)); text(c, str(K['triage']), x + 228, y + 235, 36, INK if K['triage'] == 3 else '#ffffff', 900, 'c')
            text(c, f"{K['name'].split()[0]}, {K['age']}", x + 140, y + 304, 40, INK, 900, 'c')
        else:
            text(c, '+158', x + 140, y + 180, 104, INK, 900, 'c'); text(c, 'more waiting', x + 140, y + 240, 36, INK, 900, 'c')
    c.restore(); mini(c, 1); brand_bar(c)
    n = int(round(163 * eio((t - .1) / 1.3)))
    title2(c, f'Floor 1: {n} patients.', 'Nobody tells you what’s wrong.', 364, a=255 * k0, dy=(1 - k0) * 30, size=100, sub_size=72)


MOVES = [('talk', 'Talk', TEAL), ('examine', 'Examine', '#3a8fd6'), ('tests', 'Tests', '#8a63d2'), ('treat', 'Treat', RED)]


def n_moves(c, t):
    k0 = facade(c, 2, t)
    active = int(max(0, t - 1.5) / .32) % 4 if t > 1.5 else -1
    for i, (ic, lab, col) in enumerate(MOVES):
        x = 60 + (i % 2) * 520; y = 572 + (i // 2) * 390; a0 = .25 + i * .22; lit = clamp((t - a0) / .2)
        win(c, x, y, 440, 330, lit, on=i == active)
        if lit <= 0: continue
        k = pop((t - a0) / .32)
        c.save(); c.translate(x + 220, y + 130); c.scale(k, k); c.drawCircle(4, 10, 96, P('#000000', 60, blur=10)); c.drawCircle(0, 0, 96, P(col)); icon(c, ic, 0, 0, 110); c.restore()
        text(c, f'{i + 1}. {lab}', x + 220, y + 296, 58, INK, 900, 'c')
    c.restore(); mini(c, 2); brand_bar(c)
    title2(c, 'Floor 2: four moves.', 'For every single patient.', 364, a=255 * k0, dy=(1 - k0) * 30, size=100, sub_size=80)


SUB = [('shift', 'Quick shift', TEAL), ('practice', 'Case practice', '#3a8fd6'), ('firstaid', 'First aid', RED)]


def n_modes(c, t):
    k0 = facade(c, 3, t)
    lit = clamp((t - .25) / .2); win(c, 60, 572, 960, 330, lit, gold=True, on=t > 1.9)
    if lit > 0:
        k = pop((t - .25) / .35)
        c.save(); c.translate(540, 737); c.scale(k, k); c.translate(-540, -737)
        c.drawCircle(210, 737, 104, P(INK)); icon(c, 'career', 210, 737, 124)
        text(c, 'MODE 1', 356, 668, 32, '#7a5a10', 900); text(c, 'Career', 350, 780, 124, INK, 900); text(c, 'Intern to ED Director', 356, 842, 40, INK, 800)
        w = tw('START HERE', 28, 900) + 44; rr(c, 996 - w, 596, w, 56, 28, P(INK)); text(c, 'START HERE', 996 - w / 2, 634, 28, '#ffffff', 900, 'c')
        c.restore()
    for i, (ic, lab, col) in enumerate(SUB):
        x = 60 + i * 333.5; a0 = .8 + i * .26; lit = clamp((t - a0) / .2)
        win(c, x, 962, 293, 330, lit)
        if lit <= 0: continue
        k = pop((t - a0) / .32)
        c.save(); c.translate(x + 146, 1090); c.scale(k, k); c.drawCircle(0, 0, 84, P(col)); icon(c, ic, 0, 0, 96); c.restore()
        text(c, lab, x + 146, 1250, fit(lab, 42, 270), INK, 900, 'c')
    c.restore(); mini(c, 3); brand_bar(c)
    title2(c, 'Floor 3: four ways to play.', 'Start with Career.', 364, a=255 * k0, dy=(1 - k0) * 30, size=92, sub_size=84)


def n_ranks(c, t):
    k0 = facade(c, 4, t)
    step = .46; cur = min(4, int(max(0, t - .4) / step)); lt = max(0, t - .4) - cur * step
    for i in range(5):
        x = 40 + i * 206; y = 666; w, h = 176, 400; on = i <= cur and t >= .4; here = i == cur and t >= .4
        win(c, x, y, w, h, 1.0 if on else 0, gold=i == 4, on=here)
        if on:
            c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
            doctor(c, x + w / 2, y + h + 6, .52, OUT[i], t + i, la=8, ra=(-150 + math.sin(t * 6) * 10) if i == 4 else -8, mood='tired' if i == 0 else 'happy'); c.restore()
        else: text(c, str(i + 1), x + w / 2, y + h / 2 + 30, 90, '#ffffff', 900, 'c', a=70)
        text(c, RANKS[i], x + w / 2, 630, 30, (GOLD if i == 4 else '#ffffff') if on else '#8a9bab', 900, 'c')
    if cur > 0 and lt < .35:
        x = 40 + cur * 206 + 88
        for j in range(8):
            a = j * math.pi / 4 + t; sparkle(c, x + math.cos(a) * (110 + 50 * lt / .35), 866 + math.sin(a) * (220 + 50 * lt / .35), 20, 255 * (1 - lt / .35), GOLD)
    hud(c, cur, BANK[cur], cur + (clamp(lt / .3) if t >= .4 else 0), y=1122, bump=math.sin(clamp(lt / .4) * math.pi))
    c.restore(); mini(c, 4); brand_bar(c)
    title2(c, 'Top floor: five ranks.', 'Intern to ED Director.', 364, a=255 * k0, dy=(1 - k0) * 30, size=100, sub_size=84)


SC = [(n_hook, 3.0), (n_patients, 3.1), (n_moves, 2.9), (n_modes, 2.9), (n_ranks, 3.3), (cta2('The lights are on.', 'Your shift starts now.'), 3.4)]
T = [sum(d for _, d in SC[:i]) for i in range(len(SC) + 1)]

VOICE = [(0.15, "One hospital. Four floors. All yours.", 2.5), (T[1] + .2, 'Floor one. A hundred and sixty-three patients.', 2.5),
         (T[2] + .2, 'Floor two. Four moves for every patient.', 2.6), (T[3] + .2, 'Floor three. Four ways to play. Start with career.', 2.6),
         (T[4] + .2, 'Top floor. Five ranks, up to E.D. Director.', 2.7), (T[5] + .3, 'Bedside Bay. Play free.', 2.9)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'pop')] + [(.25 + i * .32, 'tick') for i in range(1, 4)] + [(.3 + i * .32, 'pop') for i in range(1, 4)] + [(1.5, 'beep'), (2.1, 'ding'), (T[1] - .25, 'whoosh')]
    cues += [(T[1] + .25 + i * .13, 'pop') for i in range(6)] + [(T[1] + 1.5, 'ding'), (T[2] - .25, 'whoosh')]
    cues += [(T[2] + .25 + i * .22, 'pop') for i in range(4)] + [(T[2] + 1.5 + i * .32, 'tick') for i in range(4)] + [(T[3] - .25, 'whoosh')]
    cues += [(T[3] + .25, 'ding')] + [(T[3] + .8 + i * .26, 'pop') for i in range(3)] + [(T[3] + 1.9, 'cash'), (T[4] - .25, 'whoosh')]
    cues += [(T[4] + .4 + i * .46, f'step:{i}') for i in range(5)] + [(T[4] + 2.3, 'cash'), (T[5] - 1.2, 'riser'), (T[5], 'impact')]
    return sound.build(wav, T[6], 'bright', drop=T[1], lift=T[4], cta=T[5], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i > 0: flash(c, t, .14)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 0.9), (0, 2.7), (1, 0.2), (1, 2.9), (2, 2.0), (3, 2.7), (4, 0.6), (4, 1.5), (4, 3.1), (5, 3.0)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 6)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
