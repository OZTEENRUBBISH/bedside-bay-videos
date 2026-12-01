"""Full Game photo set 17 — "Day 1 in the ER. Here's the map." The whole game as a hospital wayfinding map with a red
YOU ARE HERE pin. Slide 1 is the floor plan: four colour-coded rooms, A to D, and Dr John Smith holding the door.
Each following slide walks into one room, drawn from above like the plan: Room A the waiting room (163 patients, nobody
tells you the diagnosis), Room B the treatment bays (the 4 moves: Talk, Examine, Tests, Treat), Room C the staff
stairs (5 ranks, Intern to ED Director), Room D the doors (4 ways to play, Career first). A mini-map in the corner moves
the pin from room to room as you swipe. End card.
Usage: python3 fullgame_17_map_photos.py <prefix> [sheet.jpg]   -> <prefix>-1.jpg ... <prefix>-6.jpg"""
from common import *
from fullgame_02 import CASES, OUT, STEPS, MODES
from b2r_starter_pack_photos import portrait

COL = [('#12a394', '#0b5f58'), ('#2f7fd6', '#173f85'), ('#6a4bc4', '#3a2880'), ('#f8c04a', '#eb9a1c')]
ROOM = ['Waiting room', 'Treatment bays', 'Staff stairs', 'The doors']
FG = ['#ffffff', '#ffffff', '#ffffff', INK]
RED = '#e5484d'


def pin(c, x, y, s=1.0, label=None):
    """Map pin with its point at (x, y)."""
    c.drawOval(skia.Rect.MakeXYWH(x - 26 * s, y - 8 * s, 52 * s, 16 * s), P('#000000', 70, blur=6))
    p = skia.Path(); p.moveTo(x, y); p.cubicTo(x - 60 * s, y - 70 * s, x - 46 * s, y - 130 * s, x, y - 130 * s); p.cubicTo(x + 46 * s, y - 130 * s, x + 60 * s, y - 70 * s, x, y); p.close()
    c.drawPath(p, P(RED)); c.drawPath(p, P('#ffffff', stroke=5 * s)); c.drawCircle(x, y - 86 * s, 17 * s, P('#ffffff'))
    if label:
        w = tw(label, 30 * s, 900) + 36 * s
        rr(c, x - w / 2, y - 196 * s, w, 52 * s, 26 * s, P(RED)); text(c, label, x, y - 160 * s, 30 * s, '#ffffff', 900, 'c')


def letter(c, x, y, k, r=40, ring='#ffffff'):
    c.drawCircle(x, y, r, P(ring)); text(c, 'ABCD'[k], x, y + r * .36, r * 1.08, INK, 900, 'c')


def plan(c, x, y, w, h, cur=None, detail=True):
    """The floor plan: four rooms round a cross-shaped corridor. cur = room that holds the pin (None = the corridor)."""
    g = w * .06; rw, rh = (w - g) / 2, (h - g) / 2
    rr(c, x - 10, y - 10, w + 20, h + 20, 28 if detail else 16, P('#dfe7ee'))
    pos = [(x, y), (x + rw + g, y), (x, y + rh + g), (x + rw + g, y + rh + g)]
    for k, (rx, ry) in enumerate(pos):
        dim = cur is not None and k != cur
        rr(c, rx, ry, rw, rh, 20 if detail else 10, grad(rx, ry, rx + rw, ry + rh, list(COL[k]), 90 if dim else 255))
        if detail:
            rr(c, rx, ry, rw, rh, 20, P('#ffffff', 120, stroke=5))
            dx = rx + rw - 70 if k % 2 == 0 else rx + 6; dy = ry + rh - 5 if k < 2 else ry - 5          # door gap to the corridor
            c.drawRect(skia.Rect.MakeXYWH(dx, dy, 64, 10), P('#dfe7ee'))
            letter(c, rx + 56, ry + 58, k, 38)
            text(c, ROOM[k], rx + 108, ry + 74, fit(ROOM[k], 46, rw - 130), FG[k], 900)
            text(c, '?', rx + rw / 2, ry + rh - 44, 150, FG[k], 900, 'c', a=70)
        else:
            text(c, 'ABCD'[k], rx + rw / 2, ry + rh / 2 + 16, 44, FG[k], 900, 'c', a=110 if dim else 255)
    if detail:
        for k in range(5): c.drawLine(x + 30 + k * (w - 60) / 4 - 14, y + h / 2, x + 30 + k * (w - 60) / 4 + 14, y + h / 2, P('#9fb2c2', stroke=5))
    return pos, rw, rh


def minimap(c, cur):
    x, y, w, h = 60, 1388, 250, 190
    rr(c, x - 22, y - 22 + 8, w + 44, h + 44, 30, P('#000000', 70, blur=14)); rr(c, x - 22, y - 22, w + 44, h + 44, 30, P('#ffffff'))
    pos, rw, rh = plan(c, x, y, w, h, cur, detail=False)
    px, py = pos[cur]; pin(c, px + rw - 22, py + rh / 2 + 22, .42)
    text(c, 'YOU ARE HERE', x + w + 44, y + 76, 30, FG[cur], 900); text(c, f'Room {"ABCD"[cur]} of 4', x + w + 44, y + 122, 36, FG[cur], 900)


def _bg(c, k):
    a, b = COL[k]
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .5, H, [a, b]))
    for gx in range(0, W, 108): c.drawLine(gx, 0, gx, H, P('#ffffff', 12, stroke=3))               # blueprint grid
    for gy in range(0, H, 108): c.drawLine(0, gy, W, gy, P('#ffffff', 12, stroke=3))


def sign(c, k, big, cap):
    """Room sign, the big line, and the caption under the room."""
    w = tw(ROOM[k], 54, 900) + 190; x = (W - w) / 2
    rr(c, x, 300 + 8, w, 104, 52, P('#000000', 70, blur=14)); rr(c, x, 300, w, 104, 52, P('#ffffff'))
    c.drawCircle(x + 56, 352, 40, P(COL[k][0])); text(c, 'ABCD'[k], x + 56, 368, 46, FG[k], 900, 'c')
    text(c, ROOM[k], x + 116, 371, 54, INK, 900)
    text(c, big, W / 2, 520, fit(big, 108), GOLD if k != 3 else INK, 900, 'c', shadow=.3 if k != 3 else 0)
    text(c, cap, W / 2, 1316, fit(cap, 58, 960), FG[k], 900, 'c')


def box(c, k):
    """The room seen from above: floor, walls and a door gap."""
    x, y, w, h = 60, 580, 960, 650
    rr(c, x + 6, y + 14, w, h, 36, P('#000000', 80, blur=20)); rr(c, x, y, w, h, 36, P('#f4f8fb' if k != 3 else '#fffaf0'))
    rr(c, x, y, w, h, 36, P(INK, stroke=10)); c.drawRect(skia.Rect.MakeXYWH(x + w - 190, y + h - 6, 130, 12), P('#f4f8fb' if k != 3 else '#fffaf0'))
    return x, y, w, h


# ---------------------------------------------------------------- slide 1: the map
def s_hook(c, t=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), grad(0, 0, W * .4, H, ['#0d1f36', '#132c4a']))
    for gx in range(0, W, 108): c.drawLine(gx, 0, gx, H, P('#ffffff', 10, stroke=3))
    for gy in range(0, H, 108): c.drawLine(0, gy, W, gy, P('#ffffff', 10, stroke=3))
    brand_bar(c)
    title2(c, 'Day 1 in the ER.', 'Here’s the map.', 372, size=104, sub_size=92)
    x, y, w, h = 70, 560, 940, 640
    rr(c, x - 30, y - 30 + 12, w + 60, h + 60, 44, P('#000000', 120, blur=24)); rr(c, x - 30, y - 30, w + 60, h + 60, 44, P('#ffffff'))
    plan(c, x, y, w, h)
    pin(c, 540, y + h / 2 + 30, 1.0, 'YOU ARE HERE')
    doctor(c, 196, 1590, .6, 'intern', t, la=10, ra=-146, mood='ok')
    bx, by, bw, bh = 340, 1262, 590, 180
    rr(c, bx, by + 8, bw, bh, 50, P('#000000', 90, blur=16)); rr(c, bx, by, bw, bh, 50, P('#ffffff'))
    tl = skia.Path(); tl.moveTo(bx + 30, by + 110); tl.lineTo(bx - 44, by + 140); tl.lineTo(bx + 40, by + 156); tl.close(); c.drawPath(tl, P('#ffffff'))
    text(c, '4 rooms.', bx + bw / 2, by + 80, 56, INK, 900, 'c'); text(c, 'That’s the whole game.', bx + bw / 2, by + 142, 46, TEAL_D, 900, 'c')
    swipe(c, 640, 1516)


# ---------------------------------------------------------------- slide 2: Room A, the waiting room
def s_wait(c, t=1.0):
    _bg(c, 0); brand_bar(c); sign(c, 0, '163 patients.', 'Nobody tells you the diagnosis.')
    x, y, w, h = box(c, 0)
    n = 0
    for r in range(4):
        for q in range(6):
            cx = x + 100 + q * 152; cy = y + 96 + r * 150
            if r == 3 and q >= 3: continue
            rr(c, cx - 62, cy + 30, 124, 44, 16, P('#c6d6e0'))                                       # chair
            K = CASES[n % len(CASES)]; face(c, cx, cy, 58, K['skin'], K['hair'], K['style'], 'pain' if n % 3 == 0 else 'ok', t + n); n += 1
    rr(c, x + 500, y + 500, 400, 92, 46, P(GOLD)); text(c, f'+{163 - n} more', x + 700, y + 564, 54, INK, 900, 'c')
    minimap(c, 0); swipe(c, 640, 1516)


# ---------------------------------------------------------------- slide 3: Room B, the treatment bays
def s_bays(c, t=1.0):
    _bg(c, 1); brand_bar(c); sign(c, 1, '4 moves per patient.', 'Talk. Examine. Tests. Treat.')
    x, y, w, h = box(c, 1)
    for k, (ic, lab) in enumerate(STEPS):
        bx = x + 40 + (k % 2) * 450; by = y + 36 + (k // 2) * 296
        rr(c, bx, by, 430, 276, 26, P('#e3f0fa')); rr(c, bx, by, 430, 276, 26, P('#2f7fd6', stroke=6))
        for j in range(9): c.drawCircle(bx + 30 + j * 46, by, 9, P('#2f7fd6'))                       # curtain rail from above
        rr(c, bx + 220, by + 50, 170, 196, 22, P('#ffffff')); rr(c, bx + 220, by + 50, 170, 196, 22, P('#9fb2c2', stroke=5))      # bed from above
        rr(c, bx + 244, by + 62, 122, 50, 18, P('#dfe7ee')); rr(c, bx + 232, by + 130, 146, 104, 16, P('#8ec6ea'))
        K = CASES[(k * 5 + 2) % len(CASES)]; face(c, bx + 305, by + 96, 40, K['skin'], K['hair'], K['style'], 'ok', t + k, gown=False)
        c.drawCircle(bx + 110, by + 118, 78, P(INK)); icon(c, ic, bx + 110, by + 118, 96, GOLD)
        c.drawCircle(bx + 44, by + 50, 28, P(GOLD)); text(c, str(k + 1), bx + 44, by + 65, 40, INK, 900, 'c')
        text(c, lab, bx + 110, by + 246, fit(lab, 44, 190), INK, 900, 'c')
    minimap(c, 1); swipe(c, 640, 1516)


# ---------------------------------------------------------------- slide 4: Room C, the staff stairs
def s_stairs(c, t=1.0):
    _bg(c, 2); brand_bar(c); sign(c, 2, '5 ranks to climb.', 'Intern to ED Director.')
    x, y, w, h = box(c, 2)
    base = y + h - 40
    for k in range(5):
        sx = x + 40 + k * 176; sh = 150 + k * 68; top = k == 4
        rr(c, sx, base - sh, 172, sh, 14, P(GOLD if top else COL[2][0], 255 if top else 90 + k * 40))
        c.drawRect(skia.Rect.MakeXYWH(sx, base - sh, 172, 12), P(INK, 60))
        text(c, RANKS[k], sx + 86, base - 24, fit(RANKS[k], 30, 150), INK if top else '#ffffff', 900, 'c')
        text(c, str(k + 1), sx + 86, base - sh + 62, 48, INK if top else '#ffffff', 900, 'c', a=255 if top else 200)
        portrait(c, sx + 86, base - sh - 66, 58, OUT[k], 'tired' if k == 0 else 'happy', GOLD if top else '#ffffff')
        if k < 4:
            ar = skia.Path(); ax, ay = sx + 150, base - sh - 150; ar.moveTo(ax, ay); ar.lineTo(ax + 46, ay - 40); ar.moveTo(ax + 46, ay - 40); ar.lineTo(ax + 18, ay - 38); ar.moveTo(ax + 46, ay - 40); ar.lineTo(ax + 42, ay - 12)
            c.drawPath(ar, P(INK, 150, stroke=8))
    for j in range(5):
        a = math.pi * (1.02 + j * .24); sparkle(c, x + 830 + math.cos(a) * 96, base - 422 - 66 + math.sin(a) * 96, 16 + 6 * (j % 2), 255, '#f5b83d')
    minimap(c, 2); swipe(c, 640, 1516)


# ---------------------------------------------------------------- slide 5: Room D, the doors
def s_doors(c, t=1.0):
    _bg(c, 3); brand_bar(c); sign(c, 3, '4 ways to play.', 'Start with Career.')
    x, y, w, h = box(c, 3)
    for k, (ic, lab) in enumerate(MODES):
        first = k == 0; dw = 250 if first else 196; dx = x + 34 + (0 if first else 274 + (k - 1) * 212); dh = 480 if first else 410; dy = y + h - 70 - dh
        rr(c, dx - 10, dy - 10, dw + 20, dh + 10, 18, P(GOLD if first else '#c6d6e0'))                 # door frame
        rr(c, dx, dy, dw, dh, 10, grad(dx, dy, dx + dw, dy + dh, ['#12a394', '#0b5f58'] if first else ['#33475b', '#1c2f45']))
        rr(c, dx + 22, dy + 22, dw - 44, dh * .34, 8, P('#bfe9f2', 60))
        c.drawCircle(dx + dw / 2, dy + dh * .5, 62 if first else 52, P(GOLD if first else (RED if ic == 'firstaid' else TEAL))); icon(c, ic, dx + dw / 2, dy + dh * .5, 80 if first else 66, INK if first else '#ffffff')
        c.drawCircle(dx + dw - 30, dy + dh * .72, 12, P(GOLD))
        text(c, lab, dx + dw / 2, dy + dh - 40, fit(lab, 44 if first else 32, dw - 30), '#ffffff', 900, 'c')
        if first: pill(c, dx + dw / 2, dy - 46, 'START HERE', INK, '#ffffff', 32)
    rr(c, x + 20, y + h - 62, w - 40, 14, 6, P('#e3dccb'))
    minimap(c, 3); rr(c, 640, 1516, 300, 76, 38, P(INK)); text(c, 'Swipe  >', 790, 1568, 40, '#ffffff', 900, 'c')


def slides():
    return [s_hook, s_wait, s_bays, s_stairs, s_doors,
            lambda c: cta2('You know the map now.', 'Your first shift is waiting.')(c, 2.5)]


if __name__ == '__main__':
    fr = save_slides(slides(), sys.argv[1])
    if len(sys.argv) > 2: contact_sheet(fr, sys.argv[2], 6)
