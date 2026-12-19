"""Case variant 24 — "Mark, 38, just said: ... Comes in waves." Quote first on moving water: from the first frame the
patient's exact words are on screen over layered waves that swell and drop the whole time; the last sentence of the
quote is giant gold type that rides the swell letter by letter. Then his card (name, age, problem, triage, level and
quote from cases.json), then a question for the viewer: "Your first move? Comment 1, 2, 3 or 4." over the four moves.
Never reveals or hints at the diagnosis (the waves only picture his own words). Music: upbeat.
Video: python3 case_24_waves.py <case-id> <out.mp4>      Preview: ... <case-id> preview <sheet.jpg>
One frame: ... <case-id> frame <scene> <t> <out.jpg>      Voice check: ... <case-id> phonemes"""
from case_parts import *
import re

D0, D1, D2, D3 = 5.0, 3.7, 4.9, 3.6


def sea(c, t, top=1000, cols=('#1f6f8f', '#17889a', '#17b3a3'), amp=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, 0, H, ['#071726', '#0d3550']))
    swell = math.sin(t * 2.1) * 60 * amp
    for j, col in enumerate(cols):
        p = skia.Path(); y0 = top + j * 150 - swell * (1 - j * .25); p.moveTo(0, H)
        for x in range(0, W + 41, 40): p.lineTo(x, y0 + math.sin(x / 170 + t * (1.6 + j * .5) + j * 2) * (46 - j * 8) * amp)
        p.lineTo(W, H); p.close(); c.drawPath(p, P(col, 235 - j * 25))
    return swell


def ride(c, s, cx, y, size, col, t, amp=22):
    """Text whose letters ride a wave."""
    x = cx - tw(s, size, 900) / 2
    for i, ch in enumerate(s):
        dy = math.sin(t * 4.2 - i * .55) * amp
        text(c, ch, x, y + dy + 5, size, '#000000', 900, a=90); text(c, ch, x, y + dy, size, col, 900); x += tw(ch, size, 900)


def k_hook(K):
    first = K['name'].split()[0]; parts = re.split(r'(?<=[.!?])\s+', K['quote'])
    lead, last = (' '.join(parts[:-1]), parts[-1]) if len(parts) > 1 else ('', parts[0])
    def f(c, t):
        sw = sea(c, t); brand_bar(c)
        text(c, f'{first}, {K["age"]}, just said:', 540, 366, 60, '#ffffff', 900, 'c', shadow=.35)
        y = 500
        if lead:
            for ln in wrap('“' + lead, 76, 900, 940): text(c, ln, 540, y, 76, '#ffffff', 900, 'c', shadow=.35); y += 90
        y += 110; ls = fit(last + '”', 150, 980) if lead else 96
        for ln in (wrap(last + '”', ls, 900, 980) if not lead else [last + '”']): ride(c, ln, 540, y, ls, GOLD, t); y += ls * 1.15
        fy = 1180 - sw * .8
        c.drawCircle(250, fy, 170, P('#ffffff', 60, blur=30)); face(c, 250, fy, 150, K['skin'], K['hair'], K['style'], 'pain', t)
        pill(c, 250, fy + 190, f'{K["name"]}, {K["age"]}', '#ffffff', INK, 36)
        doctor(c, 840, 1520 - sw * .4, .7, 'resident', t, la=10, ra=-12, mood='ok'); pill(c, 840, 1566 - sw * .4, 'Dr John Smith', '#ffffff', INK, 32)
    return f


def k_card(K):
    def f(c, t):
        sea(c, t, 1300, amp=.6); brand_bar(c)
        title2(c, 'He is your patient now,', 'Dr John Smith.', 356, a=255 * ease((t + .1) / .3), size=76, sub_size=100, top_col='#ffffff', col=GOLD)
        kk = pop(t / .45); c.save(); c.translate(540, 980); c.scale(kk, kk); c.translate(-540, -980); pcard(c, K, t, 560); c.restore()
    return f


def k_ask(K):
    def f(c, t):
        sea(c, t, 1380, amp=.6); brand_bar(c)
        title2(c, 'Your first move?', 'Comment 1, 2, 3 or 4.', 356, a=255 * ease((t + .1) / .3), size=110, sub_size=78, top_col=GOLD, col='#ffffff')
        for i in range(4):
            k = ease((t - .4 - i * .5) / .3)
            if k <= 0: continue
            c.save(); c.translate((1 - k) * 900 + math.sin(t * 2.1 - i * .8) * 14, 0)
            tile(c, i, 90, 560 + i * 200, 900, 176, 1.0, hot=int((t - 2.6) / .5) % 4 == i and t > 2.6); c.restore()
    return f


def build(case_id):
    K, _ = case.build(case_id); first = K['name'].split()[0]
    return K, [(k_hook(K), D0), (k_card(K), D1), (k_ask(K), D2), (cta2(f'{first} is waiting.', 'Nobody tells you the diagnosis.'), D3)]


def script(K):
    first = K['name'].split()[0]; a, b, e = D0, D0 + D1, D0 + D1 + D2
    return [(.15, f"{first}, {K['age']}. {K['quote']}", D0 - .4), (a + .2, f"{K['name']}. {K['problem']}. Triage {K['triage']}. Your patient now.", D1 - .3),
            (b + .15, 'Your first move? Talk. Examine. Tests. Or treat.', D2 - .4), (e + .15, f'{first} is waiting. Bedside Bay. Play free.', D3 - .5)]


def soundtrack(K, SC, wav):
    import sound
    a, b, e = D0, D0 + D1, D0 + D1 + D2
    cues = [(.02, 'whoosh')] + [(.9 + i * 1.5, 'whoosh') for i in range(3)] + [(a - .5, 'riser'), (a, 'impact'), (a + .5, 'pop'), (a + .65, 'pop'), (a + .8, 'pop')]
    cues += [(b - .2, 'whoosh')] + [(b + .4 + i * .5, f'step:{i + 1}') for i in range(4)] + [(b + 2.6 + i * .5, 'tick') for i in range(4)] + [(e - .7, 'riser'), (e, 'ding')]
    return sound.build(wav, sum(d for _, d in SC), 'upbeat', drop=a, lift=b, cta=e, cues=cues, voice=script(K))


if __name__ == '__main__':
    run(build, script, soundtrack, [(0, 0.0), (0, .75), (0, 1.5), (0, 3.0), (1, 0.2), (1, 3.0), (2, 0.6), (2, 1.6), (2, 3.2), (2, 4.6), (3, 1.0), (3, 3.0)])
