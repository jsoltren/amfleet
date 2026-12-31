#!/usr/bin/env python3
"""Waterslide decals for the Metroliner coaches, one set for a pair of cars, HO 1:87.1.

    python3 decals/metroliner.py                    # all sets, with their default car numbers. Needs pycairo
    python3 decals/metroliner.py amtrak2 814 822    # one set and two car numbers. Sets: prr, pc, arrow, amtrak1 (cars as built); amtrak2 (rebuilt cars)

Writes decals/Metroliner_<set>_<numbers>.pdf, four US Letter pages, to print at 100%:
1 for clear film, 2 for white film, 3 where everything goes, 4 painting and order of work.

Drawing units are prototype inches. On the sides x is the model's, from the blind end, and z the height above the rail; on the nose y runs to the right as
you face it. Sizes come from metroliner.scad. The pen and the page helpers are the Amfleet's, in decals.py.
"""
import math, os, re, sys
import cairo
import decals as D
from decals import INK, WHITE, RED, SILVER, GLASS, BLUE12, Pen, at, new_page, ruler, say, smooth

HERE = os.path.dirname(os.path.abspath(__file__))
P = D.scad(os.path.join(HERE, "..", "metroliner.scad"))
L, WINS, WIN_W, (WZ0, WZ1), HALF = D.L, D.WINS, D.WIN_W, D.WIN_Z["short"], P["half_x"]
(Z0, Z1), PLATE, DOOR, CWIN, XS = P["band"], P["plate"], P["cab_door"], P["cab_win"], P["x_shell"]
B0, B1 = 44.5, 914                                # the smooth band, from door post to door post
T0, T1 = Z0-2, Z1+2                               # the two moldings
SPLIT = 570                                       # the halves of a band meet here, between two windows
HOLES = [(x-WIN_W/2, x+WIN_W/2) for x in WINS] + [tuple(HALF)]
BLUE2, PALE = (.13, .28, .56), (.88, .88, .86)
SETS = {"prr": ("Pennsylvania", "1968", 800, 826), "pc": ("Penn_Central", "from 1969", 803, 801), "arrow": ("Amtrak_arrow", "from about 1972", 815, 813),
        "amtrak1": ("Amtrak_phase_I", "from 1972", 809, 826), "amtrak2": ("Amtrak_phase_II_rebuilt", "from 1979", 823, 824)}
TITLE = {"prr": "PENNSYLVANIA", "pc": "PENN CENTRAL", "arrow": "AMTRAK, WITH ARROW PLATES", "amtrak1": "AMTRAK PHASE I", "amtrak2": "AMTRAK PHASE II, REBUILT"}
BANDS = ("amtrak1", "amtrak2")                    # the schemes with a painted band; the others have red pinstripes
SIDE = {-1: "right", 1: "left"}


def side_pen(c, k): return Pen(c, (lambda x, z: (x, z)) if k < 0 else (lambda x, z: (L-x, z)))
def halfw(z):                                     # half width of the body, from amfleet.scad
    s = sorted((b, a) for a, b in eval(re.search(r"sect = (\[\[.*?\]\]);", open(os.path.join(HERE, "..", "amfleet.scad")).read().replace("H]", "152]"), re.S)[1]))
    for (a, u), (b, v) in zip(s, s[1:]):
        if a <= z <= b: return u + (v-u)*(z-a)/(b-a)
    return 0
FACE = [(halfw(z)-3.6, z) for z in range(51, 134, 2)] + [(halfw(133.6)-4.2, 133.6)]           # edge of the flat face, inside of its rounded corners


# ---- Marks ----
def way(p): return 1 if p.f(1, 0)[0] > p.f(0, 0)[0] else -1      # the marks read the same on both sides of the car, though x runs the other way on the left
def keystone(p, x, z, h, edge=True):
    """The Pennsylvania's, traced from 826: h inches high."""
    k = h/17.4; o = [(-6.7, 8.7), (6.7, 8.7), (6.0, 5.7), (9.4, 5.7), (5.0, -8.7), (-5.0, -8.7), (-9.4, 5.7), (-6.0, 5.7)]
    for f, col in ((1, RED), (.88, (.93, .80, .52)), (.82, RED)): p.poly([(x+a*k*f, z+b*k*f) for a, b in o]); p.fill(col)
    cream = (.96, .90, .74)
    for dx, dz, s, t in ((-2.5, .2, 6.4, "R"), (2.5, .2, 6.4, "R"), (0, 1.6, 9.0, "P")): p.text(x+dx*k, z+dz*k, s*k, t, cream, "Nimbus Sans", bold=False, squeeze=.8, edge=(RED, .25*k))
def worms(p, x, z, w, col=INK):
    """Penn Central's P and C, traced from the nose of 801: w inches wide."""
    k, f = w/397, way(p)
    def poly(pts): p.poly(D.fillet([(x+f*(a-333.5)*k, z-(b-385.5)*k, r*k) for a, b, r in pts])); p.fill(col)
    poly([(178, 278, 0), (534, 282, 34), (497, 437, 46), (262, 432, 0), (270, 393, 0), (466, 393, 14), (485, 325, 6), (212, 318, 0), (180, 487, 0), (135, 487, 0)])
    poly([(233, 334, 34), (468, 338, 0), (458, 378, 0), (262, 378, 8), (245, 452, 5), (500, 455, 0), (492, 493, 0), (199, 489, 34)])
def arrow(p, x, z, w, word=True):
    """Amtrak's mark of 1971, w inches wide: chevrons and shaft."""
    k, f = w/40, way(p); q = lambda *pts: p.poly([(x+f*a*k, z+b*k) for a, b in pts])
    q((-20, 13), (-14.5, 13), (-4, 0), (-14.5, -13), (-20, -13), (-9.5, 0)); p.fill(RED)
    for s in (1, -1): q((-12.5, 13*s), (-7, 13*s), (-1.5, 6.6*s), (20, 6.6*s), (20, .8*s), (-2.6, .8*s)); p.fill(BLUE12)
def plate(p, x, z, w=23, h=32):
    """White plate with the arrow, from 815."""
    p.box(x, z, w, h, WHITE); arrow(p, x, z-.5, w*.84); p.text(x+3*way(p), z+h*.32, 3.6, "Amtrak", INK, "Nimbus Sans", bold=False, squeeze=.94)
def number_board(p, num):
    """White, with the number in a rounded frame. Fits the raised frame on the nose."""
    p.box(45.5, 101.5, 19.4, 13.4, WHITE, .4); p.rrect(45.5, 101.5, 15.2, 9.6, 2); p.stroke(INK, .7); p.text(45.5, 101.5, 6.7, str(num), INK, "Nimbus Sans", width=12.2)
def digits(p, x, num): p.text(x, 62.5, 5.4, " ".join(str(num)), INK, "Nimbus Sans", width=16)


# ---- Sides ----
def pin(p, a, b):
    for z in (T0, T1): p.bar(a, b, z-.85, z+.85, RED)
def loop(p):
    """The two pinstripes run over the door and meet on the nose."""
    r, x = 9, 977
    pts = [(916, T0)] + [(x-r+r*math.sin(a), T0+r-r*math.cos(a)) for a in [math.radians(v) for v in range(0, 91, 6)]] + [(x-r+r*math.cos(a), T1-r+r*math.sin(a)) for a in [math.radians(v) for v in range(0, 91, 6)]] + [(916, T1)]
    p.line(pts, RED, 1.7)
def stripes(which):
    if which == "amtrak1": v = [(WHITE, 2), (RED, 15.4), (WHITE, 1.3), (BLUE12, 0), (WHITE, 2)]
    else: v = [(WHITE, 1.5), (RED, 16.4), (WHITE, 1.6), (BLUE2, 0), (WHITE, 1.5)]
    rest = Z1-Z0 - sum(h for _, h in v); return [(c, h or rest) for c, h in v]
def flat(p, which, a, b):
    z = Z1
    for col, h in stripes(which): p.bar(a, b, z-h, z, col); z -= h
M = Z0 + 17.2                                     # middle of the arrow and of the bars behind it
def bars(p, a, b):
    p.bar(a, b, Z0, Z1, WHITE)
    for s in (1, -1): p.bar(a, b, M+s*.9, M+s*6.4, BLUE12)
def band(p, which):
    flat(p, which, B0, B1)
    if which == "amtrak1":                        # from 809: the arrow points to the cab
        p.bar(884.5, B1, Z0, Z1, WHITE); T = Z1-2-M
        p.poly([(885.5, M+T), (891, M+T), (901, M), (891, M-T), (885.5, M-T), (895.5, M)]); p.fill(RED)
        for s in (1, -1): p.poly([(893.5, M+s*T), (901.5, M+s*T), (906, M+s*6.4), (B1, M+s*6.4), (B1, M+s*.9), (903, M+s*.9)]); p.fill(BLUE12)
        p.text(479, Z1-10, 5, "Amtrak", WHITE, "Nimbus Sans", squeeze=.94)
    else:
        p.text(479, 103, 5.4, "Amtrak", WHITE, "Nimbus Sans", squeeze=.94)
        for x in (899, 60): p.text(x, 104.5, 4.8, "Coach", WHITE, "Nimbus Sans", squeeze=.9)
def cut_band(p, which):
    c = p.c; c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); p.rrect((B0+B1)/2, (Z0+Z1)/2, B1-B0, Z1-Z0)
    for a, b in HOLES: p.rrect((a+b)/2, (WZ0+WZ1)/2, b-a+.8, WZ1-WZ0+.8, 3.9)
    c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING); band(p, which); c.restore()
def door_leaf(p, which):
    c = p.c; c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); p.rrect(sum(DOOR)/2, (Z0+Z1)/2, DOOR[1]-DOOR[0]-.8, Z1-Z0); p.rrect(934.2, 95.2, 20.4, 21.4, 4.4)
    c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING); (bars(p, *DOOR) if which == "amtrak1" else flat(p, which, *DOOR)); c.restore()
def nose_loop(p, k):
    """Phase I: the white field round the cab window, with the ends of the two bars."""
    c = p.c; c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); a, b = XS+1.2, 977
    p.poly(D.fillet([(a, T0, 0), (b, T0, 9), (b, T1, 9), (a, T1, 0)]))
    if k < 0: p.rrect((CWIN[0]+CWIN[1])/2, (CWIN[2]+CWIN[3])/2, CWIN[1]-CWIN[0]+4, CWIN[3]-CWIN[2]+4, 5)
    c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING); p.bar(a, b, T0, T1, WHITE)
    for s in (1, -1): p.bar(a, a+2.5, M+s*.9, M+s*6.4, BLUE12)
    c.restore()
def art(c, which, num, k):
    """Everything on one side, for the pictures and the placing plan."""
    p = side_pen(c, k)
    if which in BANDS:
        cut_band(p, which); door_leaf(p, which)
        if which == "amtrak1": nose_loop(p, k)
    else: pin(p, B0, B1); loop(p)
    if which == "prr": keystone(p, 898.5, 95, 15.5); keystone(p, 59, 95, 15.5)
    if which == "pc": worms(p, 898.5, 95, 17); worms(p, 59, 95, 17)
    if which == "arrow": plate(p, 899, 96); plate(p, 59, 96)
    digits(p, (PLATE[0]+PLATE[1])/2, num)


# ---- Nose ----
def face_clip(p, a=-99, b=99, holes=True):
    """Clips to the flat face between y = a and b, without windows, number board, and marker lights."""
    c = p.c; c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    p.poly([(min(w, b), z) for w, z in FACE] + [(max(-w, a), z) for w, z in FACE[::-1]])
    if holes:
        if a < -40: p.rrect(-42.75, 100.5, 27.5, 23, 5); p.circle(-45, 132, 5.2)
        if a < -20 < b: p.rrect(-12.75, 100.5, 18.5, 23, 5)
        if b > 40: p.rrect(45.5, 101.5, 22, 16, .5); p.circle(45, 132, 5.2)
    c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
def nose1(p, left):
    c = p.c; c.save(); face_clip(p, *((-99, -26.6) if left else (26.6, 99))); p.bar(-70, 70, 50, 136, RED if left else BLUE12)
    if left: p.text(-42, 58, 6.4, "Amtrak", WHITE, "Nimbus Sans", width=26)
    c.restore()
def nose2(p):
    """From 880: the edge of the red and the blue follows the letters."""
    c = p.c; c.save(); face_clip(p); base, cap = 61.3, 25; x0, w = 1.6, 117
    p.bar(-70, 70, 50, 136, RED); p.bar(-70, 70, 50, base, BLUE2); p.bar(-34, 38, base-.1, base+15, BLUE2)
    p.poly([(-55, base-.1), (-37.5, base-.1), (-46.5, base+17)]); p.fill(BLUE2)                      # under and in the A
    p.poly([(45, base-.1), (57, base-.1), (46, base+11)]); p.fill(BLUE2)                              # under the k
    p.text(x0, base+cap/2, cap, "Amtrak", WHITE, "Nimbus Sans", width=w, edge=(INK, .8)); c.restore()
def nose_art(c, which, num):
    p = Pen(c)
    if which == "amtrak1": nose1(p, True); nose1(p, False)
    if which == "amtrak2": nose2(p)
    if which == "prr": keystone(p, 44.8, 68, 17.4)
    if which == "pc": p.box(-43.5, 67, 25, 16, WHITE); worms(p, -43.5, 67, 22)
    if which == "arrow": plate(p, -43.5, 66, 17, 19)
    number_board(p, num)


# ---- Sheets ----
U = 25.4/D.SCALE
def piece(k, a, b, z0, z1, f, show=True):
    """f(pen) in a box from x = a to b, z = z0 to z1, with a cutting line just outside. Placed by its upper left corner."""
    def go(p):
        c = p.c; q = side_pen(c, k) if k else Pen(c); lo = min(q.f(a, 0)[0], q.f(b, 0)[0]); w, h = b-a, z1-z0
        c.translate(-lo, z1); c.rectangle(lo-.7, -z1-.7, w+1.4, h+1.4); c.set_source_rgb(.72, .72, .74); c.set_line_width(.5); c.stroke()
        c.rectangle(lo, -z1, w, h); c.clip(); f(q)
    return go


def sheet(which, nums, path):
    s = cairo.PDFSurface(path, 279.4*D.MM, 215.9*D.MM); c = cairo.Context(s); name = f"METROLINER COACHES {nums[0]} AND {nums[1]}    {TITLE[which]}"
    s.set_metadata(cairo.PDFMetadata.TITLE, f"Metroliner coaches {nums[0]} and {nums[1]}, {TITLE[which].title()}: HO decals"); head = f"{name}    HO 1:87.1    print at 100%"
    pins = which not in BANDS
    # 1: clear film
    say(c, 12, 14, f"1  CLEAR FILM    {head}", 9, True, INK); say(c, 12, 23, "N  numbers for the sides: 2 per car, 2 spare")
    for j, n in enumerate(nums): [at(c, 18+i*9+j*46, 28, lambda p, n=n: (p.c.translate(0, 62.5), digits(p, 0, n))) for i in range(4)]
    y = 38
    if which == "pc":
        say(c, 12, y, "L  Penn Central marks for the sides: 4 per car, 2 spare"); [at(c, 16+i*9, y+5, lambda p: worms(p, 0, 0, 17)) for i in range(10)]; y += 16
    if pins:
        say(c, 12, y, "P  pinstripes, on the moldings above and below the windows: 4 per car, 2 spare"); y += 3
        for i in range(10): at(c, 12, y, piece(0, B0, B1, -1.6, 1.6, lambda p: p.bar(B0, B1, -.85, .85, RED))); y += 2.7
        y += 4; say(c, 12, y, "R  loops over the cab end door and round the nose: right and left, one each per car, 1 spare. Cut inside and outside of the line"); y += 2
        for i in range(6): at(c, 12+i*24, y, piece((-1, 1)[i % 2], 916, 979, T0-2, T1+2, loop))
    ruler(c, 12, 208); c.show_page()
    # 2: white film
    say(c, 12, 14, f"2  WHITE FILM    {head}    cut inside the gray lines, and cut out the windows", 9, True, INK); y = 22; H = (Z1-Z0)*U
    if not pins:
        letters = {}
        say(c, 12, y, "A and B  right side, blind end half and cab end half.    C and D  left side, cab end half and blind end half.    One row of two for each side of each car, and one spare row"); y += 2
        for r, k in enumerate((-1, 1, -1, 1, -1)):
            halves = [(B0, SPLIT+1.5), (SPLIT, B1)]
            for (a, b), X in zip(halves if k < 0 else halves[::-1], (12, 12+((SPLIT+1.5-B0) if k < 0 else (B1-SPLIT))*U+3)): at(c, X, y, piece(k, a, b, Z0, Z1, lambda p: cut_band(p, which)))
            y += H+3
        y += 4; say(c, 12, y, "E  leaves of the cab end doors: right and left, one each per car, 2 spare"); y += 1.6
        for i in range(6): at(c, 12+i*11, y, piece((-1, 1)[i % 2], *DOOR, Z0, Z1, lambda p: door_leaf(p, which)))
        if which == "amtrak1":
            say(c, 100, y-1.6, "F  beside them on the nose: right, with the cab window, and left; one each per car, 2 spare")
            for i in range(6): at(c, 100+i*11, y, piece((-1, 1)[i % 2], XS+1.2, 977, T0, T1, lambda p, k=(-1, 1)[i % 2]: nose_loop(p, k)))
        y += H+7
        say(c, 12, y, "G  nose: " + ("red panel and blue panel, one each per car, 1 spare" if which == "amtrak1" else "1 per car, 1 spare. Slit it along the joints of the door")); y += 2
        for i in range(3):
            if which == "amtrak1": [at(c, 12+i*34+(0 if l else 13), y, piece(0, *((-60.5, -26) if l else (26, 60.5)), 50.5, 134, lambda p, l=l: nose1(p, l))) for l in (True, False)]
            else: at(c, 12+i*41, y, piece(0, -60.5, 60.5, 50.5, 134, nose2))
        nx, ny = 150, y
    else:
        if which == "prr":
            say(c, 12, y, "K  keystones: 1 large one per car for the nose, 4 small ones for the sides; spares of each")
            for i in range(4): at(c, 17+i*8, y+6, lambda p: keystone(p, 0, 0, 17.4))
            for i in range(12): at(c, 50+i*7, y+6, lambda p: keystone(p, 0, 0, 15.5))
        elif which == "pc":
            say(c, 12, y, "K  plate for the nose, on the engineer's side: 1 per car, 2 spare")
            for i in range(4): at(c, 12+i*11, y+3, piece(0, -12.5, 12.5, -8, 8, lambda p: (p.box(0, 0, 25, 16, WHITE), worms(p, 0, 0, 22))))
        else:
            say(c, 12, y, "K  arrow plates: 4 per car for the sides, 2 spare, and the small one for the nose, 1 per car, 2 spare")
            for i in range(10): at(c, 12+i*9, y+3, piece(0, -11.5, 11.5, -16, 16, lambda p: plate(p, 0, 0)))
            for i in range(4): at(c, 106+i*7, y+3, piece(0, -8.5, 8.5, -9.5, 9.5, lambda p: plate(p, 0, 0, 17, 19)))
        nx, ny = 12, y+24
    say(c, nx, ny-(0 if not pins else 0), "M  number boards, in the raised frame on the nose: 1 per car, 1 spare")
    for j, n in enumerate(nums): [at(c, nx+(i+2*j)*9, ny+3, piece(0, 35.8, 55.2, 94.8, 108.2, lambda p, n=n: number_board(p, n))) for i in range(2)]
    ruler(c, 12, 208); c.show_page()
    # 3: placing plan
    say(c, 12, 14, f"3  WHERE THEY GO    {name}", 9, True, INK)
    say(c, 12, 19, "Right and left are as the engineer sees them. The cars of a pair stand blind end to blind end, so each has its cab at an outer end. A picture for placing, not for cutting.")
    g = .84*U
    for i, k in enumerate((-1, 1)):
        y0 = 70 + i*53; c.save(); c.translate(14*D.MM, y0*D.MM); c.scale(g*D.MM, g*D.MM); drawing(c, which, nums[0], k); c.restore()
        def tag(x, z, t, up):
            X, Y = 14 + (x if k < 0 else L-x)*g, y0 - z*g; Y1 = y0 - (166 if up else 4)*g
            c.set_source_rgb(.1, .25, .5); c.set_line_width(.6); c.move_to(X*D.MM, Y*D.MM); c.line_to(X*D.MM, Y1*D.MM); c.stroke(); c.arc(X*D.MM, Y1*D.MM, 6, 0, 7); c.fill(); say(c, X, Y1+.9, t, 7, True, WHITE, .5)
        if pins: tag(700, T1, "P", True); tag(300, T0, "P", False); tag(960, T0, "R", False)
        else: tag(300, Z1-1, "A" if k < 0 else "D", True); tag(740, Z1-1, "B" if k < 0 else "C", True); tag(930, 110, "E", True); which == "amtrak1" and tag(966, 80, "F", False)
        if which in ("prr", "arrow", "pc"): [tag(x, 95, "L" if which == "pc" else "K", True) for x in (898.5, 59)]
        tag(474, 62.5, "N", False); say(c, 14, y0+5, f"{SIDE[k].capitalize()} side: cab end at the {'right' if k < 0 else 'left'}", 7.5, True, INK)
    c.save(); c.translate(80*D.MM, 196*D.MM); q = 1.25*U*D.MM; c.scale(q, q); nose_drawing(c, which, nums[0]); c.restore()
    say(c, 112, 165, "The nose, 1.25 times the size of the model", 7.5, True, INK)
    for t, l in (("M  number board, at the right", True), ("K  mark" + {"prr": ", below the board", "pc": ", below the engineer's window", "arrow": ", below the engineer's window"}.get(which, ""), pins), ("G  " + ("red panel at the left, blue panel at the right; the door between them stays white" if which == "amtrak1" else "the whole face"), not pins)):
        if l: say(c, 112, 171 + 5*(t[0] != "M"), t, 7, col=INK)
    c.show_page(); paint_page(c, which, nums, name); s.finish()


def drawing(c, which, num, k):
    p = side_pen(c, k); reb = which == "amtrak2"
    if reb: p.poly([(262, 132), (278, 171), (698, 171), (775, 132)]); p.fill((.70, .71, .72)); p.bar(308, 687, 142, 161, (.45, .46, .48))
    p.bar(0, XS, 43, 146, SILVER); p.bar(4, XS, 145, 151, SILVER); p.poly([(XS, 43), (990.5, 43), (993.6, 77.6), (987, 134), (978, 147), (955, 151), (XS, 151)]); p.fill(PALE)
    for z in [50+2.95*i for i in range(9)] + [118.4+2.9*i for i in range(10)]: p.line([(B0, z), (B1, z)], (.68, .69, .71), .5)
    for z in (T0, T1): p.line([(B0, z), (B1, z)], (.6, .61, .63), .9)
    for x in (139, 853):
        for d in (-51, 51): p.circle(x+d, 18, 18); p.fill((.45, .45, .46))
    p.poly([(0, 43), (0, 30), (43, 30), (62, 43)]); p.fill(SILVER); p.poly([(912, 43), (920, 29.5), (931, 29.5), (989, 41), (989, 43)]); p.fill(PALE)
    p.box(sum(PLATE[:2])/2, 62.5, 32, 8, SILVER, .5)
    if not reb:
        for a, b in P["vents"]: p.box((a+b)/2, 58.2, b-a, 18.5, (.6, .61, .63)); [p.box(x, z, 21, 7, (.4, .41, .43)) for x in (a+13, b-13) for z in (54, 62.4)]
    for x, w, wx in ((21.5, 28, 21.5), (sum(DOOR)/2, 28, 934.2)): p.rrect(x, 89, w, 75, 5); p.stroke((.4, .4, .42), .9); p.box(wx, 95, 18.5, 19.5, GLASS, 4)
    for a, b in HOLES: p.box((a+b)/2, 95.2, b-a, 19.6, (.70, .71, .72), 3.5)
    for x in WINS: [p.box(x+d*16.5, 95.2, 30, 17, GLASS, 2) for d in (-1, 1)]
    p.box(124, 95.2, 33.4, 17, GLASS, 2)
    if k < 0: p.box((CWIN[0]+CWIN[1])/2, 95.5, 17, 29, GLASS, 4)
    p.bar(57, 248, 156, 159, (.4, .4, .42)); p.line([(100, 172), (215, 172)], (.4, .4, .42), 3); p.line([(165, 173), (60, 174), (240, 176)], (.4, .4, .42), 2)
    for x in (100, 215): p.box(x, 165, 6, 13, (.5, .3, .25))
    art(c, which, num, k)


def nose_drawing(c, which, num):
    p = Pen(c); w = [(halfw(z), z) for z in range(43, 153, 3)] + [(0, 152)]; p.poly(w + [(-a, z) for a, z in w[::-1]]); p.fill(PALE)
    for s in (-1, 1): p.poly([(s*20, 41), (s*56, 41), (s*55, 24), (s*38, 8), (s*20, 6)]); p.fill((.55, .60, .66) if which != "amtrak2" else BLUE2); [(p.circle(s*y, 36, 3.4), p.fill(WHITE if y > 40 else RED)) for y in (38.5, 46, 53.5)]
    nose_art(c, which, num)
    for y in (-26, 0, 26): p.line([(y, 51), (y, 134)], (.2, .2, .2), .9)
    p.line([(-26, 134), (26, 134)], (.2, .2, .2), .9)
    for x, b in ((-42.75, 24.5), (-12.75, 15.5)): p.box(x, 100.5, b+2.6, 22.6, INK, 4.5); p.box(x, 100.5, b, 20, GLASS, 3.5)
    p.box(0, 145, 43, 9.6, (.35, .35, .36), 2.5); [(p.circle(y, 145, 2.8), p.fill((1, .97, .8))) for y in (-12.5, 0, 12.5)]
    for y in (-45, 45): p.circle(y, 132, 4.4); p.fill(SILVER); p.circle(y, 132, 2.6); p.fill((.55, .1, .1))
    p.bar(-42, 42, 43, 50, INK)


SOURCES = {
    "prr": ["800 (hebners.net), 817 at Jenkinstown in 1968, and 826 (both Wikimedia Commons). Keystone and number traced from 826; places measured to about 2 in on 817.",
            "The letters in the keystone are drawn by eye."],
    "pc": ["803 near Princeton Junction in 1969 and 801 at Elizabeth in 1975, whose mark is traced. 803 had no mark on the nose yet: leave K off for 1969.", "The marks on the sides are placed as the keystones were."],
    "arrow": ["815 at Wilmington in 1977 for the plate by the cab, and 813 at Baltimore in 1980. The plate at the blind end is as in FRA/ORD-78-31, fig. 10.", "815 itself had an earlier housing on its roof, for a test: 813 is the better match for this model."],
    "amtrak1": ["809 at Trenton in October 1972, the right side, and 826 in the same colors, the left side (both hebners.net). Drawn from photos, to about 2 in.", "809 had bare white digits on the blue instead of the white board of 826."],
    "amtrak2": ["824 at Baltimore in September 1980 and 823 at South Elizabeth in August 1980 (hebners.net); 880 at Bowie in December 1980 (Wikimedia Commons).", "Stripes and the face measured on 880, to about 1 in. The word Coach by the doors is from 824."]}


def paint_page(c, which, nums, name):
    y = 14; say(c, 12, y, f"4  PAINT AND ORDER OF WORK    {name}, {SETS[which][1]}", 9, True, INK); y += 9; say(c, 12, y, "Paint before the decals", 8, True, INK); y += 5
    for col, what, note in [(SILVER, "Shell, back to the raised line behind the cab window, and the step wells at the blind end", "stainless steel: fine silver, with a gloss coat for the decals"),
                            (PALE, "Nose, ahead of that line, and the skirts below the cab end doors", "very light gray"), ((.12, .12, .13), "Frames of the nose windows and between them, door joints, buffer beam", "black"),
                            ((.55, .60, .66) if which != "amtrak2" else BLUE2, "Pilot", "blue" if which == "amtrak2" else "gray"), ((.25, .26, .27), "Chassis, trucks, and the deck of the pantograph", "dark gray; boxes a little lighter. One insulator of the pantograph was red"),
                            ((.70, .25, .15), "Seats", "red and orange cloth; walls beige")]:
        c.set_source_rgb(*col); c.rectangle(12*D.MM, (y-3)*D.MM, 5*D.MM, 4*D.MM); c.fill_preserve(); c.set_source_rgb(.2, .2, .2); c.set_line_width(.4); c.stroke(); say(c, 20, y, what, 7.5, True, INK); say(c, 150, y, note, 7); y += 6
    def block(title, lines):
        nonlocal y; y += 3; say(c, 12, y, title, 8, True, INK); y += 5
        for l in lines: say(c, 12, y, l, 7, col=INK); y += 4.4
    block("Printing", ["Print page 1 on clear and page 2 on white waterslide film, at 100% (\"actual size\"). The ruler on each page must measure 100 mm.", "Try both on plain paper first and hold the pieces against the shell.",
                       "Inkjet: two or three coats of clear acrylic over the dry print, or the ink will run in the water. Laser: one light coat helps.", "Printers cannot print white: the white here is the film."])
    if which in BANDS: block("Putting them on", ["1. Cut out the band pieces just inside the gray lines, then the windows, with a new blade. The band fits between the two raised moldings.", "2. A to D: start at the doors. The halves overlap by half a millimeter between two windows. Then E on the leaf of the cab end door" + (", and F beside it." if which == "amtrak1" else "."),
                          "3. G on the nose: setting solution makes the film lie down over the crease and the raised frames. Slit it along the joints of the door.", "4. M in the raised frame, N on the raised plates on the sides. Finish with satin clear."])
    else: block("Putting them on", ["1. P on the two raised moldings, from door post to door post. Red paint on the moldings, with a fine brush or a pen, does as well.", "2. R over the cab end door and round the nose. On the right it goes round the cab window." + ("" if which != "arrow" else " It was faded or gone on many cars."),
                          "3. " + {"prr": "K, the keystones", "pc": "L on the sides, and K on the nose", "arrow": "K, the plates: they cover the band beside the doors"}[which] + ", where the plan shows them.", "4. M in the raised frame, N on the raised plates on the sides. Finish with satin clear."])
    block("What is copied from what", SOURCES[which] + ["The names and marks belong to their owners. These are for your own models."]); c.show_page()


def file_name(which, nums): return f"Metroliner_{SETS[which][0]}_{nums[0]}_{nums[1]}.pdf"
def main():
    a = sys.argv[1:]
    if a and (a[0] not in SETS or len(a) not in (1, 3)): sys.exit(__doc__)
    for which in a[:1] or SETS:
        nums = a[1:3] or SETS[which][2:]; path = os.path.join(HERE, file_name(which, nums)); sheet(which, nums, path); print(os.path.relpath(path))


if __name__ == "__main__":
    main()
