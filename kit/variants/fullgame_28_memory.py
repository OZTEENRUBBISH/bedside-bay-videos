"""Full Game variant 28 — "Memory test. 4 numbers. No pausing." (planned extra from the 7 Dec review: a challenge put
to the viewer with something moving the whole time and the four numbers going by.) Four giant flash cards slide across
the screen one after another, never stopping: 163 patients, 4 moves (Talk, Examine, Tests, Treat), 5 ranks (Intern to
ED Director), 4 ways to play (Career first). Four memory slots under the brand pill fill in as each card passes and a
thin bar drains under them. Then the slots flip shut and the test comes: "How many patients?" with three choices
A 136, B 163, C 613 and "Comment A, B or C. No scrolling back." The answer is not shown. Only facts from CLAUDE.md.
Music: upbeat.
Video: python3 fullgame_28_memory.py <out.mp4>     Preview: python3 fullgame_28_memory.py preview <sheet.jpg>
One frame: python3 fullgame_28_memory.py frame <scene> <t> <out.jpg>     Voice check: python3 fullgame_28_memory.py phonemes"""
from common import *
import json

OUT = ['intern', 'resident', 'surgeon', 'consultant', 'director']
CASES = json.load(open(os.path.join(KIT, 'cases.json')))
MOVES = [('talk', 'Talk'), ('examine', 'Examine'), ('tests', 'Tests'), ('treat', 'Treat')]
MODES = [('career', 'Career'), ('shift', 'Quick shift'), ('practice', 'Case practice'), ('firstaid', 'First aid')]
RED = '#e5484d'
NUMS = [('163', 'patients', '#17b3a3', ['#0f8f84', '#0a3f4a']), ('4', 'moves', '#3a8fd6', ['#2f7fc4', '#122c55']),
        ('5', 'ranks', '#8a63d2', ['#7650c0', '#2a1a52']), ('4', 'ways to play', '#f08c2e', ['#e07a1f', '#6a2f0a'])]
D_HOOK, D_NUM, D_TEST, D_CTA = 2.7, 2.5, 3.9, 3.2
SHOW = 4 * D_NUM


def back(c, t, cols=('#0d1f36', '#0e4b55')):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, list(cols)))
    for i in range(7):                                             # diagonal stripes drifting sideways, always moving
        x = ((i * 260 + t * 180) % 1820) - 500
        p = skia.Path(); p.moveTo(x, 0); p.lineTo(x + 120, 0); p.lineTo(x - 380, H); p.lineTo(x - 500, H); p.close(); c.drawPath(p, P('#ffffff', 10))


def slots(c, seen, t, new=-1, tnew=0.0, shut=0.0, left=None):
    """Four memory slots under the brand pill. seen = how many are filled; shut = 0..1 lids closing."""
    for i in range(4):
        x = 60 + i * 246; y = 286; w, h = 222, 130
        k = 1 + (.18 * clamp(1 - tnew / .3) if i == new else 0)
        c.save(); c.translate(x + w / 2, y + h / 2); c.scale(k, k)
        rr(c, -w / 2, -h / 2 + 6, w, h, 26, P('#000000', 80, blur=12))
        if i < seen and shut < .5:
            rr(c, -w / 2, -h / 2, w, h, 26, P('#ffffff')); num, lab, col, _ = NUMS[i]
            text(c, num, 0, 12, 74, col if i != 3 else '#c96a10', 900, 'c'); text(c, lab, 0, 48, fit(lab, 26, 200), INK, 900, 'c')
        else:
            rr(c, -w / 2, -h / 2, w, h, 26, P(INK if shut >= .5 else '#ffffff', 255 if shut >= .5 else 50)); rr(c, -w / 2, -h / 2, w, h, 26, P('#ffffff', 150, stroke=4))
            text(c, '?', 0, 34, 92, GOLD if shut >= .5 else '#ffffff', 900, 'c')
        c.restore()
    if left is not None:
        f = clamp(left / SHOW); rr(c, 60, 436, 960, 18, 9, P('#ffffff', 50))
        if f > 0: rr(c, 60, 436, max(18, 960 * f), 18, 9, P(GOLD if f > .3 else RED))


def f_hook(c, t):
    back(c, t); brand_bar(c); slots(c, 0, t)
    k = pop(t / .3 + .6)
    c.save(); c.translate(540, 640); c.scale(k, k); text(c, 'Memory test.', 0, 0, 132, GOLD, 900, 'c', shadow=.4); c.restore()
    text(c, '4 numbers. No pausing.', 540, 760, 82, '#ffffff', 900, 'c', shadow=.35)
    c.drawCircle(540, 1180, 300, P(TEAL, 46, blur=90))
    doctor(c, 540, 1500, .98, 'intern', t, la=10, ra=-150 + math.sin(t * 7) * 10 if t > 1.2 else -12, mood='ok')
    pill(c, 540, 1560, 'Dr John Smith is watching', '#ffffff', INK, 38)
    for i, n in enumerate(['3', '2', '1']):                         # a countdown in the corner
        tt = t - 1.2 - i * .5
        if 0 <= tt < .5:
            k2 = pop(tt / .2); c.save(); c.translate(880, 1000); c.scale(k2, k2)
            c.drawCircle(0, 8, 104, P('#000000', 90, blur=14)); c.drawCircle(0, 0, 100, P(GOLD)); text(c, n, 0, 48, 136, INK, 900, 'c'); c.restore()


def ill(c, i, t):
    """The small picture on flash card i, drawn around (0, 0) in a 780 x 380 box."""
    if i == 0:
        for n in range(10):
            K = CASES[(n * 5 + 3) % len(CASES)]; x = -312 + (n % 5) * 156; y = -92 + (n // 5) * 170; k = pop((t - .3 - n * .06) / .25)
            if k <= 0: continue
            c.save(); c.translate(x, y); c.scale(k, k); face(c, 0, 0, 70, K['skin'], K['hair'], K['style'], 'pain' if n % 3 else 'ok', t + n); c.restore()
    elif i == 1:
        for n, (ic, lab) in enumerate(MOVES):
            x = -294 + n * 196; k = pop((t - .3 - n * .12) / .25)
            if k <= 0: continue
            c.save(); c.translate(x, -30); c.scale(k, k); c.drawCircle(0, 0, 84, P(NUMS[1][2])); icon(c, ic, 0, 0, 100); c.restore()
            text(c, lab, x, 112, fit(lab, 40, 180), INK, 900, 'c')
    elif i == 2:
        for n in range(5):
            x = -312 + n * 156; top = 110 - n * 34
            rr(c, x - 68, top, 136, 190 - top, 12, P(GOLD if n == 4 else NUMS[2][2]))
            if t > .3 + n * .12: doctor(c, x, top + 2, .34, OUT[n], t + n, la=8, ra=-150 if n == 4 else -8, mood='tired' if n == 0 else 'happy')
        text(c, 'Intern', -312, 176, 26, '#ffffff', 900, 'c'); text(c, 'ED Director', 312, 176, 22, INK, 900, 'c')
    else:
        for n, (ic, lab) in enumerate(MODES):
            x = -390 + (n % 2) * 396; y = -150 + (n // 2) * 172; first = n == 0; k = pop((t - .3 - n * .12) / .25)
            if k <= 0: continue
            c.save(); c.translate(x + 192, y + 78); c.scale(k, k)
            rr(c, -192, -78, 384, 156, 36, P(GOLD if first else '#eef2f6')); c.drawCircle(-124, 0, 48, P(INK if first else TEAL)); icon(c, ic, -124, 0, 58, GOLD if first else '#ffffff')
            text(c, lab, -62, 16, fit(lab, 46, 236), INK, 900); c.restore()


def f_num(i):
    num, lab, col, cols = NUMS[i]
    def f(c, t):
        back(c, t, cols); brand_bar(c)
        slots(c, i + (1 if t > .9 else 0), t, new=i if t > .9 else -1, tnew=t - .9, left=SHOW - i * D_NUM - t)
        x = lerp(1300, 0, ease(t / .32)) + lerp(0, -1300, clamp((t - (D_NUM - .28)) / .28) ** 2) - 26 * (t - D_NUM / 2)   # in, drift, out
        c.save(); c.translate(540 + x, 1010); c.rotate(-3 + t * 1.6)
        rr(c, -440 + 10, -500 + 20, 880, 1000, 60, P('#000000', 110, blur=30)); rr(c, -440, -500, 880, 1000, 60, P('#ffffff'))
        rr(c, -440, -500, 880, 1000, 60, P(col, stroke=14))
        text(c, f'CARD {i + 1} OF 4', 0, -420, 34, '#8a9bab', 900, 'c')
        n = str(int(round(163 * eio(t / .7)))) if i == 0 else num
        text(c, n, 0, -120, 340 if i == 0 else 380, col if i != 3 else '#e07a1f', 900, 'c')
        text(c, lab, 0, 0, 108, INK, 900, 'c')
        c.save(); c.translate(0, 250); ill(c, i, t); c.restore()
        c.restore()
    return f


def f_test(c, t):
    back(c, t, ('#3a1030', '#7a1a2a')); brand_bar(c); slots(c, 4, t, shut=clamp(t / .3))
    k = pop(t / .3 + .5)
    c.save(); c.translate(540, 590); c.scale(k, k); text(c, 'How many patients?', 0, 0, 104, GOLD, 900, 'c', shadow=.4); c.restore()
    for i, (lt, n) in enumerate([('A', '136'), ('B', '163'), ('C', '613')]):
        kk = pop((t - .5 - i * .35) / .3)
        if kk <= 0: continue
        y = 680 + i * 200; wob = math.sin(t * 5 + i * 2) * 8
        c.save(); c.translate(380 + wob, y + 86); c.scale(kk, kk)
        rr(c, -320, -86 + 10, 640, 172, 44, P('#000000', 100, blur=18)); rr(c, -320, -86, 640, 172, 44, P('#ffffff'))
        c.drawCircle(-226, 0, 62, P(INK)); text(c, lt, -226, 28, 76, GOLD, 900, 'c'); text(c, n, 40, 44, 128, INK, 900, 'c')
        c.restore()
    c.drawCircle(880, 1040, 220, P('#ffffff', 30, blur=70))
    doctor(c, 880, 1330, .7, 'intern', t, la=10, ra=-12, mood='ok', flip=True)
    if t > 1.7:
        k2 = pop((t - 1.7) / .3) * (1 + .03 * math.sin(t * 8))
        c.save(); c.translate(540, 1400); c.scale(k2, k2)
        rr(c, -430, -60 + 8, 860, 120, 60, P('#000000', 80, blur=14)); rr(c, -430, -60, 860, 120, 60, P(GOLD)); text(c, 'Comment A, B or C.', 0, 22, 62, INK, 900, 'c'); c.restore()
    if t > 2.2: text(c, 'No scrolling back.', 540, 1540, 54, '#ffffff', 900, 'c', a=255 * ease((t - 2.2) / .3), shadow=.35)


SC = [(f_hook, D_HOOK)] + [(f_num(i), D_NUM) for i in range(4)] + [(f_test, D_TEST), (cta2('Forgot already?', 'All four numbers are in the game.'), D_CTA)]
ST = [sum(d for _, d in SC[:i]) for i in range(len(SC))]

VOICE = [(0.1, 'Memory test. Four numbers. No pausing.', 2.5), (ST[1] + .15, 'One hundred sixty-three patients.', 2.2),
         (ST[2] + .15, 'Four moves per patient.', 2.2), (ST[3] + .15, 'Five ranks to climb.', 2.2), (ST[4] + .15, 'Four ways to play.', 2.2),
         (ST[5] + .15, 'Now. How many patients was it? Comment your answer.', 3.6), (ST[6] + .15, 'Forgot already? Bedside Bay. Play free.', 2.9)]


def soundtrack(wav):
    import sound
    cues = [(.02, 'impact')] + [(1.2 + i * .5, 'beep') for i in range(3)]
    for i in range(1, 5): cues += [(ST[i], 'whoosh'), (ST[i] + .9, 'ding'), (ST[i] + D_NUM - .28, 'whoosh')] + [(ST[i] + .5 + j * .5, 'tick') for j in range(4)]
    cues += [(ST[5] - .5, 'riser'), (ST[5], 'impact')] + [(ST[5] + .5 + i * .35, 'pop') for i in range(3)] + [(ST[5] + 1.7, 'beep'), (ST[6], 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=ST[1], lift=ST[3], cta=ST[6], cues=cues, voice=VOICE)


def compose(i):
    fn = SC[i][0]
    def f(c, t):
        fn(c, t)
        if i in (1, 5, 6): flash(c, t, .14)
    return f


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        pts = [(0, 0.0), (0, 1.4), (0, 2.5), (1, 0.2), (1, 1.2), (1, 2.35), (2, 1.3), (3, 1.3), (4, 1.3), (5, 0.1), (5, 1.5), (5, 3.6), (6, 3.0)]
        contact_sheet([frame(compose(i), t) for i, t in pts], sys.argv[2], 7)
    elif sys.argv[1] == 'frame':
        save_jpg(frame(compose(int(sys.argv[2])), float(sys.argv[3])), sys.argv[4])
    elif sys.argv[1] == 'phonemes':
        import sound
        for _, l, _ in VOICE: print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[1]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(wav): print(r)
        render_video([(compose(i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
