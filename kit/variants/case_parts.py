"""Parts shared by the Case variants from case_23 on: the patient card, move tiles, a red stamp and the command line.
Every fact on screen comes from kit/cases.json. Nothing here states or hints at a diagnosis."""
from common import *
import case
from case import card, chip, TRI

RED = '#e5484d'
COLS = [TEAL, '#3a8fd6', '#8a63d2', '#e5484d']


def pcard(c, K, t, y=560, quote=True, ring=True):
    """White patient card 900 wide at (90, y): portrait, name and age, problem / triage / level chips, the quote."""
    nm = f"{K['name']}, {K['age']}"; tc = TRI[K['triage']]; h = 800 if quote else 560
    card(c, 90, y, 900, h, 48)
    if ring:
        r = (t * .9) % 1; c.drawCircle(540, y + 220, 150 + r * 50, P(tc, 150 * (1 - r), stroke=8))
    face(c, 540, y + 220, 150, K['skin'], K['hair'], K['style'], 'pain', t)
    text(c, nm, 540, y + 460, fit(nm, 80, 820), INK, 900, 'c')
    labs = [(K['problem'], '#e2f4f1', TEAL_D), (f"Triage {K['triage']}", tc, INK if K['triage'] == 3 else '#ffffff'), (K['level'], '#eef2f6', '#5b7083')]
    size = 34
    while sum(tw(l, size) + 44 for l, _, _ in labs) + 28 > 840: size -= 2
    tot = sum(tw(l, size) + 44 for l, _, _ in labs) + 28; x = 540 - tot / 2
    for j, (l, b, fg) in enumerate(labs):
        if t > .35 + j * .15: chip(c, x, y + 494, l, b, fg, size)
        x += tw(l, size) + 44 + 14
    if quote:
        c.drawLine(140, y + 590, 940, y + 590, P('#e4eaf0', stroke=3))
        lines = wrap('“' + K['quote'] + '”', 44, 700, 800)
        for i, ln in enumerate(lines[:3]): text(c, ln, 540, y + 656 + i * 58, 44, '#33475b', 700, 'c', a=255 * ease((t - .6) / .4))


def tile(c, i, x, y, w, h, k=1.0, hot=False, num=True):
    """One move tile (Talk, Examine, Tests, Treat) with its icon. k = pop scale."""
    ic, lab, sub = case.TILES[i]
    c.save(); c.translate(x + w / 2, y + h / 2); c.scale(k, k); c.translate(-w / 2, -h / 2)
    rr(c, 0, 10, w, h, 40, P('#000000', 90, blur=18)); rr(c, 0, 0, w, h, 40, P('#ffffff'))
    if hot: rr(c, 0, 0, w, h, 40, P(GOLD, stroke=10))
    if h > w * .6:      # tall tile: icon above the label
        c.drawCircle(w / 2, h * .36, 78, P(COLS[i])); icon(c, ic, w / 2, h * .36, 94, '#ffffff')
        text(c, lab, w / 2, h * .76, 66, INK, 900, 'c'); text(c, sub, w / 2, h * .76 + 46, fit(sub, 30, w - 40, 700), '#5b7083', 700, 'c')
        if num: c.drawCircle(56, 56, 32, P(INK)); text(c, str(i + 1), 56, 70, 38, '#ffffff', 900, 'c')
    else:
        c.drawCircle(90, h / 2, 58, P(COLS[i])); icon(c, ic, 90, h / 2, 70, '#ffffff')
        text(c, lab, 176, h / 2, 62, INK, 900); text(c, sub, 178, h / 2 + 46, 30, '#5b7083', 700)
        if num: c.drawCircle(w - 50, 44, 26, P(INK)); text(c, str(i + 1), w - 50, 56, 32, '#ffffff', 900, 'c')
    c.restore()


def stamp(c, label, cx, cy, k, w=800, size=60, rot=-3):
    c.save(); c.translate(cx, cy); c.scale(k, k); c.rotate(rot)
    rr(c, -w / 2, -70 + 10, w, 140, 30, P('#000000', 70, blur=16)); rr(c, -w / 2, -70, w, 140, 30, P('#ffffff')); rr(c, -w / 2 + 12, -58, w - 24, 116, 22, P(RED, stroke=8))
    text(c, label, 0, 22, fit(label, size, w - 80), RED, 900, 'c'); c.restore()


def comp(SC, i, d=.14):
    def f(c, t):
        SC[i][0](c, t)
        if i: flash(c, t, d)
    return f


def run(build, script, soundtrack, pts):
    """Command line shared by the variants: <case-id> preview <sheet> | frame <scene> <t> <out> | phonemes | <out.mp4>"""
    K, SC = build(sys.argv[1])
    if sys.argv[2] == 'preview':
        contact_sheet([frame(comp(SC, i), t) for i, t in pts], sys.argv[3], 6)
    elif sys.argv[2] == 'frame':
        save_jpg(frame(comp(SC, int(sys.argv[3])), float(sys.argv[4])), sys.argv[5])
    elif sys.argv[2] == 'phonemes':
        import sound
        for _, l, _ in script(K): print(l, '->', sound.phonemes(l))
    else:
        import sound
        out = sys.argv[2]; wav = out[:-4] + '.wav'; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        for r in soundtrack(K, SC, wav): print(r)
        print('voice engine:', sound.LAST_ENGINE, 'overruns:', sound.OVERRUNS, 'length:', sum(d for _, d in SC))
        render_video([(comp(SC, i), d) for i, (_, d) in enumerate(SC)], out, wav); os.remove(wav)
