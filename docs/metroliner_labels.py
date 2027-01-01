#!/usr/bin/env python3
"""Labeled drawings of the Metroliner's chassis and truck, drawn from the exported STLs.

    python3 docs/metroliner_labels.py      # needs numpy and pycairo; writes docs/metroliner_chassis_labels.pdf

Positions are prototype inches from the blind end, as in equipment() and truck_gear() in metroliner.scad. Right and left are as the engineer sees them:
right is negative Y. The drawing functions are those of chassis_labels.py.
"""
import os
import cairo
import numpy as np
from chassis_labels import (COLOR, HERE, L, LIKELY, MM, MODEL, PH, PW, SEEN, TRUCKS, UNKNOWN, Z_PIV, Page, chassis, load, side_names, view)

# id, x0, x1 in the model, bottom z, y middle, status, name, measured from the photo (x, z), note
RIGHT = [
 ('R1', 217, 256, 13, -36, UNKNOWN, 'Box with two doors', '187-256, 13', 'Cut short, to clear the truck in curves'),
 ('R2', 267, 385, 14, -36, UNKNOWN, 'Long box with two doors', '267-385, 14', ''),
 ('R3', 423, 458, 15, -36, UNKNOWN, 'Box', '423-458, 15', ''),
 ('R4', 487, 494, 22, -38, UNKNOWN, 'Post or small tank', '491', ''),
 ('R5', 515, 610, 13, -36, UNKNOWN, 'Long box with a row of vents', '515-610, 13', ''),
 ('R6', 625, 762, 13, -36, UNKNOWN, 'Long box in three parts, with vents', '625-762, 13', 'Joints at 639 and 713'),
]
BUILT = [
 ('L1', 739, 756, 13, 36, UNKNOWN, 'Narrow box', '739-756, 12', ''),
 ('L2', 694, 737, 13, 36, UNKNOWN, 'Box with four panels', '694-737, 12', ''),
 ('L3', 665, 688, 12, 36, UNKNOWN, 'Box', '665-689, 11', ''),
 ('L4', 631, 663, 14, 36, LIKELY, 'Switch box in an open bay', '631-663, 11', ''),
 ('L5', 592, 630, 12, 36, UNKNOWN, 'Box', '592-631, 10', ''),
 ('L6', 470, 589, 12, 36, UNKNOWN, 'Long box with three doors', '470-589, 9', ''),
 ('L7', 388, 457, 12, 36, LIKELY, 'Box with an air inlet', '388-457, 8', 'The front half is a screen'),
 ('L8', 289, 354, 12, 36, LIKELY, 'Air inlet with a screen', '289-355, 8', ''),
 ('L9', 212, 264, 22, 38, SEEN, 'Air tank', '173-247, 19', 'Moved, to clear the truck in curves'),
]
REBUILT = [
 ('L1', 682, 735, 12, 36, UNKNOWN, 'Ribbed box', '682-735', ''),
 ('L2', 608, 677, 12, 36, UNKNOWN, 'Box', '608-677', ''),
 ('L3', 520, 606, 12, 36, UNKNOWN, 'Long box', '520-608', ''),
 ('L4', 446, 490, 24, 32, LIKELY, 'Something set back, in shadow', '', 'Its shape is a guess'),
 ('L5', 352, 417, 12, 36, UNKNOWN, 'Ribbed box', '352-417', ''),
 ('L6', 300, 356, 17, 40, SEEN, 'Two pipes', '300-352', ''),
 ('L7', 248, 300, 12, 36, UNKNOWN, 'Box', '248-300', ''),
 ('L8', 211, 246, 21, 38, LIKELY, 'Tank', '137-213', 'Moved, to clear the truck in curves; there are several on the real car'),
]
CARS = {'metroliner': ('as built', RIGHT + BUILT), 'metroliner_rebuilt': ('rebuilt 1979-80', RIGHT + REBUILT)}
STRUCT = [
 ('S1', 21.5, 41, 'Shell screw, 6 places', 'M2 x 6, up into the shell. Two are near the middle', MODEL, 97),
 ('S2', 26, 0, 'Coupler pad and screw', 'Both ends, for a Kadee-type box', MODEL, -80),
 ('S3', 139, 0, 'Socket for the truck, and screw', 'Both trucks. M2 x 6; the truck turns in it', MODEL, -97),
 ('S4', 505, 0, 'Main transformer', 'Under the middle of the car', SEEN, -99),
 ('S5', 44, -58, 'Step well and skirt', 'Below the doors at the blind end', SEEN, -97),
 ('S6', 811, -53, 'Truck suspension, 4 sets', 'Named on page 5', SEEN, -97),
 ('S7', 955, -53, 'Skirt below the cab end door', '', SEEN, -80),
 ('S8', 979, 40, 'Pilot with lights', 'Two white lights and a red one on each side', SEEN, 97),
]
GEAR = [   # x toward the cab from the truck center, height, name, status, text place
 (-28, 20, 'Anchor rod', SEEN, -30, -2), (-46, 39, 'V bracket under the sill', SEEN, -52, 56), (4, 25, 'Bolster end', SEEN, 42, 1), (0, 38, 'Coil spring', SEEN, 8, 56), (4, 19, 'Lug for the rod', LIKELY, 6, -2)]
TSIDE = [(0, 8, 'Equalizer beam', SEEN, 0, -5), (51, 18, 'Axle box', SEEN, 56, -5), (-28.7, 16, 'Equalizer spring', SEEN, -36, -5), (51, 31, 'Cast frame', SEEN, 50, 42), (0, 32, 'Center plate', SEEN, 0, 42), (-40, 31, 'Inner frame, with the bearings', MODEL, -44, 42)]
TTOP = [(4, 5, 'Center plate, turns in the bolster', SEEN, 1), (28, 7, 'Brake arms, from the Amfleet truck', MODEL, 1), (0, -30, 'Arms to the outer frame', MODEL, -1), (-40, 40, 'Cast frame', SEEN, -1)]


def underside(c, car):
    what, items = CARS[car]
    p = Page(c, f'Metroliner coach, {what}: chassis seen from below', f'stl/chassis_{car}, cab end at the right. Right and left are as the engineer sees them.')
    k, ox, cy = 700 / L, 42, 215
    p.image(view(chassis(f'chassis_{car}.stl'), (1, 0, 0), (0, -1, 0), (0, -64, L, 64), 3), ox, cy - 64 * k, 700)
    X = lambda x: ox + x * k
    for n, x0, x1, zb, y, st, *_ in items:
        side, xm = (-1 if y < 0 else 1), X((x0 + x1) / 2)
        p.line([(xm, cy + y * k), (xm, cy + side * 73)], COLOR[st]); p.badge(xm, cy + side * 80, n, COLOR[st], 7.8)
    for n, x, y, name, note, st, far in STRUCT:
        p.line([(X(x), cy + y * k), (X(x), cy + far)], COLOR[st], dot=True); p.badge(X(x), cy + far, n, COLOR[st])
    p.text(300, cy - 112, 'RIGHT SIDE OF THE CAR', 8.5, True, align=.5); p.text(396, cy + 118, 'LEFT SIDE OF THE CAR', 8.5, True, align=.5)
    y = 366
    for col, side, head in ((0, 'R', 'Right side'), (1, 'L', 'Left side')):
        x = 36 + col * 230; p.text(x, y, head, 10, True)
        for i, q in enumerate([q for q in items if q[0][0] == side]):
            p.badge(x + 8, y + 16 + i * 17, q[0], COLOR[q[5]], 7.5); p.text(x + 22, y + 19 + i * 17, q[6], 9)
    x = 496; p.text(x, y, 'Structure and trucks', 10, True)
    for i, (n, _, _, name, note, st, _) in enumerate(STRUCT):
        p.badge(x + 8, y + 16 + i * 24, n, COLOR[st], 7.5); p.text(x + 22, y + 16 + i * 24, name, 9); p.text(x + 22, y + 26 + i * 24, note, 7.5, color=(.35, .35, .35))
    p.key(592, (SEEN, LIKELY, UNKNOWN, MODEL)); c.show_page()


def sides(c):
    p = Page(c, 'Underfloor equipment from each side', 'Without the trucks. On the car, everything above the dashed line is behind the side.')
    for (car, side, head), base, split in zip((('metroliner', 'R', 'Right side, both versions: cab end to the right. Follows 817; not checked on a rebuilt car'), ('metroliner', 'L', 'Left side as built: cab end to the left. Follows 826'),
                                        ('metroliner_rebuilt', 'L', 'Left side, rebuilt: cab end to the left. Follows 880, a parlor car')), (142, 302, 468), (80, 600, 600)):
        x0, x1 = 196, 792; k = 720 / (x1 - x0); sg = -1 if side == 'R' else 1; t = chassis(f'chassis_{car}.stl')
        X = (lambda x: 36 + (x - x0) * k) if side == 'R' else (lambda x: 36 + (x1 - x) * k)
        near = t[(t[..., 2].min(1) > 43) | (t[..., 1].mean(1) * sg > 21)]
        p.image(view(near, (-sg, 0, 0), (0, 0, 1), (x0, 9, x1, 49) if side == 'R' else (-x1, 9, -x0, 49), 6), 36, base - 40 * k, 720)
        Z = lambda z: base - (z - 9) * k
        c.set_dash([3, 3]); p.line([(36, Z(43)), (756, Z(43))], (.35, .35, .40)); c.set_dash([]); p.text(36, base - 40 * k - 6, head, 11, True)
        p.names([(X((a + b) / 2), Z(zb + 3), n, name, st) for n, a, b, zb, y, st, name, *_ in CARS[car][1] if n[0] == side], base + 18, split=split)
    p.key(592, (SEEN, LIKELY, UNKNOWN)); c.show_page()


def suspension(c):
    p = Page(c, 'Truck suspension that belongs to the chassis', 'Truck at the cab end, right side, without the truck itself. The bolster stays square to the body while the frame turns under it, as on the Amfleet.')
    t = chassis('chassis_metroliner.stl'); tc, k, x0, x1 = TRUCKS[1], 4.2, 768, 938; base, ox = 290, 40
    near = t[(t[..., 2].min(1) > 43) | (t[..., 1].mean(1) < -8)]
    p.image(view(near, (1, 0, 0), (0, 0, 1), (x0, 8, x1, 51), 12), ox, base - 43 * k, (x1 - x0) * k)
    X, Z = (lambda x: ox + (tc + x - x0) * k), (lambda z: base - (z - 8) * k)
    for x, z, name, st, lx, lz in GEAR:
        p.line([(X(x), Z(z)), (X(lx), Z(lz) + (3 if lz > z else -9))], COLOR[st], dot=True); p.text(X(lx), Z(lz), name, 9.5, color=COLOR[st], align=.5)
    y = 352
    for s_ in ('Sources: FRA-RT-73-30, figures 2.2-1 and 2.2-2, for the truck; photos of 817, 826, and 860 for the shapes. From the truck center: springs 46 in out, anchor rods 54 in out.', '',
               'Both trucks have the V brackets toward the blind end of the car. On the Amfleet they are toward the nearest end.', 'In the model the anchor rods are 2 in farther out than on the real car, so that the frame, which is outside the wheels here, can turn 12 degrees each way.', '',
               'How the equipment was measured', 'The camera of each photo was found from the windows, the doors, and the nose. The equipment was taken to hang about 47 in out from the middle: if it hangs farther in, its place along',
               'the car is off by some inches. Windows came out within 1 to 3 in. The two sides agree on the number plate and the closed vents to 1 to 4 in.',
               'Photos (Wikimedia Commons): 817 "Metroliner at Jenkinstown 1968 postcard," 826 "Metroliner1968," 880 "Southbound Amtrak Metroliner with cab car 880 at Bowie, December 1980."',
               'What the boxes hold is not known to us. The two FRA reports of 1973 and 1980 name only the transformer.', 'No photo of the underside was found, so how far across the boxes reach is a guess.'):
        p.text(36, y, s_, 8.6, s_.startswith('How the')); y += 14
    p.key(592, (SEEN, LIKELY, MODEL)); c.show_page()


def truck_page(c):
    t = load('truck_metroliner.stl') / MM; tr = np.stack([t[..., 0], -t[..., 1], Z_PIV - t[..., 2]], -1)
    p = Page(c, 'General Steel General 70 truck', 'stl/truck_metroliner, after FRA-RT-73-30, figures 2.2-1 and 2.2-2. One piece here, and simplified. Both trucks of the car are the same.')
    k, x0 = 4.4, -66; base, ox = 266, 106
    p.image(view(tr, (1, 0, 0), (0, 0, 1), (x0, 3, 66, 36), 14), ox, base - 33 * k, 132 * k); X, Z = (lambda x: ox + (x - x0) * k), (lambda z: base - (z - 3) * k)
    for x, z, name, st, lx, lz in TSIDE:
        p.line([(X(x), Z(z)), (X(lx), Z(lz) + (3 if lz > z else -9))], COLOR[st], dot=True); p.text(X(lx), Z(lz), name, 9.5, color=COLOR[st], align=.5)
    k, cy, ox = 2.3, 430, 200
    p.image(view(tr, (1, 0, 0), (0, 1, 0), (x0, -48, 66, 48), 10), ox, cy - 48 * k, 132 * k); p.text(ox, cy - 48 * k - 6, 'From above', 9, True)
    side_names(p, [(ox + (x - x0) * k, cy - y * k, name, st, m) for x, y, name, st, m in TTOP], (ox - 26, ox + 132 * k + 40), cy)
    for i, s_ in enumerate(('The real truck carries the axles in the boxes outside of the wheels. Here an inner frame like the Amfleet\'s does it, so that both','cars take the same wheels, and the outer frame is for looks.',
                            'stl/truck_metroliner_metal is for bought wheelsets: slots in its axle boxes let their points through.')): p.text(36, 552 + i * 13, s_, 9)
    p.key(596, (SEEN, MODEL)); c.show_page()


def main():
    pdf = cairo.PDFSurface(os.path.join(HERE, 'metroliner_chassis_labels.pdf'), PW, PH); pdf.set_metadata(cairo.PDFMetadata.TITLE, 'Metroliner chassis: what each part is'); c = cairo.Context(pdf)
    for car in CARS: underside(c, car)
    sides(c); truck_page(c); suspension(c); pdf.finish()


if __name__ == '__main__':
    main()
