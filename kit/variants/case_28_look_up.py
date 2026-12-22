"""Case variant 28 — "Now look up." Quote first, and the patient's own words are the gimmick: from the first frame his
exact words sit on a big card over a sunset screen with a large eye below reading them while the voice says them once.
Then the eye looks up, the camera follows and the card slides into two copies ("Look up. Now there are two.").
Then the patient's chart (name, age, problem, triage and level from cases.json) with a padlocked Diagnosis row, the
four moves (Talk, Examine, Tests, Treat) with Dr John Smith, and the end card. Never reveals the diagnosis.
Written for Kai Tanaka (his quote is about seeing double when he looks up). Music: bright.
Video: python3 case_28_look_up.py <case-id> <out.mp4>      Preview: python3 case_28_look_up.py <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>       Voice check: ... <case-id> phonemes"""
from common import *
import case
from case_22_five_seconds import quote_card, k_chart, k_moves

D0, D1, D2, D3, D4 = 4.9, 3.5, 4.1, 3.9, 3.3
UP = 3.7                 # the eye looks up here


def sunset(c, t, cols=('#ff8a3d', '#e0457b', '#5a2a8a')):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, list(cols)))
    c.drawCircle(540, 800, 620, P('#ffffff', 26, blur=150))
    for i in range(7):
        y = (i * 290 + t * 40) % 2030 - 60; c.drawLine(-20, y, W + 20, y - 160, P('#ffffff', 14, stroke=44, cap=False))


def eye(c, cx, cy, s, look, t):
    """A big cartoon eye. look = 0 (straight) .. 1 (looking up)."""
    c.drawOval(skia.Rect.MakeXYWH(cx - s, cy - s * .56 + 14, s * 2, s * 1.12), P('#000000', 90, blur=26))
    lid = skia.Path(); lid.moveTo(cx - s, cy); lid.quadTo(cx, cy - s * 1.1, cx + s, cy); lid.quadTo(cx, cy + s * 1.1, cx - s, cy); lid.close()
    c.drawPath(lid, P('#ffffff')); c.save(); c.clipPath(lid, doAntiAlias=True)
    iy = cy - look * s * .3 + math.sin(t * 2.2) * 4 * (1 - look); ix = cx + math.sin(t * 1.3) * s * .12 * (1 - look)
    c.drawCircle(ix, iy, s * .42, P('#6a4a2c')); c.drawCircle(ix, iy, s * .42, P('#3b2a20', stroke=8)); c.drawCircle(ix, iy, s * .2, P(INK))
    c.drawCircle(ix - s * .14, iy - s * .16, s * .08, P('#ffffff'))
    if ((t + 1.5) % 3.1) < .12: c.drawRect(skia.Rect.MakeXYWH(cx - s, cy - s, s * 2, s * 2), P('#f0c29b'))
    c.restore(); c.drawPath(lid, P(INK, stroke=12))


def arrow(c, cx, cy, s, k):
    c.save(); c.translate(cx, cy - 26 * abs(math.sin(k * 7))); c.scale(pop(k / .3), pop(k / .3))
    c.drawCircle(0, 8, s + 4, P('#000000', 80, blur=18)); c.drawCircle(0, 0, s, P(GOLD))
    c.drawLine(0, s * .5, 0, -s * .46, P(INK, stroke=s * .2)); c.drawLine(-s * .38, -s * .08, 0, -s * .46, P(INK, stroke=s * .2)); c.drawLine(s * .38, -s * .08, 0, -s * .46, P(INK, stroke=s * .2))
    c.restore()


def patient_tag(c, K, by, t):
    face(c, 150, by + 6, 86, K['skin'], K['hair'], K['style'], 'pain', t); c.drawCircle(150, by + 6, 90, P('#ffffff', stroke=8))
    pill(c, 430, by + 16, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 38)


def k_read(K):
    first = K['name'].split()[0]
    def f(c, t):
        sunset(c, t); brand_bar(c)
        title2(c, f'{first}, {K["age"]}, just said this.', 'Now look up.', 350, top_col='#ffffff', col=GOLD, size=70, sub_size=110)
        by = quote_card(c, K, 540); patient_tag(c, K, by, t)
        look = eio((t - UP) / .35)
        eye(c, 540, 1520, 210, look, t)
        if t > UP: arrow(c, 860, 1500, 84, t - UP); arrow(c, 220, 1500, 84, t - UP)
    return f


def k_double(K):
    def f(c, t):
        sunset(c, t, ('#5a2a8a', '#2a1a5e', '#12163f')); brand_bar(c)
        title2(c, 'Look up.', 'Now there are two.', 368, top_col=GOLD, col='#ffffff', size=112, sub_size=92, a=255 * ease((t + .1) / .25))
        k = eio(t / .7); off = 54 * k + 8 * math.sin(t * 2.4) * k
        for sgn in (-1, 1):
            c.saveLayerAlpha(None, int(255 - 95 * k)); c.translate(sgn * off * .55, sgn * off)
            by = quote_card(c, K, 640); patient_tag(c, K, by, t); c.restore()
        if t > 1.9: pill(c, 540, 1560, 'What do you do first?', GOLD, INK, 60, pop((t - 1.9) / .3))
    return f


def build(case_id):
    K, _ = case.build(case_id)
    return K, [(k_read(K), D0), (k_double(K), D1), (k_chart(K), D2), (k_moves(K), D3), (cta2(f'{K["name"].split()[0]} is seeing double.', 'Find out why.'), D4)]


def script(K):
    first = K['name'].split()[0]; a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    return [(.2, K['quote'], UP - .3), (UP + .05, 'Now look up.', D0 - UP - .1), (a + .15, 'Now there are two. What do you do first?', D1 - .3),
            (b + .2, f"{K['name']}, {K['age']}. {K['problem']}. Triage {K['triage']}.", D2 - .5),
            (c_ + .15, 'Your turn. Talk. Examine. Tests. Treat.', D3 - .4), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D4 - .3)]


def soundtrack(K, SC, wav):
    import sound
    a, b, c_, e = D0, D0 + D1, D0 + D1 + D2, D0 + D1 + D2 + D3
    cues = [(.02, 'pop'), (UP - .5, 'riser'), (UP, 'ding'), (UP + .1, 'pop'), (a - .25, 'whoosh'), (a, 'impact'), (a + .7, 'pop'), (a + 1.9, 'ding')]
    cues += [(b - .2, 'whoosh')] + [(b + .3 + i * .3, 'pop') for i in range(3)] + [(b + 1.5, 'impact'), (b + 2.3, 'ding')]
    cues += [(c_ - .2, 'whoosh')] + [(c_ + .45 + i * .55, f'step:{i + 1}') for i in range(4)] + [(e - .7, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'bright', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


def comp(SC, i):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, .14)
    return f


if __name__ == '__main__':
    K, SC = build(sys.argv[1])
    if sys.argv[2] == 'preview':
        pts = [(0, 0.0), (0, 2.4), (0, 4.3), (1, 0.2), (1, 1.2), (1, 3.2), (2, 1.0), (2, 3.9), (3, 3.7), (4, 3.0)]
        contact_sheet([frame(comp(SC, i), t) for i, t in pts], sys.argv[3], 5)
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
