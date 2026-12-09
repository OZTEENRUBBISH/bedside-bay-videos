"""Case variant 17 — "She just walked in. Listen." Planned extra from the 7 Dec review (quote on screen from the very first
frame, word by word, before anything is explained). One word at a time on a big tilting card that changes colour with
every word, a row of dots filling up, and the sentence building underneath while Dr John Smith listens. The card then
turns dark: "Now what?" Then the patient's card (name, age, problem, triage and level from cases.json), "She talked.
Your turn." with the four moves as a 2x2 of coloured tiles, and Dr John Smith under three question marks: nobody tells
you the diagnosis. Never reveals or hints at the diagnosis.
Music: upbeat.
Video: python3 case_17_listen.py <case-id> <out.mp4>      Preview: python3 case_17_listen.py <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>       Voice check: ... <case-id> phonemes"""
from common import *
import case
from case import card, chip, TRI, TILES

D0, D1, D2, D3, D4 = 4.7, 3.8, 4.0, 3.2, 3.3
W0, WSTEP = .12, .3       # first word, then one word every WSTEP seconds (matches the voice)
RED = '#e5484d'
CARDS = ['#ffffff', '#ffd774', '#bfe9e4', '#ffe9b0']   # similar brightness on purpose: a colour change, not a flash
COLS = [TEAL, '#3a8fd6', '#8a63d2', RED]


def pron(K):
    return ('She', 'her') if K['style'] in ('long', 'bob') else ('He', 'his')


def k_listen(K):
    words = K['quote'].split(); N = len(words); first = K['name'].split()[0]
    END = W0 + N * WSTEP + .15; tsize = 54
    tl = wrap('“' + K['quote'] + '”', tsize, 800, 900); head = f'{first}, {K["age"]}, just walked in.'
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        text(c, head, 540, 356, fit(head, 66, 960), '#ffffff', 900, 'c', shadow=.35)
        text(c, 'Listen.', 540, 462, 104, GOLD, 900, 'c', shadow=.35)
        n = min(N, 1 + int(max(0, t - W0) / WSTEP)); i = n - 1; done = t > END
        tt = t - W0 - i * WSTEP if i else t + .2
        s = pop((t - END) / .3) if done else lerp(.84, 1, ease(tt / .12))
        c.save(); c.translate(540, 790); c.rotate(0 if done else (-2.2, 2.2)[i % 2]); c.scale(s, s)
        rr(c, -480, -240 + 16, 960, 480, 64, P('#000000', 120, blur=30)); rr(c, -480, -240, 960, 480, 64, P(INK if done else CARDS[i % 4]))
        if done: rr(c, -480, -240, 960, 480, 64, P(GOLD, stroke=10))
        w = 'Now what?' if done else words[i]; sz = fit(w, 290, 860)
        text(c, w, 0, sz * .34, sz, GOLD if done else INK, 900, 'c'); c.restore()
        x0 = 540 - (N - 1) * 27                                                     # one dot per word
        for j in range(N):
            c.drawCircle(x0 + j * 54, 1100, 15 if j == i and not done else 11, P(GOLD if j < n else '#ffffff', 255 if j < n else 70))
        j = 0                                                                       # the sentence so far
        for li, ln in enumerate(tl):
            x = 540 - tw(ln, tsize, 800) / 2
            for w in ln.split():
                if j < n: text(c, w, x, 1196 + li * 68, tsize, GOLD if j == i and not done else '#ffffff', 800)
                x += tw(w + ' ', tsize, 800); j += 1
        ring = (t * 1.6) % 1
        if not done: c.drawCircle(170, 1470, 92 + ring * 44, P('#ffffff', 150 * (1 - ring), stroke=6))
        face(c, 170, 1470, 92, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, first, 286, 1466, 50, '#ffffff', 900, shadow=.35); text(c, 'talking' if not done else 'waiting', 288, 1514, 36, '#bfe9e4', 800)
        doctor(c, 880, 1600, .4, 'resident', t, la=10, ra=-12, mood='ok', flip=True)
        text(c, 'Dr John Smith', 770, 1466, 36, '#ffffff', 900, 'r', shadow=.35); text(c, 'listening' if not done else 'your turn', 770, 1512, 36, GOLD, 800, 'r')
    return f


def k_card(K):
    q = '“' + K['quote'] + '”'; nm = f"{K['name']}, {K['age']}."; tc = TRI[K['triage']]; she, her = pron(K)
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, nm, f'{she}’s your patient now.', 368, a=255 * ease((t + .1) / .3), size=104, sub_size=76)
        kk = pop(t / .45); c.save(); c.translate(540, 940); c.scale(kk, kk); c.translate(-540, -940)
        card(c, 60, 570, 960, 760, 48)
        ring = (t * .9) % 1
        c.drawCircle(260, 800, 150 + ring * 40, P(tc, 150 * (1 - ring), stroke=8))
        face(c, 260, 800, 150, K['skin'], K['hair'], K['style'], 'pain', t)
        labs = [(K['problem'], '#e2f4f1', TEAL_D), (f"Triage {K['triage']}", tc, INK if K['triage'] == 3 else '#ffffff'), (f"Level: {K['level']}", '#eef2f6', '#5b7083')]
        for j, (l, b, fg) in enumerate(labs):
            k = pop((t - .4 - j * .22) / .3)
            if k <= 0: continue
            c.save(); c.translate(470, 660 + j * 104); c.scale(k, k); chip(c, 0, 0, l, b, fg, fit(l, 50, 400, 800)); c.restore()
        c.drawLine(110, 1010, 970, 1010, P('#e4eaf0', stroke=3))
        text(c, f'In {her} words', 110, 1072, 32, '#5b7083', 800)
        size = 52; lines = wrap(q, size, 800, 860)
        for i, ln in enumerate(lines[:3]): text(c, ln, 110, 1144 + i * 68, size, INK, 800, a=255 * ease((t - .9) / .4))
        c.restore()
        if t > 1.7:
            k2 = pop((t - 1.7) / .4); lab = 'DR JOHN SMITH  ·  ON SHIFT'; w = tw(lab, 32) + 74
            c.save(); c.translate(540, 1420); c.scale(k2, k2); chip(c, -w / 2, -29, lab, '#ffffff', INK, 32, dot=TEAL); c.restore()
    return f


def k_turn(K):
    she, _ = pron(K)
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, f'{she} talked.', 'Your turn. 4 moves.', 376, a=255 * ease((t + .1) / .3), size=120, sub_size=92, top_col='#9fb8c8', col=GOLD)
        active = int(max(0, t - 2.0) / .45) % 4
        for i, (ic, lab, sub) in enumerate(TILES):
            k = pop((t - .45 - i * .36) / .35)
            if k <= 0: continue
            x = 60 + (i % 2) * 490; y = 600 + (i // 2) * 350; on = t > 2.0 and i == active
            c.save(); c.translate(x + 235, y + 160); c.scale(k * (1.04 if on else 1), k * (1.04 if on else 1)); c.translate(-235, -160)
            rr(c, 0, 12, 470, 320, 48, P('#000000', 100, blur=22)); rr(c, 0, 0, 470, 320, 48, P(COLS[i]))
            if on: rr(c, 0, 0, 470, 320, 48, P('#ffffff', stroke=10))
            c.drawCircle(100, 104, 66, P('#ffffff', 60)); icon(c, ic, 100, 104, 82)
            c.drawCircle(410, 60, 30, P('#ffffff')); text(c, str(i + 1), 410, 76, 40, COLS[i], 900, 'c')
            text(c, lab, 40, 232, 68, '#ffffff', 900); text(c, sub, 42, 284, fit(sub, 34, 400, 800), '#ffffff', 800)
            c.restore()
        doctor(c, 540, 1640, .42, 'resident', t, la=150 - math.sin(t * 6) * 12 if t > 2.0 else 12, ra=-150 + math.sin(t * 6) * 12 if t > 2.0 else -12, mood='happy')
    return f


def k_nobody(K):
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, 'Nobody tells you', 'the diagnosis.', 368, a=255 * ease((t + .1) / .3), size=92, sub_size=96, top_col='#ffffff', col=GOLD)
        c.drawCircle(540, 1150, 330, P(TEAL, 50, blur=100))
        doctor(c, 540, 1560, 1.0, 'resident', t, la=12, ra=-128, mood='ok')
        for i, (x, y, sz) in enumerate(((250, 880, 170), (540, 760, 230), (830, 880, 170))):
            k = pop((t - .35 - i * .3) / .3)
            if k <= 0: continue
            bob = math.sin(t * 3 + i * 1.3) * 12
            c.save(); c.translate(x, y + bob); c.scale(k, k); c.rotate((-12, 0, 12)[i])
            c.drawCircle(0, -sz * .3, sz * .62, P('#000000', 70, blur=16)); c.drawCircle(0, -sz * .34, sz * .6, P(GOLD if i == 1 else '#ffffff'))
            text(c, '?', 0, 0, sz, INK, 900, 'c'); c.restore()
        if t > 1.6: pill(c, 540, 1470, 'Work it out, Dr John Smith.', '#ffffff', INK, 44, pop((t - 1.6) / .3))
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_listen(K), D0), (k_card(K), D1), (k_turn(K), D2), (k_nobody(K), D3), (cta2(f'{first} is still talking.', 'Go and listen.'), D4)]


def script(K):
    she, _ = pron(K); a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    return [(W0, K['quote'], 3.3), (W0 + 3.55, 'Now what?', .9), (a + .2, f"{K['name']}, {K['age']}. {K['problem']}. Triage {K['triage']}.", D1 - .5),
            (b + .15, f'{she} talked. Your turn. Talk. Examine. Tests. Treat.', D2 - .4), (c_ + .2, 'Nobody tells you the diagnosis.', D3 - .5),
            (e + .15, 'Bedside Bay. Play free.', D4 - .4)]


def soundtrack(K, SC, wav):
    import sound
    a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3; n = len(K['quote'].split())
    cues = [(W0 + i * WSTEP, 'tick' if i % 2 else 'pop') for i in range(n)] + [(W0 + n * WSTEP + .15, 'impact'), (a - .6, 'riser'), (a, 'whoosh')]
    cues += [(a + .4 + i * .22, 'pop') for i in range(3)] + [(a + 1.7, 'ding'), (b - .15, 'whoosh')] + [(b + .45 + i * .36, f'step:{i}') for i in range(4)]
    cues += [(c_, 'whoosh')] + [(c_ + .35 + i * .3, 'beep') for i in range(3)] + [(c_ + 1.6, 'pop'), (e - .7, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


def comp(SC, i):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, 1.4), (0, 3.2), (0, 4.4), (1, 0.2), (1, 3.5), (2, 1.2), (2, 3.6), (3, 0.9), (3, 3.0), (4, 3.0)]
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
