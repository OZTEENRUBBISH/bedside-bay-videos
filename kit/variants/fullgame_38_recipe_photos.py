"""Full Game photo set 38 — "How to make an ED Director." The game as a recipe card on a kitchen counter, one step per
slide with a picture: slide 1 the cover (4 steps, swipe); step 1: take 1 broke Intern (Dr John Smith, $2,000);
step 2: add 163 patients; step 3: mix in 4 moves (Talk, Examine, Tests, Treat); step 4: let it rise, 5 ranks
(Intern to ED Director); slide 6: ready to cook? comment the step you'd burn, Play free at bedsidebay.com.
Only facts listed in CLAUDE.md.
Usage: python3 fullgame_38_recipe_photos.py <prefix> [sheet.jpg]"""
from common import *
import fullgame_35_fine_print_photos as fp
from fullgame_35_fine_print_photos import PX, PY, PW, PH, a_patients, a_moves, a_ranks

RED, GREY = '#d5444a', '#6b7a88'


def counter(c):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .3, H, ['#127a74', '#0a2c3c']))
    for i in range(1, 6): c.drawLine(i * 216, 0, i * 216, H, P('#ffffff', 16, stroke=4, cap=False))
    for i in range(1, 9): c.drawLine(0, i * 216, W, i * 216, P('#ffffff', 16, stroke=4, cap=False))
    c.drawCircle(540, 980, 700, P('#ffe9b0', 34, blur=160))
    spoon(c, 250, 1770, 78)


def paper(c, n=None, rot=1.3, tip=''):
    c.rotate(rot, 540, 1000)
    rr(c, PX + 10, PY + 18, PW, PH, 10, P('#000000', 110, blur=24)); rr(c, PX, PY, PW, PH, 10, P('#fffdf6'))
    c.drawRect(skia.Rect.MakeXYWH(PX, PY, PW, 92), P(RED))
    for i in range(20):
        for j in range(2):
            if (i + j) % 2 == 0: c.drawRect(skia.Rect.MakeXYWH(PX + i * 46, PY + j * 46, 46, 46), P('#ffffff', 120))
    text(c, 'RECIPE: 1 ED DIRECTOR', PX + PW - 50, PY + 166, 30, GREY, 800, 'r')
    if n: text(c, f'STEP {n} OF 4', PX + 50, PY + 170, 44, RED, 900)
    c.drawLine(PX + 50, PY + PH - 130, PX + PW - 50, PY + PH - 130, P('#e6dcc3', stroke=3, cap=False))
    if tip: text(c, tip, PX + 50, PY + PH - 56, fit(tip, 38, PW - 100, 800), GREY, 800)


def dots(c, n):
    for i in range(6): rr(c, 60 + i * 66, 1556, 54, 14, 7, P(GOLD if i < n else '#ffffff', 255 if i < n else 70))


def spoon(c, x, y, rot):
    c.save(); c.translate(x, y); c.rotate(rot)
    rr(c, -14, 0, 28, 300, 14, P('#c98a4b')); c.drawOval(skia.Rect.MakeXYWH(-58, -150, 116, 170), P('#d99a58')); c.drawOval(skia.Rect.MakeXYWH(-36, -124, 72, 112), P('#b97a3e')); c.restore()


def s_cover(c):
    counter(c); brand_bar(c)
    title2(c, 'How to make', 'an ED Director.', 356, size=104, sub_size=104)
    c.save(); paper(c, tip='Warning: contains a whole ER.')
    text(c, 'You will need:', PX + 50, PY + 250, 48, GREY, 800)
    text(c, '4 steps', PX + 50, PY + 440, 200, INK, 900)
    for i, ln in enumerate(['Makes: 1 ED Director', 'Prep time: one whole career']):
        text(c, ln, PX + 50, PY + 540 + i * 70, 50, '#33475b', 800)
    c.restore()
    doctor(c, 900, 1486, .46, 'intern', 1.0, mood='tired')
    dots(c, 1); swipe(c, 720, 1540)


def step(n, big, line, art, tip):
    def f(c):
        counter(c); brand_bar(c)
        title2(c, 'How to make an ED Director.', f'Step {n}.', 356, size=70, sub_size=112, top_col='#ffffff', col=GOLD)
        c.save(); paper(c, n, tip=tip)
        text(c, big, PX + 50, PY + 300, fit(big, 112, PW - 100), INK, 900)
        for i, ln in enumerate(wrap(line, 44, 800, PW - 100)): text(c, ln, PX + 50, PY + 368 + i * 56, 44, '#33475b', 800)
        art(c); c.restore()
        dots(c, n + 1); swipe(c, 720, 1540)
    return f


def a_intern(c):
    rr(c, PX + 50, PY + 478, PW - 100, 240, 26, P('#eef6f5'))
    doctor(c, PX + 200, PY + 712, .3, 'intern', 1.0, mood='tired')
    text(c, 'DR JOHN SMITH  ·  INTERN', PX + 360, PY + 556, 32, GREY, 900)
    text(c, '$2,000', PX + 356, PY + 652, 100, TEAL_D, 900)
    text(c, 'in the bank. That is all of it.', PX + 362, PY + 700, 30, GREY, 800)


def s_done(c):
    counter(c); brand_bar(c)
    title2(c, 'Ready to cook?', 'Start with step 1.', 356, size=110, sub_size=92, top_col='#ffffff', col=GOLD)
    c.save(); paper(c, tip='Serve immediately. The waiting room is full.')
    for i, ln in enumerate(['1 broke Intern.', '163 patients.', '4 moves.', '5 ranks.']):
        c.drawCircle(PX + 84, PY + 200 + i * 84, 24, P(TEAL)); check(c, PX + 84, PY + 200 + i * 84, 12, '#ffffff', 6); text(c, ln, PX + 130, PY + 218 + i * 84, 54, INK, 900)
    rr(c, PX + 50, PY + 540, PW - 100, 150, 20, P('#ffe97a', 210))
    text(c, 'Which step would you burn?', PX + PW / 2, PY + 602, 50, INK, 900, 'c'); text(c, 'Comment 1, 2, 3 or 4.', PX + PW / 2, PY + 662, 46, '#33475b', 900, 'c')
    c.restore()
    rr(c, 60, 1500 + 8, 960, 110, 55, P('#000000', 80, blur=16)); rr(c, 60, 1500, 960, 110, 55, P(TEAL)); text(c, 'Play free at bedsidebay.com', 540, 1574, 56, '#ffffff', 900, 'c')


def slides():
    return [s_cover,
            step(1, 'Take 1 broke Intern.', 'His name is Dr John Smith. He has $2,000. That is everything.', a_intern, 'Tip: he looks tired already. That is normal.'),
            step(2, 'Add 163 patients.', 'One at a time. None of them arrive with a diagnosis.', a_patients, 'Tip: do not skip any.'),
            step(3, 'Mix in 4 moves.', 'Talk, Examine, Tests and Treat. Repeat for every patient.', a_moves, 'Tip: no guessing. Mix properly.'),
            step(4, 'Let it rise. 5 ranks.', 'Intern at the bottom. ED Director at the top.', a_ranks, 'Tip: do not open the oven early.'), s_done]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
