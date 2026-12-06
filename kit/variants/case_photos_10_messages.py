"""Case photo set 10 — "Triage just messaged you." The case arrives as a message thread from the triage desk on Dr John
Smith's work phone. Slide 1: the new-message hook (new patient, which bay, triage number, still typing). Slide 2:
everything the game gives you, sent as messages (name, age, problem, triage, level). Slide 3: the patient's own words,
big, in her speech bubble. Slide 4: he asks for the diagnosis; triage answers that nobody tells you. Slide 5: the four
moves as quick replies A to D, "Your reply?". Slide 6 is the end card. Everything about the patient is copied from
cases.json. Never reveals or hints at the diagnosis.
Usage: python3 case_photos_10_messages.py <case-id> <bay> <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
import case
from case import bg, TRI, RED, TILES

GREY = '#5b7083'
PX, PY, PW, PH = 60, 570, 960, 900                # the message thread panel
COLS = [TEAL, '#3a8fd6', '#8a63d2', RED]


def progress(c, n, x=60, y=1570):
    for i in range(5):
        rr(c, x + i * 64, y - 10, 50, 20, 10, P(GOLD if i < n else '#ffffff', 255 if i < n else 80))


def panel(c, unread=0):
    rr(c, PX, PY + 14, PW, PH, 48, P('#000000', 110, blur=30)); rr(c, PX, PY, PW, PH, 48, P('#eef3f7'))
    hp = skia.Path(); hp.addRoundRect(skia.Rect.MakeXYWH(PX, PY, PW, 128), [48, 48, 48, 48, 0, 0, 0, 0]); c.drawPath(hp, P(NAVY))
    c.drawCircle(PX + 84, PY + 64, 42, P(TEAL)); icon(c, 'firstaid', PX + 84, PY + 64, 46)
    text(c, 'Triage desk', PX + 150, PY + 60, 44, '#ffffff', 900)
    c.drawCircle(PX + 160, PY + 94, 9, P('#3df59a')); text(c, 'to Dr John Smith', PX + 180, PY + 104, 28, '#bfe9e4', 800)
    if unread:
        c.drawCircle(PX + PW - 80, PY + 64, 34, P(RED)); text(c, str(unread), PX + PW - 80, PY + 80, 44, '#ffffff', 900, 'c')


def bubble(c, y, s, side='in', size=50, maxw=700, col=None, fg=None):
    """One message. Returns the y under it."""
    lines = wrap(s, size, 800, maxw); w = max(tw(l, size, 800) for l in lines) + 72; h = len(lines) * size * 1.2 + 44
    out = side == 'out'; x = PX + PW - 40 - w if out else PX + 40
    col = col or (TEAL_D if out else '#ffffff'); fg = fg or ('#ffffff' if out else INK)
    rr(c, x, y + 6, w, h, 34, P('#000000', 40, blur=8)); rr(c, x, y, w, h, 34, P(col))
    tl = skia.Path(); tx = x + w - 8 if out else x + 8
    tl.moveTo(tx, y + h - 44); tl.lineTo(tx + (26 if out else -26), y + h - 4); tl.lineTo(tx + (-30 if out else 30), y + h - 8); tl.close(); c.drawPath(tl, P(col))
    for i, l in enumerate(lines): text(c, l, x + 36, y + 22 + size * .82 + i * size * 1.2, size, fg, 800)
    return y + h + 26


def typing(c, y):
    x = PX + 40; rr(c, x, y, 170, 84, 34, P('#ffffff'))
    for i in range(3): c.drawCircle(x + 50 + i * 36, y + 42, 12, P('#8a9bab', 255 - i * 60))


def p_hook(K, bay):
    def f(c, t=1.2):
        bg(c, t); brand_bar(c)
        title2(c, 'Triage just', 'messaged you.', 376, size=112, sub_size=100)
        panel(c, unread=3)
        y = bubble(c, PY + 168, 'Dr Smith, new patient for you.', size=54, maxw=800)
        y = bubble(c, y, f'Bay {bay}.', size=54)
        n = K['triage']
        x = PX + 40; w = 430; rr(c, x, y + 6, w, 110, 34, P('#000000', 40, blur=8)); rr(c, x, y, w, 110, 34, P('#ffffff'))
        c.drawCircle(x + 70, y + 55, 38, P(TRI[n])); text(c, str(n), x + 70, y + 73, 52, '#ffffff', 900, 'c'); text(c, f'Triage {n} of 5', x + 126, y + 73, 50, INK, 800)
        y += 136
        typing(c, y)
        doctor(c, 860, 1452, .56, 'intern', t, la=10, ra=-12, mood='ok', flip=True)
        text(c, 'You’re Dr John Smith. It’s your patient.', 60, 1516, 40, '#ffffff', 900, shadow=.35)
        progress(c, 1); swipe(c, 720, 1540)
    return f


def p_facts(K, bay):
    def f(c, t=2.0):
        bg(c, t); brand_bar(c)
        title2(c, f"{K['name']}, {K['age']}.", 'Here’s everything triage sent.', 384, size=120, sub_size=76)
        panel(c)
        y = PY + 164
        x, w, h = PX + 40, 640, 190                                                                   # contact card message
        rr(c, x, y + 6, w, h, 34, P('#000000', 40, blur=8)); rr(c, x, y, w, h, 34, P('#ffffff'))
        face(c, x + 100, y + 95, 72, K['skin'], K['hair'], K['style'], 'pain', t)
        text(c, K['name'], x + 196, y + 86, 54, INK, 900); text(c, f"Age {K['age']}  ·  Bay {bay}", x + 198, y + 138, 36, GREY, 800)
        y += h + 26
        y = bubble(c, y, f"Problem: {K['problem']}", size=50, maxw=780)
        n = K['triage']
        x = PX + 40; w = 430; rr(c, x, y + 6, w, 104, 34, P('#000000', 40, blur=8)); rr(c, x, y, w, 104, 34, P('#ffffff'))
        c.drawCircle(x + 66, y + 52, 36, P(TRI[n])); text(c, str(n), x + 66, y + 69, 48, '#ffffff', 900, 'c'); text(c, f'Triage {n} of 5', x + 120, y + 69, 50, INK, 800)
        y += 130
        y = bubble(c, y, f"Case level: {K['level']}", size=50)
        progress(c, 2); swipe(c, 720, 1540)
    return f


def p_quote(K, bay):
    def f(c, t=1.0):
        first = K['name'].split()[0]
        bg(c, t); brand_bar(c)
        title2(c, f'You walk into Bay {bay}.', f'{first} says:', 384, size=104, sub_size=104)
        c.drawCircle(250, 1230, 300, P(TEAL, 46, blur=100))
        x, y, w, h = 90, 580, 900, 440
        rr(c, x, y + 16, w, h, 60, P('#000000', 110, blur=30))
        tl = skia.Path(); tl.moveTo(300, y + h - 10); tl.lineTo(270, y + h + 90); tl.lineTo(420, y + h - 10); tl.close(); c.drawPath(tl, P('#ffffff'))
        rr(c, x, y, w, h, 60, P('#ffffff'))
        q = '“' + K['quote'] + '”'; size = 88; lines = wrap(q, size, 900, w - 110)
        while len(lines) > 3 or max(tw(l, size, 900) for l in lines) > w - 110: size -= 2; lines = wrap(q, size, 900, w - 110)
        y0 = y + h / 2 - (len(lines) - 1) * size * 1.14 / 2 + size * .34
        for i, ln in enumerate(lines): text(c, ln, x + w / 2, y0 + i * size * 1.14, size, INK, 900, 'c')
        face(c, 250, 1270, 170, K['skin'], K['hair'], K['style'], 'ok', t)
        text(c, K['name'], 470, 1226, 60, '#ffffff', 900, shadow=.35); text(c, f"Age {K['age']}", 470, 1286, 44, '#bfe9e4', 800)
        n = K['triage']; c.drawCircle(500, 1356, 32, P(TRI[n])); text(c, str(n), 500, 1371, 42, '#ffffff', 900, 'c'); text(c, f'Triage {n}  ·  {K["level"]}', 548, 1372, 44, '#ffffff', 900, shadow=.35)
        progress(c, 3); swipe(c, 720, 1540)
    return f


def p_ask(K, bay):
    def f(c, t=1.0):
        bg(c, t); brand_bar(c)
        title2(c, 'So you message back.', 'What’s the diagnosis?', 384, size=100, sub_size=92)
        panel(c)
        y = bubble(c, PY + 168, 'What’s the diagnosis?', 'out', size=56)
        y = bubble(c, y, 'Nobody tells you.', size=60)
        y = bubble(c, y, 'That’s your job, Dr John Smith.', size=50, maxw=760)
        x, w, h = PX + 40, 880, 240                                                                   # the chart line, attached
        rr(c, x, y + 6, w, h, 34, P('#000000', 40, blur=8)); rr(c, x, y, w, h, 34, P('#fdfbf5')); rr(c, x, y, w, h, 34, P('#d8dfe6', stroke=4))
        text(c, f"CHART  ·  {K['name'].upper()}", x + 40, y + 58, 30, GREY, 900)
        text(c, 'DIAGNOSIS', x + 40, y + 116, 32, RED, 900); text(c, '?  ?  ?', x + 40, y + 200, 84, RED, 900)
        c.save(); c.rotate(-6, x + 640, y + 140); rr(c, x + 440, y + 90, 400, 104, 14, P(RED, stroke=8)); text(c, 'NOT GIVEN', x + 640, y + 162, 58, RED, 900, 'c'); c.restore()
        progress(c, 4); swipe(c, 720, 1540)
    return f


def p_reply(K, bay):
    def f(c, t=1.0):
        first = K['name'].split()[0]
        bg(c, t); brand_bar(c)
        title2(c, 'Your reply?', 'Pick your first move.', 384, size=128, sub_size=92)
        panel(c)
        y = bubble(c, PY + 164, f'{first} is waiting. What first?', size=52, maxw=780)
        for i, (ic, lab, sub) in enumerate(TILES):
            x = PX + 40 + (i % 2) * 450; yy = y + 6 + (i // 2) * 238
            rr(c, x, yy + 8, 430, 214, 40, P('#000000', 50, blur=12)); rr(c, x, yy, 430, 214, 40, P(COLS[i]))
            c.drawCircle(x + 76, yy + 76, 50, P('#ffffff')); text(c, 'ABCD'[i], x + 76, yy + 100, 66, COLS[i], 900, 'c')
            text(c, lab, x + 146, yy + 98, 60, '#ffffff', 900); text(c, sub, x + 32, yy + 176, fit(sub, 34, 370, 800), '#ffffff', 800)
        rr(c, PX + 40, PY + PH - 116, PW - 80, 84, 42, P('#ffffff')); rr(c, PX + 40, PY + PH - 116, PW - 80, 84, 42, P('#c3cfda', stroke=4))
        text(c, 'Comment A, B, C or D', PX + 80, PY + PH - 60, 40, '#8a9bab', 800)
        c.drawCircle(PX + PW - 84, PY + PH - 74, 32, P(TEAL)); text(c, '>', PX + PW - 82, PY + PH - 58, 44, '#ffffff', 900, 'c')
        progress(c, 5); swipe(c, 720, 1540)
    return f


def slides(case_id, bay):
    K = [k for k in case.json.load(open(os.path.join(KIT, 'cases.json'))) if k['id'] == case_id][0]
    end = cta2(f'Bay {bay} is waiting.', 'Reply as Dr John Smith.')
    ps = [p(K, bay) for p in (p_hook, p_facts, p_quote, p_ask, p_reply)]
    return K, [(lambda c, p=p: p(c)) for p in ps] + [lambda c: end(c, 3.0)]


if __name__ == '__main__':
    K, fns = slides(sys.argv[1], sys.argv[2]); fr = save_slides(fns, sys.argv[3])
    if len(sys.argv) > 4: contact_sheet(fr, sys.argv[4], 6)
