#!/usr/bin/env python3
"""Labeled drawings of the chassis and truck, drawn from the exported STLs.

    python3 docs/chassis_labels.py      # needs numpy and pycairo; writes docs/chassis_labels.pdf

Positions are prototype inches from the restroom end, as in equipment() and truck_gear() in amfleet.scad. Left and right are as you face
that end, so left is negative Y. The drawing functions are those of the LIRR M3 project.
"""
import os
import cairo
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(HERE, '..', 'stl')
MM = 25.4 / 87.1                    # mm per prototype inch
L, Z_FLOOR, Z_PIV = 992, 51.5, 9.6 / MM
TRUCKS = (139, 853)
PW, PH = 792, 612                   # Letter landscape, points

SEEN, LIKELY, UNKNOWN, MODEL = 'seen', 'likely', 'unknown', 'model'
COLOR = {SEEN: (.05, .42, .25), LIKELY: (.72, .40, .0), UNKNOWN: (.35, .35, .40), MODEL: (.15, .30, .62)}
MEANING = {SEEN: 'Identified: clear from photos or the DOT report', LIKELY: 'Likely: an informed guess',
           UNKNOWN: 'Not identified: it is there, use unknown', MODEL: 'Model only: not on the real car'}

# id, x0, x1 in the model, bottom z, y middle, status, name, measured from the photo (x, z), note. An id that ends in t is only on Amfleet II
PARTS = [
 ('R1', 222, 249, 18, 36, UNKNOWN, 'Tall cabinet', '222-249, 18-41', ''),
 ('R2', 249, 271, 16, 38, LIKELY, 'Duct to the compressor', '249-270, 16-24', ''),
 ('R3', 270, 326, 16, 36, LIKELY, 'Air conditioning compressor', '270-326, 16-42', 'In an open frame, with a control box marked AMF'),
 ('R4', 372, 401, 28, 40, LIKELY, 'Air valves', '372-401, 28-41', 'Two plain blocks and a pipe here'),
 ('R5', 412, 486, 23, 40, SEEN, 'Air reservoir', '412-486, 23-38', ''),
 ('R6', 576, 613, 15, 36, UNKNOWN, 'Tall cabinet', '576-613, 15-42', ''),
 ('R7', 629, 660, 30, 40, LIKELY, '480 V connections', '629-660, 30-38', 'Boxes with sockets on the front, for head-end power'),
 ('R8', 670, 703, 30, 40, LIKELY, '480 V connections', '670-703, 31-39', 'Same as R7'),
 ('L1', 221, 247, 21, -36, UNKNOWN, 'Cabinet', '211-245, 21-31', 'Moved, and cut short, to clear the truck in curves'),
 ('L2t', 307, 389, 21, -32, LIKELY, 'Waste tank?', '307-389, 21-37', 'Slanted end. Not on Amfleet I 21020'),
 ('L3', 426, 481, 21, -36, LIKELY, 'Battery box', '426-481, 21-41', 'On Amfleet I 5 in shorter, for a shell screw'),
 ('L4', 508, 564, 21, -36, LIKELY, 'Battery box', '508-564, 22-41', ''),
 ('L5', 571, 608, 20, -36, UNKNOWN, 'Cabinet', '571-608, 20-42', ''),
 ('L6', 623, 641, 23, -36, UNKNOWN, 'Small cabinet', '623-641, 23-41', ''),
 ('L7', 665, 721, 18, -36, LIKELY, 'Air conditioning compressor', '665-721, 20-40', 'Same as R3. The model has it 2 in lower'),
 ('L8', 721, 744, 21, -38, LIKELY, 'Duct to the compressor', '721-743, 21-25', ''),
 ('L9', 743, 768, 21, -36, UNKNOWN, 'Cabinet', '743-768, 21-42', ''),
]
# The cafe car, on a page of its own: from 43391 on the left and 43377 on the right
CAFE = [
 ('R1', 312, 383, 24, 40, SEEN, 'Air reservoir', '312-382, 25-38', '100 in nearer the restroom end than on the coach'),
 ('R2', 439, 486, 20, 36, UNKNOWN, 'Louvered box', '439-486, 20-41', 'Perhaps for the refrigerators of the snack bar'),
 ('R3', 514, 560, 20, 36, UNKNOWN, 'Louvered box', '514-563, 19-41', 'Same as R2'),
 ('R4', 569, 607, 16, 36, UNKNOWN, 'Tall cabinet', '569-606, 16-42', ''),
 ('L1', 222, 249, 18, -36, UNKNOWN, 'Tall cabinet', '225-250, 18-38', 'Moved 2 in, to match the coach'),
 ('L2', 249, 272, 16, -38, LIKELY, 'Compressor duct', '', 'Hard to see in the photo; as on the coach'),
 ('L3', 272, 330, 16, -36, LIKELY, 'Air conditioning compressor', '275-332, 16-36', 'Control box marked AMF'),
 ('L4', 346, 361, 25, -40, LIKELY, 'Air valves', '349-359, 21-36', 'One plain block here'),
 ('L5', 426, 481, 21, -36, LIKELY, 'Battery box', '426-484, 17-39', ''),
 ('L6', 508, 564, 21, -36, LIKELY, 'Battery box', '510-567, 17-40', ''),
 ('L7', 571, 608, 20, -36, UNKNOWN, 'Cabinet', '575-612, 16-40', ''),
 ('L8', 623, 641, 23, -36, UNKNOWN, 'Small cabinet', '624-644, 22-40', ''),
 ('L9', 665, 721, 18, -36, LIKELY, 'Air conditioning compressor', '665-720, 15-38', ''),
 ('L10', 721, 744, 21, -38, LIKELY, 'Compressor duct', '', 'As on the coach'),
 ('L11', 743, 768, 21, -36, UNKNOWN, 'Cabinet', '747-772, 18-39', ''),
]
CARS = {'short': 'Amfleet I (short distance)', 'long': 'Amfleet II (long distance)', 'cafe': 'Amfleet I cafe car'}


def parts(car, side=''):
    return [q for q in (CAFE if car == 'cafe' else PARTS) if q[0].startswith(side) and (car == 'long' or q[0][-1] != 't')]


# id, x, y, name, note, status, how far its badge is from the middle on the page (up: left side of the car)
STRUCT = [
 ('S1', 21.5, 41, 'Shell screw, 6 places', 'M2 x 6, up into the shell. Two are near the middle', MODEL, 97),
 ('S2', 26, 0, 'Coupler pad and screw', 'Both ends, for a Kadee-type box', MODEL, -97),
 ('S3', 139, 0, 'Socket for the truck, and screw', 'Both trucks. M2 x 6; the truck turns in it', MODEL, -97),
 ('S4', 560, 0, 'Center spine', 'Stiffens the floor', MODEL, -97),
 ('S5', 44, -58, 'Step well and skirt', 'Below the vestibule doors: 4 on I, 2 on II', SEEN, -80),
 ('S6', 881, -53, 'Truck suspension, 4 sets', 'Named on page 6', SEEN, -80),
]
# Suspension: name, status, point in the side view (inches from the truck center toward the end of the car, height), text place; the same from below
GEAR_SIDE = [
 (22, 20, 'Anchor rod', SEEN, 20, -2), (42, 39, 'V bracket under the sill', SEEN, 52, 56), (0, 25, 'Bolster end', SEEN, -30, -2),
 (0, 37, 'Coil spring with an air spring in it', SEEN, -12, 56), (-4, 19, 'Lug for the rod', LIKELY, -4, -2),
]
GEAR_BELOW = [   # the last number: which margin
 (0, 0, 'Socket for the truck', MODEL, 1), (0, 25, 'Bolster', SEEN, 1), (-9, -44, 'Spring seat', SEEN, 1),
 (16, -53, 'Anchor rod', SEEN, -1), (40, 52, 'V bracket', SEEN, -1),
]
TRUCK_SIDE = [   # x, z, name, status, text x, text z
 (0, 21, 'Frame dips under the bolster', MODEL, 0, 43), (-7, 29, 'Center plate', SEEN, -30, 43), (51, 16, 'Inside bearing; the axle snaps in', SEEN, 44, 1), (-28, 20, 'Side beam of the frame', SEEN, -38, 1),
]
TRUCK_TOP = [
 (4, 5, 'Center plate, turns in the bolster', SEEN, 1), (28, 7, 'Brake calipers and arms', SEEN, 1), (-51, 7, 'Brake discs', SEEN, -1), (-26, -18, 'Side beam', SEEN, -1),
]


def load(name):
    b = open(os.path.join(STL, name), 'rb').read()
    n = int.from_bytes(b[80:84], 'little')
    a = np.frombuffer(b[84:84 + 50 * n], dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))
    return a['v'].reshape(-1, 3, 3).astype(float)


def chassis(name):
    """Undo the print orientation of a chassis STL and return prototype inches."""
    t, c = load(name), np.sqrt(.5)
    x, y, z = (t[..., 0] - t[..., 1]) * c, (t[..., 0] + t[..., 1]) * c, t[..., 2]
    return np.stack([x / MM + L / 2, -y / MM, Z_FLOOR - z / MM], -1)


def truck():
    t = load('truck.stl') / MM
    return np.stack([t[..., 0], -t[..., 1], Z_PIV - t[..., 2]], -1)


def view(tris, right, up, box, px):
    """Orthographic shaded view of box (h0, v0, h1, v1) along right and up, px pixels per inch."""
    r, u = np.array(right, float), np.array(up, float)
    d = np.cross(r, u)
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    ln = np.linalg.norm(n, axis=1)
    ok = ln > 1e-9
    n[ok] /= ln[ok][:, None]
    light = d * .7 + u * .5 - r * .35
    shade = .45 + .5 * np.clip(n @ (light / np.linalg.norm(light)), 0, 1)
    W, H = int((box[2] - box[0]) * px), int((box[3] - box[1]) * px)
    X, Y, Z = (tris @ r - box[0]) * px, (box[3] - tris @ u) * px, tris @ d
    zb, im = np.full((H, W), -1e9), np.ones((H, W))
    for i in np.nonzero(ok & (n @ d > 1e-6))[0]:
        x, y, z = X[i], Y[i], Z[i]
        x0, x1 = max(int(x.min()), 0), min(int(x.max()) + 2, W)
        y0, y1 = max(int(y.min()), 0), min(int(y.max()) + 2, H)
        D = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if x0 >= x1 or y0 >= y1 or abs(D) < 1e-9:
            continue
        gx, gy = np.arange(x0, x1) + .5, (np.arange(y0, y1) + .5)[:, None]
        a = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / D
        b = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / D
        zz = a * z[0] + b * z[1] + (1 - a - b) * z[2]
        m = (a >= -1e-6) & (b >= -1e-6) & (a + b <= 1 + 1e-6) & (zz > zb[y0:y1, x0:x1])
        zb[y0:y1, x0:x1][m] = zz[m]
        im[y0:y1, x0:x1][m] = shade[i]
    edge = np.zeros((H, W), bool)
    for ax in (0, 1):
        edge |= np.abs(zb - np.roll(zb, 1, ax)) > .7
    im[edge] *= .4
    g = (np.clip(im, 0, 1) * 255).astype('u1')
    return np.dstack([g, g, g, np.where((zb > -1e8) | edge, 255, 0)]).astype('u1').copy()


class Page:
    def __init__(s, c, title, sub):
        s.c = c
        s.text(36, 44, title, 17, bold=True)
        s.text(36, 60, sub, 9.5, color=(.3, .3, .3))

    def font(s, size, bold):
        s.c.select_font_face('sans-serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        s.c.set_font_size(size)

    def width(s, t, size=8.5, bold=False):
        s.font(size, bold)
        return s.c.text_extents(t).x_advance

    def text(s, x, y, t, size=8.5, bold=False, color=(.1, .1, .1), align=0):
        w = s.width(t, size, bold)
        s.c.set_source_rgb(*color)
        s.c.move_to(x - w * align, y)
        s.c.show_text(t)
        s.c.new_path()
        return w

    def badge(s, x, y, t, color, r=8):
        t = t.rstrip('t')
        s.c.new_path()
        s.c.arc(x, y, r, 0, 2 * np.pi)
        s.c.set_source_rgb(*color)
        s.c.fill()
        size = min(7.5, 7.5 * (1.72 * r) / s.width(t, 7.5, True))
        s.text(x, y + .36 * size, t, size, True, (1, 1, 1), .5)

    def line(s, pts, color, dot=False):
        s.c.new_path()
        s.c.move_to(*pts[0])
        for p in pts[1:]:
            s.c.line_to(*p)
        s.c.set_source_rgb(*color)
        s.c.set_line_width(.8)
        s.c.stroke()
        if dot:
            s.c.arc(*pts[0], 1.9, 0, 2 * np.pi)
            s.c.fill()

    def image(s, a, x, y, w):
        rgba = a.copy()
        rgba[a[..., 3] == 0] = 0
        surf = cairo.ImageSurface.create_for_data(rgba, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
        s.c.save()
        s.c.translate(x, y)
        s.c.scale(w / a.shape[1], w / a.shape[1])
        s.c.set_source_surface(surf)
        s.c.paint()
        s.c.restore()

    def key(s, y, kinds):
        x = 36
        for k in kinds:
            s.c.new_path()
            s.c.arc(x + 4, y - 3, 4, 0, 2 * np.pi)
            s.c.set_source_rgb(*COLOR[k])
            s.c.fill()
            x += 12 + s.text(x + 12, y, MEANING[k], 8) + 16

    def names(s, items, top, step=15, split=PW / 2):
        """Badge and name under a drawing for (x, y, id, name, status): names left of split go to the left, the others to the right, and rows are chosen so that no line crosses a name."""
        items = sorted(items)
        span = []
        for x, _, n, name, _ in items:
            w = 13 + s.width(name, 8.5)
            left = x < split
            span.append((x - w - 4, x + 9, left) if left else (x - 9, x + w + 4, left))
        rows = [0] * len(items)
        for _ in range(60):
            for i, (a, b, _) in enumerate(span):
                for j, q in enumerate(items):
                    if j != i and (a - 5 < q[0] < b + 5 and rows[i] <= rows[j] or rows[i] == rows[j] and i < j and a < span[j][1] and span[j][0] < b):
                        rows[i] = rows[j] + 1
        for (x, y, n, name, st), r, (_, _, left) in zip(items, rows, span):
            ly = top + r * step
            s.line([(x, y), (x, ly - 7)], COLOR[st], dot=True)
            s.badge(x, ly, n, COLOR[st], 7.2)
            s.text(x + (-11 if left else 11), ly + 3, name, 8.5, align=1 if left else 0)


def side_names(p, labels, edges, cy):
    """Names beside a drawing seen from above or below, for (px, py, name, status, side): side -1 is the left margin."""
    for side, edge in zip((-1, 1), edges):
        some = sorted([q for q in labels if q[4] == side], key=lambda q: q[1])
        for i, (x, y, name, st, _) in enumerate(some):
            ty = cy + (i - (len(some) - 1) / 2) * 20
            p.line([(x, y), (edge - side * 14, ty), (edge - side * 4, ty)], COLOR[st], dot=True)
            p.text(edge, ty + 3, name, 9, color=COLOR[st], align=0 if side > 0 else 1)


def underside(c, car):
    p = Page(c, f'{CARS[car]}: chassis seen from below', f'stl/chassis_{car}, restroom end at the left: the end with the group of {"three" if car == "cafe" else "four"} windows. Left and right are as you face that end.')
    k, ox, cy = 700 / L, 46, 215                          # points per inch
    p.image(view(chassis(f'chassis_{car}.stl'), (1, 0, 0), (0, -1, 0), (0, -64, L, 64), 3), ox, cy - 64 * k, 700)
    X = lambda x: ox + x * k
    for n, x0, x1, zb, y, st, *_ in parts(car):
        side, xm = (-1 if y < 0 else 1), X((x0 + x1) / 2)
        p.line([(xm, cy + y * k), (xm, cy + side * 73)], COLOR[st])
        p.badge(xm, cy + side * 80, n, COLOR[st], 7.8)
    for n, x, y, name, note, st, far in STRUCT:
        p.line([(X(x), cy + y * k), (X(x), cy + far)], COLOR[st], dot=True)
        p.badge(X(x), cy + far, n, COLOR[st])
    p.text(396, cy - 116, 'LEFT SIDE OF THE CAR', 8.5, True, align=.5)
    p.text(396, cy + 118, 'RIGHT SIDE OF THE CAR', 8.5, True, align=.5)
    y = 366
    for col, side, head in ((0, 'L', 'Left side'), (1, 'R', 'Right side')):
        x = 36 + col * 230
        p.text(x, y, head, 10, True)
        for i, q in enumerate(parts(car, side)):
            p.badge(x + 8, y + 16 + i * 17, q[0], COLOR[q[5]], 7.5)
            p.text(x + 22, y + 19 + i * 17, q[6], 9, bold=q[0][-1] == 't')
    x = 36 + 460
    p.text(x, y, 'Structure and trucks', 10, True)
    for i, (n, _, _, name, note, st, _) in enumerate(STRUCT):
        p.badge(x + 8, y + 16 + i * 26, n, COLOR[st], 7.5)
        p.text(x + 22, y + 16 + i * 26, name, 9)
        p.text(x + 22, y + 26 + i * 26, note, 7.5, color=(.35, .35, .35))
    p.key(592, (SEEN, LIKELY, UNKNOWN, MODEL))
    c.show_page()


SIDES = {'long': ('Underfloor equipment from each side', 'Amfleet II, without the trucks. Amfleet I has the same but for the tank. ',
                  'Follows 25003, and 21020 agrees', 'Follows 82611; not checked on an Amfleet II'),
         'cafe': ('Underfloor equipment of the cafe car from each side', 'Without the trucks. ', 'Follows 43391', 'Follows 43377. Dark beyond R4: there may be more')}


def sides(c, car):
    title, sub, left, right = SIDES[car]
    p = Page(c, title, sub + 'On the car, everything above the dashed line is behind the side.')
    t = chassis(f'chassis_{car}.stl')
    for side, head, base in (('L', f'Left side: restroom end to the left. {left}', 168), ('R', f'Right side: restroom end to the right. {right}', 352)):
        x0, x1 = 196, 792
        k = 720 / (x1 - x0)
        sg = -1 if side == 'L' else 1
        X = (lambda x: 36 + (x - x0) * k) if side == 'L' else (lambda x: 36 + (x1 - x) * k)
        box = (x0, 11, x1, 51) if side == 'L' else (-x1, 11, -x0, 51)
        near = t[(t[..., 2].min(1) > 43) | (t[..., 1].mean(1) * sg > 8)]     # leave out the far side and the spine
        p.image(view(near, (-sg, 0, 0), (0, 0, 1), box, 6), 36, base - 40 * k, 720)
        Z = lambda z: base - (z - 11) * k
        c.set_dash([3, 3])
        p.line([(36, Z(43)), (756, Z(43))], (.35, .35, .40))
        c.set_dash([])
        p.text(36, base - 40 * k - 10, head, 11, True)
        p.names([(X((a + b) / 2), Z(zb + 3), n, name, st) for n, a, b, zb, y, st, name, *_ in parts(car, side)], base + 22, split=690)
    p.key(592, (SEEN, LIKELY, UNKNOWN))
    c.show_page()


def evidence(c, title, items, right, left, notes):
    p = Page(c, title, 'Inches from the restroom end and above the rail. Measured by solving for the camera from windows, wheels, and ends.')
    y, cx = 74, (210, 290, 400)
    for side, head, car in (('R', 'Right side', right), ('L', 'Left side', left)):
        y += 8
        for x, h in zip((36,) + cx, (head, 'Model, x', car, 'Note')):
            p.text(x, y, h, 9, True)
        for n, a, b, zb, _, st, name, seen, note in [q for q in items if q[0][0] == side]:
            y += 14.5
            p.badge(43, y - 2.8, n, COLOR[st], 6.8)
            p.text(55, y, name, 8.6, color=COLOR[st])
            for x, s_ in zip(cx, (f'{a}-{b}', seen, note)):
                p.text(x, y, s_, 8.6, x == cx[0])
        y += 16
    y += 6
    for s_ in notes:
        p.text(36, y, s_, 8.2)
        y += 12
    p.key(592, (SEEN, LIKELY, UNKNOWN))
    c.show_page()


def main():
    pdf = cairo.PDFSurface(os.path.join(HERE, 'chassis_labels.pdf'), PW, PH)
    pdf.set_metadata(cairo.PDFMetadata.TITLE, 'Amfleet chassis: what each part is')
    c = cairo.Context(pdf)
    for car in CARS:                                           # pages 1 to 3
        underside(c, car)
    for car in SIDES:                                          # 4 and 5
        sides(c, car)

    # ---- page 6: suspension on the chassis
    t = chassis('chassis_short.stl')
    p = Page(c, 'Truck suspension that belongs to the chassis', 'Truck at the restroom end, left side, without the truck itself. On the real car, too, the bolster stays square to the body while the frame turns under it.')
    tc, k, x0, x1 = TRUCKS[0], 4.2, 54, 224
    base, ox = 292, 40
    near = t[(t[..., 2].min(1) > 43) | (t[..., 1].mean(1) < -8)]
    p.image(view(near, (1, 0, 0), (0, 0, 1), (x0, 8, x1, 51), 12), ox, base - 43 * k, (x1 - x0) * k)
    X, Z = (lambda x: ox + (tc - x - x0) * k), (lambda z: base - (z - 8) * k)
    for x, z, name, st, lx, lz in GEAR_SIDE:
        p.line([(X(x), Z(z)), (X(lx), Z(lz) + (3 if lz > z else -9))], COLOR[st], dot=True)
        p.text(X(lx), Z(lz), name, 9.5, color=COLOR[st], align=.5)
    k, cy, ox = 1.75, 472, 104
    p.image(view(t, (1, 0, 0), (0, -1, 0), (70, -64, 210, 64), 8), ox, cy - 64 * k, 140 * k)
    p.text(ox, cy - 64 * k - 6, 'From below, restroom end at the left, left side of the car up', 9, True)
    side_names(p, [(ox + (tc - x - 70) * k, cy + y * k, name, st, m) for x, y, name, st, m in GEAR_BELOW], (ox - 14, ox + 140 * k + 30), cy)
    for i, s_ in enumerate(('Source: exploded view and tables in', 'DOT/FRA/ORD-96/01, pages A1-3 to A1-15.', 'From the truck center: springs 45 in out,', 'anchor rods 54 in out and 20 in up.', '',
                            'The other truck is the mirror image: the', 'V bracket is always on the side of the', 'nearest end of the car.', '',
                            'Shapes of the brackets: photos of 82611', 'and 25003.')):
        p.text(556, 396 + i * 13, s_, 8.5)
    p.key(592, (SEEN, LIKELY, MODEL))
    c.show_page()

    # ---- page 7: truck
    tr = truck()
    p = Page(c, 'Budd Pioneer III truck', 'stl/truck, after the exploded view in DOT/FRA/ORD-96/01, page A1-4. One piece here, and simplified. All trucks are the same.')
    k, x0 = 4.4, -66
    base, ox = 296, 106
    p.image(view(tr, (1, 0, 0), (0, 0, 1), (x0, 5, 66, 36), 14), ox, base - 31 * k, 132 * k)
    X, Z = (lambda x: ox + (x - x0) * k), (lambda z: base - (z - 5) * k)
    for x, z, name, st, lx, lz in TRUCK_SIDE:
        p.line([(X(x), Z(z)), (X(lx), Z(lz) + (3 if lz > z else -9))], COLOR[st], dot=True)
        p.text(X(lx), Z(lz), name, 9.5, color=COLOR[st], align=.5)
    k, cy, ox = 2.5, 436, 140
    p.image(view(tr, (1, 0, 0), (0, 1, 0), (x0, -32, 66, 32), 10), ox, cy - 32 * k, 132 * k)
    p.text(ox, cy - 32 * k - 8, 'From above', 9, True)
    side_names(p, [(ox + (x - x0) * k, cy - y * k, name, st, m) for x, y, name, st, m in TRUCK_TOP], (ox - 26, ox + 132 * k + 40), cy)
    for i, s_ in enumerate(('The bearings are inside the wheels, so the wheels are in plain view. The real frame is two halves that can twist against each other: that is not modeled.',
                            'The bolster, springs and anchor rods are on the chassis: see page 6.',
                            'stl/truck_metal is the same but for smaller bearings, for bought wheelsets. Wheels are 36 in, as on the real car.')):
        p.text(36, 536 + i * 14, s_, 9)
    p.key(592, (SEEN, MODEL))
    c.show_page()

    evidence(c, 'How each part was checked', PARTS, '82611, Amfleet I', '25003, Amfleet II', (
        'The equipment was taken to hang about 48 in out from the middle. If it hangs farther in, its place along the car is off by some inches.',
        'Amfleet I 21020, seen square from the side, has the same boxes on the left as Amfleet II 25003, but no tank.',
        'No photo of the right side of an Amfleet II was measured: there the model copies the Amfleet I. Nor was any photo of the underside found, so how far across the boxes reach is a guess.',
        'Photos: 82611 "Phase VII Amfleet I car on Amtrak Vermonter November 2025," 25003 "Amtrak Phase VII Amfleet II" (Wikimedia Commons); 21020 in "50 Years of Amfleet,"',
        'Passenger Train Journal.'))
    evidence(c, 'How each part of the cafe car was checked', CAFE, '43377', '43391', (
        'The equipment was taken to hang about 50 in out from the middle. The batteries and all that is behind them are where the coaches have them, within 5 in.',
        'Photos: 43377 "Amtrak Phase 7 Amfleet Cafe Car," 43391 "Amfleet I Cafe Car, labeled for Northeast Regional service" (Wikimedia Commons).'))
    pdf.finish()


if __name__ == '__main__':
    main()
