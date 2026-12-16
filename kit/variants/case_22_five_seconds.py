"""Case variant 22 — "You get 5 seconds." Quote first, as a challenge on the clock: from the very first frame the
patient's exact words sit on a big card over a violet screen while a countdown ring runs 5, 4, 3, 2, 1 and the voice
reads them once. Then "Time's up. What did he say?": the same card with every word blacked out. Then the patient's
chart (name, age, problem, triage and level from cases.json) with a padlocked Diagnosis row, the four moves
(Talk, Examine, Tests, Treat) with Dr John Smith, and the end card. Never reveals the diagnosis.
Music: tense.
Video: python3 case_22_five_seconds.py <case-id> <out.mp4>      Preview: python3 case_22_five_seconds.py <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>           Voice check: ... <case-id> phonemes"""
from common import *
import case
from case import card, chip, TRI

D0, D1, D2, D3, D4 = 5.5, 3.2, 4.1, 3.9, 3.3
C0 = .25                 # the countdown starts here and lasts 5 seconds
RED = '#e5484d'
MOVE_BG = [['#0f8f84', '#0a4f4a'], ['#2f7fc4', '#143a66'], ['#7650c0', '#33205e'], ['#d5444a', '#6a1a20']]


def violet(c, t, cols=('#4a22c9', '#a3159a')):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, list(cols)))
    for i in range(6):       # rings spreading out from the clock
        r = ((t * .22 + i / 6) % 1) * 1500; c.drawCircle(540, 1478, r, P('#ffffff', 26 * (1 - r / 1500), stroke=10))
    c.drawCircle(540, 760, 560, P('#ffffff', 22, blur=140))


def quote_lines(K, maxw=840):
    q = '“' + K['quote'] + '”'; size = 92; lines = wrap(q, size, 900, maxw)
    while len(lines) > 5: size -= 4; lines = wrap(q, size, 900, maxw)
    return size, lines


def quote_card(c, K, y, redact=0.0, t=0.0):
    """The quote on a white card starting at y; redact = 0..1 share of the words blacked out. Returns the card bottom."""
    size, lines = quote_lines(K); lh = size * 1.16; h = len(lines) * lh + 90
    card(c, 60, y, 960, h, 48)
    n = sum(len(l.split()) for l in lines); i = 0
    for li, ln in enumerate(lines):
        x = 540 - tw(ln, size, 900) / 2; by = y + 62 + size * .78 + li * lh
        for w in ln.split():
            ww = tw(w, size, 900)
            if i < redact * n:
                kk = ease((redact * n - i) / 1.2)
                text(c, w, x, by, size, INK, 900, a=255 * (1 - kk)); rr(c, x - 6, by - size * .78, (ww + 12) * kk, size * .98, 12, P(INK))
            else: text(c, w, x, by, size, INK, 900)
            x += tw(w + ' ', size, 900); i += 1
    return y + h


def clock(c, cx, cy, r, left, t):
    """Countdown ring: left = seconds left (5..0)."""
    n = max(0, math.ceil(left)); frac = clamp(left / 5); beat = 1 + .12 * clamp(1 - (math.ceil(left) - left) / .16) if left > 0 else 1
    c.save(); c.translate(cx, cy); c.scale(beat, beat)
    c.drawCircle(0, 12, r + 6, P('#000000', 90, blur=24)); c.drawCircle(0, 0, r, P(INK)); c.drawCircle(0, 0, r - 22, P('#ffffff', 40, stroke=26))
    c.drawArc(skia.Rect.MakeLTRB(-r + 22, -r + 22, r - 22, r - 22), -90, -360 * frac, False, P(GOLD if left > 1 else RED, stroke=26))
    text(c, str(n), 0, r * .42, r * 1.25, '#ffffff' if left > 1 else '#ffd0d0', 900, 'c'); c.restore()


def k_read(K):
    first = K['name'].split()[0]
    def f(c, t):
        violet(c, t); brand_bar(c)
        title2(c, f'{first}, {K["age"]}, just said this.', 'You get 5 seconds.', 350, top_col='#ffffff', col=GOLD, size=70, sub_size=104)
        left = 5 - clamp(t - C0, 0, 5)
        by = quote_card(c, K, 540)
        face(c, 150, by + 6, 86, K['skin'], K['hair'], K['style'], 'pain', t); c.drawCircle(150, by + 6, 90, P('#ffffff', stroke=8))
        pill(c, 430, by + 16, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 38)
        clock(c, 540, 1478, 190, left, t)
        text(c, 'SECONDS LEFT' if left > 0 else '', 540, 1750, 44, '#ffffff', 900, 'c', a=220)
        if left <= 0:
            k = pop((t - C0 - 5) / .2); c.save(); c.translate(540, 1488); c.scale(k, k); c.rotate(-6)
            rr(c, -330, -80, 660, 160, 28, P('#ffffff')); rr(c, -316, -66, 632, 132, 20, P(RED, stroke=10)); text(c, 'TIME’S UP', 0, 32, 96, RED, 900, 'c'); c.restore()
    return f


def k_gone(K):
    first = K['name'].split()[0]
    def f(c, t):
        violet(c, t, ('#1a1247', '#4a136e')); brand_bar(c)
        title2(c, 'Time’s up.', f'What did {first} say?', 368, top_col=RED, col='#ffffff', size=104, sub_size=92, a=255 * ease((t + .1) / .25))
        by = quote_card(c, K, 590, redact=clamp(t / .9) * 1.15, t=t)
        for j in range(3):
            k = pop((t - 1.0 - j * .18) / .3)
            if k > 0: c.save(); c.translate(300 + j * 240, by + 190 + math.sin(t * 4 + j) * 12); c.scale(k, k); c.drawCircle(0, 0, 96, P(GOLD)); text(c, '?', 0, 50, 140, INK, 900, 'c'); c.restore()
        if t > 1.7: pill(c, 540, by + 420, 'No rewinding.', '#ffffff', INK, 58, pop((t - 1.7) / .3))
    return f


def padlock(c, cx, cy, s, col=INK):
    c.drawArc(skia.Rect.MakeXYWH(cx - s * .3, cy - s * .62, s * .6, s * .7), 180, 180, False, P(col, stroke=s * .13)); rr(c, cx - s * .42, cy - s * .26, s * .84, s * .66, s * .12, P(col))
    c.drawCircle(cx, cy + s * .04, s * .09, P('#ffffff'))


def k_chart(K):
    nm = f"{K['name']}, {K['age']}"; tc = TRI[K['triage']]
    rows = [('Problem', K['problem']), ('Triage', str(K['triage'])), ('Level', K['level'])]
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, 'Here’s what you do get.', nm + '.', 356, a=255 * ease((t + .1) / .3), size=76, sub_size=100, top_col='#ffffff', col=GOLD)
        card(c, 60, 560, 960, 930, 48)
        ring = (t * .9) % 1; c.drawCircle(220, 720, 104 + ring * 40, P(tc, 150 * (1 - ring), stroke=8))
        face(c, 220, 720, 104, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, 'PATIENT CHART', 370, 690, 34, '#8a9bab', 900); text(c, K['name'], 370, 770, fit(K['name'], 76, 600), INK, 900)
        for j, (lab, val) in enumerate(rows):
            k = ease((t - .3 - j * .3) / .25)
            if k <= 0: continue
            y = 880 + j * 130; c.save(); c.translate((1 - k) * 500, 0)
            c.drawLine(110, y - 26, 970, y - 26, P('#e4eaf0', stroke=3)); text(c, lab, 110, y + 56, 46, '#5b7083', 800)
            if lab == 'Triage': rr(c, 970 - 110, y, 110, 84, 22, P(tc)); text(c, val, 915, y + 62, 60, INK if K['triage'] == 3 else '#ffffff', 900, 'c')
            else: text(c, val, 970, y + 60, 56, INK, 900, 'r')
            c.restore()
        if t > 1.5:
            k = pop((t - 1.5) / .3); c.save(); c.translate(540, 1368); c.scale(k, k)
            rr(c, -440, -84, 880, 168, 32, P(INK)); rr(c, -440, -84, 880, 168, 32, P(GOLD, stroke=8)); text(c, 'Diagnosis', -400, 20, 50, '#ffffff', 800)
            padlock(c, 150, 8, 92, GOLD); text(c, '? ? ?', 330, 28, 72, GOLD, 900, 'c'); c.restore()
        if t > 2.3: pill(c, 540, 1590, 'That part is your job.', GOLD, INK, 50, pop((t - 2.3) / .3))
    return f


def k_moves(K):
    def f(c, t):
        violet(c, t, ('#12214f', '#3b1a78')); brand_bar(c)
        title2(c, 'Your turn, Dr John Smith.', '4 moves.', 356, a=255 * ease((t + .1) / .3), size=72, sub_size=104, top_col='#ffffff', col=GOLD)
        for i, (ic, lab, sub) in enumerate(case.TILES):
            k = pop((t - .45 - i * .55) / .3)
            if k <= 0: continue
            x = 60 + (i % 2) * 490; y = 600 + (i // 2) * 400; now = int((t - .45) / .55) == i and t < 2.7
            c.save(); c.translate(x + 235, y + 185); c.scale(k * (1.04 if now else 1), k * (1.04 if now else 1))
            rr(c, -235, -173, 470, 370, 44, P('#000000', 110, blur=18)); rr(c, -235, -185, 470, 370, 44, grad(-235, -185, 235, 185, MOVE_BG[i])); rr(c, -235, -185, 470, 370, 44, P(GOLD if now else '#ffffff', 255 if now else 190, stroke=10 if now else 5))
            c.drawCircle(0, -60, 84, P('#ffffff', 46)); icon(c, ic, 0, -60, 108)
            text(c, lab, 0, 96, 76, '#ffffff', 900, 'c'); text(c, sub, 0, 146, fit(sub, 32, 420, 800), '#ffffff', 800, 'c', a=225)
            c.drawCircle(-180, -130, 34, P(GOLD)); text(c, str(i + 1), -180, -114, 44, INK, 900, 'c'); c.restore()
        c.drawCircle(540, 1560, 200, P(TEAL, 50, blur=70))
        doctor(c, 540, 1800, .62, 'resident', t, la=10, ra=-150 + math.sin(t * 6) * 12 if t > 2.7 else -12, mood='happy')
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_read(K), D0), (k_gone(K), D1), (k_chart(K), D2), (k_moves(K), D3), (cta2('5 seconds to read it.', '4 moves to solve it.'), D4)]


def script(K):
    first = K['name'].split()[0]; a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    he = 'she' if K['style'] in ('long', 'bob') else 'he'
    return [(C0 + .1, K['quote'], 4.9), (a + .15, f"Time's up. What did {he} say?", D1 - .4), (b + .2, f"{K['name']}, {K['age']}. {K['problem']}. Triage {K['triage']}.", D2 - .5),
            (c_ + .15, 'Your turn. Talk. Examine. Tests. Treat.', D3 - .4), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D4 - .3)]


def soundtrack(K, SC, wav):
    import sound
    a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    cues = [(.02, 'impact')] + [(C0 + i, 'tick') for i in range(5)] + [(C0 + 4.5, 'tick'), (C0 + 4.75, 'tick'), (C0 + 5, 'beep'), (a - .6, 'riser'), (a, 'impact'), (a + 1.0, 'pop'), (a + 1.18, 'pop'), (a + 1.36, 'pop'), (a + 1.7, 'ding')]
    cues += [(b - .2, 'whoosh')] + [(b + .3 + i * .3, 'pop') for i in range(3)] + [(b + 1.5, 'impact'), (b + 2.3, 'ding')]
    cues += [(c_ - .2, 'whoosh')] + [(c_ + .45 + i * .55, f'step:{i + 1}') for i in range(4)] + [(e - .7, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


def comp(SC, i):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, 2.4), (0, 4.9), (0, 5.4), (1, 0.4), (1, 3.0), (2, 1.0), (2, 3.9), (3, 1.2), (3, 3.7), (4, 3.0)]
        contact_sheet([frame(comp(SC, i), t) for i, t in pts], sys.argv[3], 6)
    elif sys.argv[2] == 'frame':
        save_jpg(frame(comp(SC, int(sys.argv[3])), float(sys.argv[4])), sys.argv[5])
    elif sys.argv[2] == 'phonemes':
        import sound
        for _, l, _ in script(K): print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[2]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(K, SC, wav): print(r)
        import sound; print('voice engine:', sound.LAST_ENGINE, 'overruns:', sound.OVERRUNS)
        render_video([(comp(SC, i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
