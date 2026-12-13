"""Case variant 20 — "Victor, 58. Triage 1. One word at a time." Quote first, as kinetic type: from the very first
frame the patient's exact words hit the middle of the screen one giant word at a time, each replacing the last, inside
pulsing rings in the triage colour, while a row of dots fills and the whole sentence builds on a card underneath with
the current word lit. Then his chart slides in row by row (problem, triage and level from cases.json) and the last row,
Diagnosis, slams in padlocked ("You find it."), then the four moves on the clock, and the end card.
Never reveals or hints at the diagnosis. Music: tense.
Video: python3 case_20_one_word.py <case-id> <out.mp4>      Preview: python3 case_20_one_word.py <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from common import *
import case
from case import card, chip, TRI
from case_19_drop import padlock

D0, D1, D2, D3 = 6.2, 4.2, 3.9, 3.3
T0, STEP = .1, .4                      # first word, gap between words
SAY = {'victor-petrov': 'Tairing pain right through to my back, between my shoulder blades.'}   # voice only: Kokoro reads "Tearing" as crying


def back(c, t, tc):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, ['#120a14', '#2b0d18']))
    c.drawCircle(540, 800, 620, P(tc, 46 + 14 * math.sin(t * 5), blur=160))
    for i in range(4):                                                  # rings that never stop moving
        k = (t * .55 + i / 4) % 1
        c.drawCircle(540, 800, 160 + k * 560, P(tc, 120 * (1 - k), stroke=7))
    scenes._ecg(c, 0, W, 1640, t, tc, a=90, amp=60, w=5)


def k_word(K):
    first = K['name'].split()[0]; tc = TRI[K['triage']]
    ws = K['quote'].split(); n = len(ws); done = T0 + n * STEP
    size = 58; lines = wrap('“' + K['quote'] + '”', size, 900, 780); lh = 76; ch = 70 + len(lines) * lh
    def f(c, t):
        back(c, t, tc); brand_bar(c)
        title2(c, f'{first}, {K["age"]}. Triage {K["triage"]}.', 'One word at a time:', 356, size=104, sub_size=70, shadow=.45)
        i = min(n - 1, max(0, int((t - T0) / STEP))); dt = t - T0 - i * STEP
        if t < done:
            w = ws[i].strip('.,'); s = fit(w.upper(), 260, 960); k = pop(clamp(dt / .16) * .999 + .001)
            c.save(); c.translate(540, 800 + s * .35); c.scale(.55 + .45 * k, .55 + .45 * k); c.rotate((-3 if i % 2 else 3) * (1 - clamp(dt / .2)))
            text(c, w.upper(), 0, 0, s, GOLD if i % 2 else '#ffffff', 900, 'c', shadow=.6); c.restore()
        else:
            k = pop((t - done) / .3)
            c.save(); c.translate(540, 800); c.scale(k, k); c.rotate(-3)
            rr(c, -400, -112, 800, 224, 30, P('#ffffff', 240)); rr(c, -400, -112, 800, 224, 30, P(tc, stroke=12))
            text(c, "HE'S YOUR", 0, -14, 84, tc, 900, 'c'); text(c, 'PATIENT NOW.', 0, 76, 84, tc, 900, 'c'); c.restore()
        got = min(n, i + 1) if t >= T0 else 0
        for j in range(n):                                              # dots: one per word
            x = 540 + (j - (n - 1) / 2) * 56; on = j < got
            c.drawCircle(x, 1030, 17 if on else 12, P(GOLD if on else '#ffffff', 255 if on else 70))
        card(c, 100, 1090, 880, ch, 40)
        cnt = 0
        for li, ln in enumerate(lines):                                 # the sentence so far, current word lit
            x = 540 - tw(ln, size, 900) / 2
            for w in ln.split():
                if cnt < got: text(c, w, x, 1090 + 88 + li * lh, size, tc if (cnt == i and t < done) else INK, 900)
                x += tw(w + ' ', size, 900); cnt += 1
        if t > done + .5:
            k = pop((t - done - .5) / .3); lab = 'DR JOHN SMITH  ·  ON SHIFT'; w = tw(lab, 32) + 74
            c.save(); c.translate(540, 1090 + ch + 76); c.scale(k, k); chip(c, -w / 2, -29, lab, GOLD, INK, 32, dot=INK); c.restore()
    return f


def k_chart(K):
    tc = TRI[K['triage']]; nm = f"{K['name']}, {K['age']}"
    rows = [('PROBLEM', K['problem']), ('TRIAGE', str(K['triage'])), ('LEVEL', K['level']), ('DIAGNOSIS', None)]
    def f(c, t):
        case.bg(c, t); brand_bar(c)
        title2(c, nm + '.', 'One thing is missing.', 356, a=255 * ease((t + .1) / .3), size=96, sub_size=78)
        ring = (t * .9) % 1
        c.drawCircle(540, 640, 104 + ring * 44, P(tc, 150 * (1 - ring), stroke=8))
        face(c, 540, 640, 104, K['skin'], K['hair'], K['style'], 'pain', t)
        for i, (lab, val) in enumerate(rows):
            st = .3 + i * .42 + (.3 if val is None else 0)
            if t < st: continue
            p = ease((t - st) / .25); y = 790 + i * 128; dx = (1 - p) * (700 if i % 2 == 0 else -700)
            c.save(); c.translate(dx, 0)
            if val is None:
                wob = math.sin(t * 24) * 6 * clamp(st + .9 - t)
                rr(c, 96 + wob, y + 10, 888, 112, 28, P('#000000', 100, blur=16)); rr(c, 96 + wob, y, 888, 112, 28, P('#2a1030')); rr(c, 96 + wob, y, 888, 112, 28, P(case.RED, stroke=7))
                text(c, lab, 134 + wob, y + 72, 40, '#ffffff', 900)
                for j in range(5): rr(c, 440 + j * 76 + wob, y + 30, 60, 52, 12, P('#ffffff', 60))
                padlock(c, 904 + wob, y + 68, 1.0)
            else:
                rr(c, 96, y + 10, 888, 112, 28, P('#000000', 90, blur=16)); rr(c, 96, y, 888, 112, 28, P('#ffffff'))
                text(c, lab, 134, y + 72, 36, '#5b7083', 900)
                if lab == 'TRIAGE':
                    c.drawCircle(908, y + 56, 40, P(tc)); text(c, val, 908, y + 76, 56, '#ffffff', 900, 'c')
                else: text(c, val, 946, y + 76, fit(val, 58, 520), INK, 900, 'r')
            c.restore()
        if t > 2.6:
            k = clamp((t - 2.6) / .2); s = 2.2 - 1.2 * k
            c.save(); c.translate(620, 1420); c.rotate(-6); c.scale(s, s)
            rr(c, -270, -64, 540, 128, 18, P('#ffffff', 240 * k)); rr(c, -270, -64, 540, 128, 18, P(case.RED, 255 * k, stroke=10))
            text(c, 'YOU FIND IT.', 0, 28, 80, case.RED, 900, 'c', a=255 * k); c.restore()
        doctor(c, 170, 1620, .42, 'resident', t, la=10, ra=-12, mood='ok')
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_word(K), D0), (k_chart(K), D1), (case.s_move(K), D2), (cta2(f'{first} is still waiting.', 'Your move, doctor.'), D3)]


def script(K):
    a, b, e = D0, D0 + D1, D0 + D1 + D2
    return [(.12, SAY.get(K['id'], K['quote']), D0 - .9), (a + .2, f"{K['problem']}. Triage {K['triage']}. The diagnosis? You find it.", D1 - .5),
            (b + .2, 'Four moves. Talk. Examine. Tests. Treat.', D2 - .5), (e + .15, 'Your move, doctor. Bedside Bay. Play free.', D3 - .25)]


def soundtrack(K, SC, wav):
    import sound
    a, b, e = D0, D0 + D1, D0 + D1 + D2; n = len(K['quote'].split())
    cues = [(T0 + i * STEP, 'pop' if i % 2 == 0 else 'tick') for i in range(n)] + [(T0 + n * STEP, 'impact'), (a - .7, 'riser'), (a, 'whoosh')]
    cues += [(a + .3 + i * .42, 'pop') for i in range(3)] + [(a + 1.86, 'impact'), (a + 2.6, 'impact'), (b, 'whoosh')]
    cues += [(b + .25 + i * .32, f'step:{i + 1}') for i in range(4)] + [(b + 1.7 + i * .5, 'tick') for i in range(4)] + [(e - .6, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'tense', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


def comp(SC, i):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, .7), (0, 2.3), (0, 4.3), (0, 5.9), (1, 0.6), (1, 1.9), (1, 4.0), (2, 1.0), (2, 3.6), (3, 3.0)]
        contact_sheet([frame(comp(SC, i), t) for i, t in pts], sys.argv[3], 6)
    elif sys.argv[2] == 'frame':
        save_jpg(frame(comp(SC, int(sys.argv[3])), float(sys.argv[4])), sys.argv[5])
    elif sys.argv[2] == 'phonemes':
        import sound
        for _, l, _ in script(K): print(l, '->', sound.phonemes(l))
    else:
        out = sys.argv[2]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(K, SC, wav): print(r)
        import sound; print('ENGINE', sound.LAST_ENGINE, 'OVERRUNS', sound.OVERRUNS)
        render_video([(comp(SC, i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
