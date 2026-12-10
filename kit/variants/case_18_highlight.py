"""Case variant 18 — "Pick one word." Quote first, on Dr John Smith's notepad: the patient's exact words fill a ruled
page in giant ink type from the very first frame, and a yellow highlighter sweeps over four of the patient's own
phrases one after another while the voice reads the quote. The viewer is asked which word they would ask about first.
Then the patient's card (name, age, problem, triage and level from cases.json), the four highlighted phrases as torn
paper strips lettered A to D ("Comment yours."), the four moves (Talk, Examine, Tests, Treat) and the end card.
Never reveals or hints at the diagnosis: the highlighted phrases are only the patient's own words, and none is marked
as the right one. Music: bright.
Video: python3 case_18_highlight.py <case-id> <out.mp4>      Preview: python3 case_18_highlight.py <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>           Voice check: ... <case-id> phonemes"""
from common import *
import case
from case import card, chip, TRI

D0, D1, D2, D3, D4 = 5.4, 3.5, 3.9, 3.5, 3.3
HL = {'jack-thompson': ['bit me', 'ankle', 'hay shed', 'I think'],
      'paul-morgan': ['lots of floaters', 'dark curtain', 'left eye', 'now'],
      'tom-silva': []}
HT = [.9, 1.75, 2.6, 3.5]     # when each highlight starts (follows the voice)
YEL, PAPER, RULE = '#ffe14d', '#fff8e3', '#b9d4ee'
TILE_BG = [['#0f8f84', '#0a4f4a'], ['#2f7fc4', '#143a66'], ['#7650c0', '#33205e'], ['#d5444a', '#6a1a20']]


def strip(w): return w.strip('“”.,!?').lower()


def paper(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), P(PAPER))
    for y in range(470, H, 124): c.drawLine(0, y, W, y, P(RULE, 255, stroke=3, cap=False))
    c.drawLine(56, 300, 56, H, P('#f0a0a0', 255, stroke=4, cap=False))
    c.drawRect(skia.Rect.MakeWH(W, 300), grad(0, 0, W, 300, ['#0f2a43', '#0e4b55']))          # the pad's binding
    for i in range(9): c.drawCircle(100 + i * 110, 300, 17, P(PAPER)); rr(c, 92 + i * 110, 262, 16, 54, 8, P('#c9d2da'))


def marker(c, x, y, a=255):
    """A yellow highlighter pen with its tip at (x, y)."""
    c.save(); c.translate(x, y); c.rotate(32)
    rr(c, -24, -300, 64, 250, 22, P('#000000', 50 * a / 255, blur=10))
    rr(c, -32, -310, 64, 250, 22, P('#f5c400', a)); rr(c, -32, -310, 64, 70, 22, P(INK, a)); rr(c, -24, -70, 48, 44, 8, P('#33475b', a))
    tip = skia.Path(); tip.moveTo(-18, -28); tip.lineTo(18, -28); tip.lineTo(10, 4); tip.lineTo(-14, 0); tip.close(); c.drawPath(tip, P(YEL, a))
    c.restore()


def layout(K, size, maxw=940, x0=84, y0=560):
    """[(word, x, baseline, width)] for the quote, and the line count."""
    lines = wrap('“' + K['quote'] + '”', size, 900, maxw); out = []
    for li, ln in enumerate(lines):
        x = x0
        for w in ln.split(): out.append((w, x, y0 + li * 124, tw(w, size, 900))); x += tw(w + ' ', size, 900)
    return out, len(lines)


def spans(K, words):
    """For each highlighted phrase: the word boxes it covers, as [(x, baseline, w)] merged per line."""
    res = []; toks = [strip(w[0]) for w in words]
    for ph in HL.get(K['id'], []):
        pt = [strip(x) for x in ph.split()]
        for i in range(len(toks) - len(pt) + 1):
            if toks[i:i + len(pt)] == pt:
                seg = {}
                for w, x, y, ww in words[i:i + len(pt)]:
                    a, b = seg.get(y, (x, x + ww)); seg[y] = (min(a, x), max(b, x + ww))
                res.append([(a, y, b - a) for y, (a, b) in sorted(seg.items())]); break
    return res


def k_page(K):
    first = K['name'].split()[0]; size = 112
    words, nl = layout(K, size)
    while nl > 6: size -= 6; words, nl = layout(K, size)
    sp = spans(K, words); ybot = 560 + nl * 124
    def f(c, t):
        paper(c, t); brand_bar(c, 96)
        text(c, f'{first}, {K["age"]}, just said this:', 84, 436, 58, INK, 900)
        tipx = tipy = None
        for j, segs in enumerate(sp):
            k = eio((t - HT[j]) / .45)
            if k <= 0: continue
            tot = sum(s[2] for s in segs); done = k * tot
            for x, y, w in segs:
                d = min(w, done); done -= d
                if d > 0:
                    rr(c, x - 12, y - size * .86, d + 24, size * 1.08, 14, P(YEL))
                    if k < 1: tipx, tipy = x + d + 12, y - size * .2
        for w, x, y, ww in words: text(c, w, x, y, size, INK, 900)
        if tipx is not None: marker(c, tipx, tipy)
        c.drawCircle(860, ybot + 330, 200, P(TEAL, 46, blur=70))
        doctor(c, 860, ybot + 560, .66, 'resident', t, la=10, ra=-12 if t < 4.2 else -150 + math.sin(t * 7) * 10, mood='ok')
        pill(c, 860, ybot + 606, 'Dr John Smith', INK, '#ffffff', 32)
        k = 1 + .04 * math.sin(t * 6)
        c.save(); c.translate(380, ybot + 150); c.scale(k, k); c.rotate(-3)
        rr(c, -310, -110 + 10, 620, 220, 34, P('#000000', 70, blur=18)); rr(c, -310, -110, 620, 220, 34, P(INK))
        text(c, 'Which word do you', 0, -20, 58, '#ffffff', 900, 'c'); text(c, 'ask about first?', 0, 56, 62, YEL, 900, 'c'); c.restore()
        n = sum(1 for j in range(len(sp)) if t > HT[j] + .45)
        if n: pill(c, 250, ybot + 340, f'{n} of {len(sp)} highlighted', YEL, INK, 38)
    return f


def k_card(K):
    q = '“' + K['quote'] + '”'; nm = f"{K['name']}, {K['age']}"; tc = TRI[K['triage']]
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, 'Now meet him.' if K['id'] in ('jack-thompson', 'paul-morgan', 'tom-silva') else 'Now meet your patient.', nm + '.', 356,
               a=255 * ease((t + .1) / .3), size=84, sub_size=100, top_col='#ffffff', col=GOLD)
        kk = pop(t / .45); c.save(); c.translate(540, 980); c.scale(kk, kk); c.rotate(-2); c.translate(-540, -980)
        card(c, 90, 560, 900, 790, 48, col=PAPER)
        rr(c, 380, 530, 320, 70, 14, P(YEL, 235))                                        # a strip of highlighter tape
        ring = (t * .9) % 1
        c.drawCircle(540, 790, 150 + ring * 50, P(tc, 150 * (1 - ring), stroke=8))
        face(c, 540, 790, 150, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, nm, 540, 1030, fit(nm, 80, 820), INK, 900, 'c')
        labs = [(K['problem'], '#d9f0ec', TEAL_D), (f"Triage {K['triage']}", tc, INK if K['triage'] == 3 else '#ffffff'), (f"Level: {K['level']}", '#e6ebf0', '#5b7083')]
        tot = sum(tw(l, 34) + 44 for l, _, _ in labs) + 28; x = 540 - tot / 2
        for j, (l, b, fg) in enumerate(labs):
            if t > .35 + j * .15: chip(c, x, 1064, l, b, fg, 34)
            x += tw(l, 34) + 44 + 14
        c.drawLine(140, 1160, 940, 1160, P(RULE, stroke=3))
        lines = wrap(q, 42, 700, 780)
        for i, ln in enumerate(lines[:3]): text(c, ln, 540, 1222 + i * 56, 42, '#33475b', 700, 'c', a=255 * ease((t - .6) / .4))
        c.restore()
        if t > 1.5:
            k2 = pop((t - 1.5) / .4); lab = 'DR JOHN SMITH  ·  YOUR PATIENT NOW'; w = tw(lab, 30) + 74
            c.save(); c.translate(540, 1450); c.scale(k2, k2); chip(c, -w / 2, -28, lab, '#ffffff', INK, 30, dot=TEAL); c.restore()
    return f


def k_pick(K):
    phs = HL.get(K['id'], []); rot = [-3, 2, -2, 3]
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, 'Pick one word.', 'Comment yours.', 368, a=255 * ease((t + .1) / .3), size=118, sub_size=92)
        c.drawCircle(860, 1180, 250, P(TEAL, 40, blur=80))
        doctor(c, 860, 1500, .78, 'resident', t, la=10, ra=-150 + math.sin(t * 6) * 12 if t > 2.4 else -12, mood='ok')
        for i, ph in enumerate(phs):
            k = pop((t - .35 - i * .5) / .3)
            if k <= 0: continue
            y = 600 + i * 190
            c.save(); c.translate(370, y + 80); c.scale(k, k); c.rotate(rot[i])
            rr(c, -310, -76 + 10, 620, 152, 16, P('#000000', 90, blur=16)); rr(c, -310, -76, 620, 152, 16, P(PAPER))
            s = fit(ph, 76, 420); w = tw(ph, s, 900)
            rr(c, -100 - 14, -s * .62, w + 28, s * 1.2, 12, P(YEL)); text(c, ph, -100, s * .34, s, INK, 900)
            c.drawCircle(-220, 0, 54, P(INK)); text(c, 'ABCD'[i], -220, 24, 66, YEL, 900, 'c')
            c.restore()
        if t > 2.5:
            k = pop((t - 2.5) / .3)
            c.save(); c.translate(540, 1436); c.scale(k, k)
            rr(c, -440, -56 + 8, 880, 112, 56, P('#000000', 80, blur=14)); rr(c, -440, -56, 880, 112, 56, P('#ffffff'))
            text(c, 'Nobody tells you the diagnosis.', 0, 18, 50, case.RED, 900, 'c'); c.restore()
    return f


def k_moves(K):
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        a = 255 * ease((t + .1) / .3)
        text(c, 'Then you get', 540, 340, 80, '#ffffff', 900, 'c', a=a, shadow=.35); text(c, '4 moves.', 540, 480, 140, GOLD, 900, 'c', a=a, shadow=.35)
        for i, (ic, lab, sub) in enumerate(case.TILES):
            k = pop((t - .4 - i * .5) / .3)
            if k <= 0: continue
            x = 60 + (i % 2) * 500; y = 610 + (i // 2) * 330
            c.save(); c.translate(x + 230, y + 150); c.scale(k, k)
            rr(c, -230 + 6, -150 + 14, 460, 300, 44, P('#000000', 100, blur=18)); rr(c, -230, -150, 460, 300, 44, grad(-230, -150, 230, 150, TILE_BG[i]))
            rr(c, -230, -150, 460, 300, 44, P('#ffffff', 200, stroke=6))
            c.drawCircle(0, -50, 78, P('#ffffff', 46)); icon(c, ic, 0, -50, 100)
            text(c, lab, 0, 82, 72, '#ffffff', 900, 'c'); text(c, sub, 0, 124, fit(sub, 30, 400, 800), '#ffffff', 800, 'c', a=225)
            c.drawCircle(-176, -98, 32, P(GOLD)); text(c, str(i + 1), -176, -84, 40, INK, 900, 'c')
            c.restore()
        doctor(c, 540, 1560, .5, 'resident', t, la=10, ra=-150 + math.sin(t * 6) * 12 if t > 2.4 else -12, mood='happy')
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_page(K), D0), (k_card(K), D1), (k_pick(K), D2), (k_moves(K), D3), (cta2(f'{first} is still waiting.', 'Go and ask.'), D4)]


def script(K):
    first = K['name'].split()[0]; a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    return [(.1, K['quote'], D0 - .5), (a + .2, f"{K['name']}, {K['age']}. {K['problem']}. Triage {K['triage']}.", D1 - .4),
            (b + .15, 'Pick one word. Which do you ask about first?', D2 - .4), (c_ + .15, 'Then four moves. Talk. Examine. Tests. Treat.', D3 - .3),
            (e + .15, f'{first} is still waiting. Bedside Bay. Play free.', D4 - .3)]


def soundtrack(K, SC, wav):
    import sound
    a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    cues = [(.02, 'pop')] + [(x, 'whoosh') for x in HT] + [(x + .45, 'tick') for x in HT] + [(4.3, 'ding'), (a - .6, 'riser'), (a, 'impact'), (a + 1.5, 'pop')]
    cues += [(b, 'whoosh')] + [(b + .35 + i * .5, 'pop') for i in range(4)] + [(b + 2.5, 'beep')]
    cues += [(c_, 'whoosh')] + [(c_ + .4 + i * .5, f'step:{i + 1}') for i in range(4)] + [(e - .6, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'bright', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


def comp(SC, i):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, 1.1), (0, 2.9), (0, 5.2), (1, 0.2), (1, 3.3), (2, 1.2), (2, 3.7), (3, 1.0), (3, 3.3), (4, 3.0)]
        contact_sheet([frame(comp(SC, i), t) for i, t in pts], sys.argv[3], 6)
    elif sys.argv[2] == 'frame':
        save_jpg(frame(comp(SC, int(sys.argv[3])), float(sys.argv[4])), sys.argv[5])
    elif sys.argv[2] == 'phonemes':
        import sound
        for _, l, _ in script(K): print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[2]; wav = out[:-4] + '.wav'
        for r in soundtrack(K, SC, wav): print(r)
        render_video([(comp(SC, i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
