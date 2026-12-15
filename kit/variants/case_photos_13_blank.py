"""Case photo set 13 — "Fill in the blank." A guessing game on the patient's own words (photo sets that ask the viewer
something do best). Slide 1: the patient's exact quote on a big card with one word blanked out, three words to pick from,
"Comment A, B or C". Slide 2: the answer, her exact words with the missing word lit up, and her patient card (name, age,
problem, triage, level). Slide 3: her chart, where one blank is still empty: Diagnosis. Nobody fills it in for you.
Slide 4: the four moves. Slide 5 is the end card.
Everything about the patient is copied from cases.json; the two wrong options are plain everyday words, not symptoms
from any case. Never reveals or hints at a diagnosis.
Usage: python3 case_photos_13_blank.py <case-id> <blank-word> <wrongA> <wrongC> <prefix> [sheet.jpg]  -> <prefix>-1.jpg ... -5.jpg"""
from common import *
import case
from case import bg, card, chip, TRI, RED
import case_photos_12_gym_bag as gym

GREY = '#5b7083'


def progress(c, n, x=60, y=1570, total=4):
    for i in range(total):
        rr(c, x + i * 64, y - 10, 50, 20, 10, P(GOLD if i < n else '#ffffff', 255 if i < n else 80))


def dashed(c, x, y, w, h, r, col, sw=7):
    p = P(col, stroke=sw); p.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), p)


def quote_blank(c, quote, word, cx, cy, maxw, size, mode):
    """The quote centred on (cx, cy), wrapped to maxw. mode 'blank': <word> becomes an empty dashed box; 'lit': it is highlighted."""
    toks = ('“' + quote + '”').split(); sp = tw(' ', size, 900) + 6; bw = max(tw(word, size, 900) + 70, 250)
    def width(tk): return bw if tk.strip('“”.,').lower() == word.lower() else tw(tk, size, 900)
    lines, cur, curw = [], [], 0
    for tk in toks:
        w = width(tk)
        if cur and curw + sp + w > maxw: lines.append((cur, curw)); cur, curw = [tk], w
        else: curw += (sp if cur else 0) + w; cur.append(tk)
    lines.append((cur, curw)); lh = size * 1.28
    y = cy - (len(lines) - 1) * lh / 2 + size * .34
    for toks_l, lw in lines:
        x = cx - lw / 2
        for tk in toks_l:
            w = width(tk)
            if tk.strip('“”.,').lower() == word.lower():
                by = y - size * .86; bh = size * 1.12
                if mode == 'blank':
                    rr(c, x, by, w, bh, 20, P('#fff3d1')); dashed(c, x, by, w, bh, 20, '#d99a1f'); text(c, '?', x + w / 2, y, size * .9, '#d99a1f', 900, 'c')
                else:
                    rr(c, x, by + 6, w, bh, 20, P('#000000', 60, blur=10)); rr(c, x, by, w, bh, 20, P(GOLD)); text(c, tk.strip('“”.,'), x + w / 2, y, size, INK, 900, 'c')
                tail = tk[len(tk.rstrip('“”.,')):]
                if tail: text(c, tail, x + w + 2, y, size, INK, 900)
            else:
                text(c, tk, x, y, size, INK, 900)
            x += w + sp
        y += lh
    return len(lines)


def p_hook(K, word, opts):
    first = K['name'].split()[0]
    def f(c, t=1.2):
        bg(c, t); brand_bar(c)
        title2(c, 'Fill in the blank.', f"{first}, {K['age']}, just told you:", 372, size=104, sub_size=74)
        card(c, 40, 560, 1000, 440, 48); rr(c, 40, 560, 1000, 440, 48, P(GOLD, stroke=10))
        quote_blank(c, K['quote'], word, 540, 790, 900, 80, 'blank')
        face(c, 130, 560, 74, K['skin'], K['hair'], K['style'], 'pain', t)
        for j, o in enumerate(opts):
            x = 60 + j * 330
            rr(c, x, 1060 + 12, 300, 200, 40, P('#000000', 90, blur=20)); rr(c, x, 1060, 300, 200, 40, P('#ffffff'))
            c.drawCircle(x + 150, 1060, 46, P(INK)); c.drawCircle(x + 150, 1060, 46, P(GOLD, stroke=6)); text(c, 'ABC'[j], x + 150, 1080, 56, GOLD, 900, 'c')
            text(c, o, x + 150, 1196, fit(o, 62, 260), INK, 900, 'c')
        pill(c, 540, 1366, 'Which word? Comment A, B or C', GOLD, INK, 52)
        text(c, 'You’re Dr John Smith.', 60, 1586, 40, '#ffffff', 900, shadow=.35)
        progress(c, 1, y=1500); swipe(c, 720, 1500)
    return f


def p_answer(K, word, opts):
    def f(c, t=2.0):
        bg(c, t); brand_bar(c); tc = TRI[K['triage']]; li = 'ABC'[opts.index(word)]
        title2(c, f'{li}. “{word.capitalize()}.”', f"{K['name'].split()[0]}’s exact words:", 380, size=120, sub_size=76)
        card(c, 40, 540, 1000, 420, 48)
        quote_blank(c, K['quote'], word, 540, 750, 900, 80, 'lit')
        card(c, 40, 1010, 1000, 330, 48)
        face(c, 200, 1175, 116, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, 'YOUR PATIENT', 360, 1090, 28, GREY, 900); text(c, f"{K['name']}, {K['age']}", 360, 1160, fit(f"{K['name']}, {K['age']}", 68, 640), INK, 900)
        x = 360; x += chip(c, x, 1190, K['problem'], '#e2f4f1', TEAL_D, 36) + 12; chip(c, x, 1190, f"Triage {K['triage']}", tc, INK if K['triage'] == 3 else '#ffffff', 36)
        chip(c, 360, 1262, f"Level: {K['level']}", '#eef2f6', GREY, 32)
        text(c, 'That was the easy blank.', 60, 1450, 60, '#ffffff', 900, shadow=.35)
        progress(c, 2); swipe(c, 720, 1540)
    return f


def p_chart(K, word, opts):
    def f(c, t=1.0):
        bg(c, t); brand_bar(c); tc = TRI[K['triage']]
        title2(c, 'One blank is still empty.', 'Nobody fills it in for you.', 376, size=92, sub_size=76, top_col='#ffffff', col=GOLD)
        c.save(); c.rotate(-1.2, 540, 980)
        card(c, 70, 540, 940, 850, 40)
        rr(c, 70, 540, 940, 110, 40, P(INK)); c.drawRect(skia.Rect.MakeXYWH(70, 600, 940, 50), P(INK)); text(c, 'PATIENT CHART', 120, 614, 44, '#ffffff', 900)
        face(c, 915, 596, 62, K['skin'], K['hair'], K['style'], 'pain', t)
        rows = [('Name', f"{K['name']}, {K['age']}", None), ('Problem', K['problem'], ('#e2f4f1', TEAL_D)), ('Triage', f"Triage {K['triage']}", (tc, INK if K['triage'] == 3 else '#ffffff')), ('Level', K['level'], ('#eef2f6', GREY))]
        for i, (lab, val, ch) in enumerate(rows):
            y = 670 + i * 116; text(c, lab, 120, y + 74, 42, GREY, 800)
            if ch: chip(c, 380, y + 24, val, ch[0], ch[1], 44)
            else: text(c, val, 384, y + 76, fit(val, 50, 580), INK, 900)
            c.drawLine(110, y + 116, 970, y + 116, P('#e4eaf0', stroke=3))
        y = 670 + 4 * 116
        text(c, 'Diagnosis', 120, y + 122, 50, RED, 900)
        rr(c, 410, y + 30, 540, 160, 26, P('#fff3d1')); dashed(c, 410, y + 30, 540, 160, 26, '#d99a1f', 8); text(c, '?', 680, y + 150, 120, '#d99a1f', 900, 'c')
        c.restore()
        text(c, 'That one is your job.', 60, 1480, 60, '#ffffff', 900, shadow=.35)
        progress(c, 3); swipe(c, 720, 1540)
    return f


def p_moves(K):
    first = K['name'].split()[0]
    def f(c, t=1.0):
        bg(c, t); brand_bar(c)
        title2(c, 'To fill it in, you get', '4 moves.', 366, size=84, sub_size=132, top_col='#ffffff', col=GOLD)
        for i, (ic, lab, sub) in enumerate(case.TILES):
            x = 60 + (i % 2) * 490; y = 590 + (i // 2) * 400
            rr(c, x, y + 12, 470, 370, 44, P('#000000', 90, blur=20)); rr(c, x, y, 470, 370, 44, P('#ffffff')); rr(c, x, y, 470, 16, 8, P(gym.COLS[i]))
            c.drawCircle(x + 235, y + 132, 84, P(gym.COLS[i])); icon(c, ic, x + 235, y + 132, 100, '#ffffff')
            c.drawCircle(x + 60, y + 66, 34, P(INK)); text(c, str(i + 1), x + 60, y + 81, 40, '#ffffff', 900, 'c')
            text(c, lab, x + 235, y + 284, 70, INK, 900, 'c'); text(c, sub, x + 235, y + 334, fit(sub, 32, 430, 700), GREY, 700, 'c')
        text(c, f'Where do you start with {first}?', 60, 1470, 50, '#ffffff', 900, shadow=.35)
        progress(c, 4); swipe(c, 720, 1540)
    return f


def slides(cid, word, wa, wc):
    K = {k['id']: k for k in case.json.load(open(os.path.join(KIT, 'cases.json')))}[cid]
    assert word.lower() in [w.strip('.,').lower() for w in K['quote'].split()]
    opts = [wa, word, wc]; first = K['name'].split()[0]
    end = cta2('Fill in the last blank.', f'{first} is in your ER.')
    ps = [p(K, word, opts) for p in (p_hook, p_answer, p_chart)]
    ps.append(p_moves(K))
    return K, [(lambda c, p=p: p(c)) for p in ps] + [lambda c: end(c, 3.0)]


if __name__ == '__main__':
    K, fns = slides(*sys.argv[1:5]); fr = save_slides(fns, sys.argv[5])
    if len(sys.argv) > 6: contact_sheet(fr, sys.argv[6], 5)
