"""Case variant 32 — "Graham, 62, just said this. How worried are you? 1 to 10." Quote first and a rating put to the
viewer (a new mechanic after "Guess the triage", "Were you listening?" and "Pause to pick your first move"): from the
first frame the patient's exact words sit on a big card over a 1-to-10 dial with a swinging needle; then
"Comment your number."; then his chart (name, age, problem, triage, level, all from the game); then the four moves and
"The diagnosis? Hidden." The diagnosis is never revealed or hinted at. Music: tense.
Video: python3 case_32_worried.py <case-id> <out.mp4>      Preview: ... <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from case_parts import *

D0, D1, D2, D3 = 8.0, 4.0, 4.0, 3.6
ASK = 5.3       # when the voice asks for the number
CY = 420
DIAL = ['#3aa76d', '#5cb85c', '#8cc63f', '#c4cf2e', '#e8c52a', '#f5b83d', '#f39a2e', '#f07a2e', '#ea5a3a', '#e5484d']


def bg(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#0d3b5e', '#050f1f']))
    c.drawCircle(540, 1340, 560, P('#f5b83d', 30, blur=150))
    for j in range(7):      # slow rings, like a pulse spreading
        r = ((t * 70 + j * 180) % 1260)
        c.drawCircle(540, 1340, r, P('#ffffff', 16 * (1 - r / 1260), stroke=4))


def dial(c, cx, cy, R, pos, a=255):
    """Half dial 1..10. pos = 1..10 (float) where the needle points."""
    hot = int(round(clamp(pos, 1, 10)))
    for i in range(10):
        a0 = 180 + i * 18 + 1.2
        p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(cx - R, cy - R, 2 * R, 2 * R), a0, 15.6)
        c.drawPath(p, P(DIAL[i], a, stroke=70 if i + 1 == hot else 54, cap=False))
        ang = math.radians(180 + i * 18 + 9); big = i + 1 == hot
        text(c, str(i + 1), cx + math.cos(ang) * (R + 78), cy + math.sin(ang) * (R + 78) + 22, 74 if big else 54, GOLD if big else '#ffffff', 900, 'c', a=a, shadow=.3)
    ang = math.radians(180 + (clamp(pos, 1, 10) - 1) * 18 + 9)
    nx, ny = cx + math.cos(ang) * (R - 60), cy + math.sin(ang) * (R - 60)
    c.drawLine(cx, cy + 6, nx, ny + 6, P('#000000', 90 * a / 255, stroke=22, blur=8)); c.drawLine(cx, cy, nx, ny, P('#ffffff', a, stroke=20))
    c.drawCircle(cx, cy, 44, P('#ffffff', a)); c.drawCircle(cx, cy, 22, P(INK, a))


def needle(t):
    return 5.5 + 4.2 * math.sin(t * 2.1) + .5 * math.sin(t * 7.3)


def k_hook(K):
    first = K['name'].split()[0]; q = '“' + K['quote'] + '”'; size = 88
    lines = wrap(q, size, 900, 860)
    while len(lines) > 3: size -= 6; lines = wrap(q, size, 900, 860)
    lh = size * 1.14; ch = len(lines) * lh + 70; by = CY + ch
    def f(c, t):
        bg(c, t); brand_bar(c)
        text(c, f'{first}, {K["age"]}, just said this:', 540, 360, 60, '#ffffff', 900, 'c', shadow=.35)
        card(c, 60, CY, 960, ch, 44)
        for i, ln in enumerate(lines): text(c, ln, 110, CY + 52 + i * lh + size * .6, size, INK, 900)
        lab = 'How worried are you? 1 to 10.' if t < ASK else 'Comment your number. 1 to 10.'
        pill(c, 540, by + 84, lab, GOLD, INK, fit(lab, 58, 880), 1 + (.05 if t >= ASK else .025) * math.sin(t * 7))
        dial(c, 540, 1380, 330, needle(t))
        text(c, 'calm', 150, 1470, 46, '#bfe9e4', 800, 'c'); text(c, 'very', 930, 1470, 46, '#ffc9c9', 800, 'c')
    return f, by


def k_chart(K):
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'Locked in your number?', 'Here is his chart.', 372, size=96, sub_size=84)
        kk = pop((t - .15) / .45)
        if kk > 0: c.save(); c.translate(540, 860); c.scale(kk, kk); c.translate(-540, -860); pcard(c, K, max(0, t - .15), 580, quote=False); c.restore()
        k2 = pop((t - 1.3) / .4)
        if k2 > 0: pill(c, 540, 1250, f'Triage {K["triage"]}. Level: {K["level"]}.', case.TRI[K['triage']], '#ffffff', 60, k2)
        c.save(); c.translate(540, 1640); c.scale(.55, .55); dial(c, 0, 0, 330, needle(t + D0)); c.restore()
    return f


def padlock(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawArc(skia.Rect.MakeXYWH(-34, -78, 68, 90), 180, 180, False, P('#8a6a1f', stroke=16, cap=False))
    rr(c, -56, -36, 112, 92, 18, P(GOLD)); c.drawCircle(0, 2, 13, P(INK)); rr(c, -5, 2, 10, 30, 5, P(INK)); c.restore()


def k_moves(K):
    def f(c, t):
        bg(c, t); brand_bar(c)
        title2(c, 'Your move, doctor.', 'The diagnosis? Hidden.', 366, a=255 * ease((t + .1) / .3), size=104, sub_size=84)
        k = pop((t - .25) / .4)
        if k > 0:
            c.save(); c.translate(540, 660); c.scale(k, k); c.translate(-540, -660)
            card(c, 60, 560, 960, 200, 44); text(c, 'DIAGNOSIS', 110, 626, 34, '#5b7083', 900)
            rr(c, 110, 648, 700, 88, 24, P('#f3f6f9')); rr(c, 110, 648, 700, 88, 24, P('#cfd9e2', stroke=4)); text(c, '?   ?   ?', 460, 716, 66, '#8a9bab', 900, 'c')
            padlock(c, 900, 690, 1 + .05 * math.sin(t * 8)); c.restore()
        for i in range(4):
            kk = pop((t - .9 - i * .25) / .35)
            if kk > 0: tile(c, i, 60 + (i % 2) * 490, 820 + (i // 2) * 306, 470, 290, kk)
        face(c, 800, 1600, 130, K['skin'], K['hair'], K['style'], 'pain', t)
        doctor(c, 300, 1800, .56, 'resident', t, la=10, ra=-14, mood='ok')
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_hook(K)[0], D0), (k_chart(K), D1), (k_moves(K), D2), (cta2(f'{first} is in your ER.', 'How worried now?'), D3)]


def script(K):
    first = K['name'].split()[0]; a, b, e = D0, D0 + D1, D0 + D1 + D2
    tri = ['zero', 'one', 'two', 'three', 'four', 'five'][K['triage']]
    return [(.15, f"{first}, {K['age']}. {K['quote']}", ASK - .3), (ASK, 'How worried are you? One to ten.', D0 - ASK - .2),
            (a + .2, f"His chart. {K['problem']}. Triage {tri}.", D1 - .5),
            (b + .15, 'Four moves. Nobody tells you the diagnosis.', D2 - .4), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D3 - .5)]


def soundtrack(K, SC, wav):
    import sound
    a, b, e = D0, D0 + D1, D0 + D1 + D2
    cues = [(.02, 'pop')] + [(.5 + j * .5, 'tick') for j in range(int((D0 - .8) / .5))] + [(ASK - .05, 'beep'), (a - .9, 'riser'), (a, 'whoosh'), (a + .2, 'pop'), (a + 1.3, 'ding')]
    cues += [(b - .2, 'whoosh'), (b + .25, 'impact')] + [(b + .9 + i * .25, f'step:{i + 1}') for i in range(4)] + [(e - .7, 'riser'), (e, 'impact')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=1.0, lift=a, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    run(build, script, soundtrack, [(0, 0.0), (0, 1.5), (0, 3.4), (0, 5.6), (0, 7.8), (1, 0.3), (1, 1.2), (1, 3.6), (2, 0.2), (2, 1.2), (2, 3.6), (3, 3.0)])
