#!/usr/bin/env python3
"""Waterslide decals for Amfleet coaches in every Amtrak scheme they have worn, and for the Amfleet I cafe car, HO 1:87.1.

    python3 decals/decals.py                    # all sheets, with their default car numbers. Needs pycairo
    python3 decals/decals.py short 4 21160      # one sheet: short (Amfleet I), long (Amfleet II) or cafe (Amfleet I cafe car), phase 1 to 7, car number

Writes decals/Amfleet_<I, II or I_cafe>_phase_<phase>_<number>.pdf, four US Letter pages, to print at 100%:
1 for clear film, 2 for white film, 3 where everything goes, 4 painting and order of work.

Drawing units are prototype inches. u runs from left to right along a side as you look at it, z is the height above the rail.
All lettering is drawn as outlines, so the PDF does not depend on fonts.
"""
import math, os, re, sys
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
MM = 72 / 25.4
SCALE = 87.1
IN = 72 / SCALE                                   # one prototype inch, in points


def scad(path):
    """The plain numbers and lists at the top of amfleet.scad, so that the decals cannot drift away from the shell."""
    env = {}
    for line in open(path):
        if line.startswith((" ", "module", "function")): continue
        for m in re.finditer(r"(\w+)\s*=\s*([-\d.,\[\]\s+*/]+);", line.split("//")[0]):
            try: env.setdefault(m[1], eval(m[2], {"__builtins__": {}}))
            except Exception: pass
        m = re.match(r"win_z\s*=\s*long \? (\[.*?\]) : (\[.*?\]);", line)
        if m: env["win_z"] = {"long": eval(m[1]), "short": eval(m[2]), "cafe": eval(m[2])}
    return env


P = scad(os.path.join(HERE, "..", "amfleet.scad"))
L, WINS, WIN_W, WIN_Z = P["Lb"], P["win_all"], P["win_w"], P["win_z"]
Z0, Z1 = P["band"]
DOOR_X, DOOR_W, DOOR_T, FLOOR, SILL, ROOF = P["door_x"], P["door_w"], P["door_t"], P["z_floor"], P["z_sill"], P["H"]
PLATE = (479.5, 62.5)                             # number board
B0, POST = 42.5, (.8, 4.6)                        # where the band starts beside a door, and its short piece on the post at the end of the car
GAP = (WINS[3] + WINS[4]) / 2                     # middle of the wide gap between the windows

RED, INK, WHITE, SILVER, GLASS = (.80, .10, .14), (.07, .07, .08), (1, 1, 1), (.80, .81, .82), (.22, .25, .28)
BLUE12, BLUE3, BLUE4 = (.10, .32, .66), (.09, .20, .55), (.07, .17, .47)
BLUE6, NAVY7, BLUE7, GREEN7 = (.05, .30, .55), (.06, .09, .27), (.0, .30, .60), (.10, .70, .47)
TEAL5, DEEP5 = (.54, .76, .81), (.10, .40, .58)
NAVY5, CAFE5, LEAF5 = (.13, .17, .42), (.36, .62, .76), (.16, .56, .27)              # cafe car, by eye from 28350
NAMES = {"short": "I", "long": "II", "cafe": "I cafe"}
CAR_WINS = {"short": WINS, "long": WINS, "cafe": [x for x in WINS if not 400 < x < 560]}       # as win_x in amfleet.scad
BOARD = (96.9, 118.9)                             # FOOD SERVICE CAR, from each end
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII"}
YEARS = {1: "as delivered, 1975", 2: "about 1976 to 1980", 3: "1976 to the 1990s", 4: "from 1993", 5: "Acela Regional, 2000 to about 2003", 6: "from 2002", 7: "from late 2024"}
SHEETS = {("short", 1): 21000, ("short", 2): 21020, ("short", 3): 21267, ("short", 4): 21160, ("short", 5): 82513, ("short", 6): 82500, ("short", 7): 82611,
          ("long", 3): 25001, ("long", 4): 25043, ("long", 6): 25067, ("long", 7): 25003,
          ("cafe", 3): 43306, ("cafe", 4): 43043, ("cafe", 5): 28350, ("cafe", 6): 43391, ("cafe", 7): 43377}


# ---- Pen ----
class Pen:
    def __init__(s, c, f=lambda x, z: (x, z)): s.c, s.f = c, f
    def poly(s, pts, close=True):
        for i, p in enumerate(pts):
            h, v = s.f(*p); (s.c.line_to if i else s.c.move_to)(h, -v)
        if close: s.c.close_path()
    def fill(s, col): s.c.set_source_rgb(*col); s.c.fill()
    def stroke(s, col=INK, w=.5): s.c.set_source_rgb(*col); s.c.set_line_width(w); s.c.stroke()
    def rrect(s, x, z, w, h, r=0):
        s.poly(fillet([(x-w/2, z-h/2, r), (x+w/2, z-h/2, r), (x+w/2, z+h/2, r), (x-w/2, z+h/2, r)]))
    def box(s, x, z, w, h, col, r=0): s.rrect(x, z, w, h, r); s.fill(col)
    def bar(s, x0, x1, z0, z1, col): s.poly([(x0, z0), (x1, z0), (x1, z1), (x0, z1)]); s.fill(col)
    def circle(s, x, z, r, n=72): s.poly([(x + r*math.cos(2*math.pi*k/n), z + r*math.sin(2*math.pi*k/n)) for k in range(n)])
    def line(s, pts, col=INK, w=.5): s.poly(pts, False); s.stroke(col, w)
    def text(s, x, z, h, txt, col, font="Nimbus Sans", bold=True, align=.5, width=None, slant=0, squeeze=1, edge=None):
        """Outlined text with capitals h inches tall, z at their middle. width: squeeze or stretch to that. edge: (color, thickness) around it."""
        c = s.c; c.save(); a, b = s.f(x, z); c.translate(a, -b)
        c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(h / .72); e = c.text_extents(txt); c.transform(cairo.Matrix(1, 0, -slant, 1, 0, 0))
        c.scale(width / e.width if width else squeeze, 1); c.move_to(-e.width*align - e.x_bearing, h/2); c.text_path(txt); c.restore()
        if edge: c.set_source_rgb(*edge[0]); c.set_line_width(2*edge[1]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
        c.set_source_rgb(*col); c.fill()


def fillet(pts):
    """Polygon with rounded corners, from (x, y, radius)."""
    out = []
    for i, (x, y, r) in enumerate(pts):
        (ax, ay, _), (bx, by, _) = pts[i-1], pts[(i+1) % len(pts)]
        la, lb = math.hypot(ax-x, ay-y), math.hypot(bx-x, by-y)
        ux, uy, vx, vy = (ax-x)/la, (ay-y)/la, (bx-x)/lb, (by-y)/lb
        cosv = ux*vx + uy*vy
        if r <= 0 or abs(cosv) > .9999: out.append((x, y)); continue
        half = math.acos(cosv)/2; d = min(r/math.tan(half), la/2, lb/2); r = d*math.tan(half)
        m = math.hypot(ux+vx, uy+vy); cx, cy = x + (ux+vx)/m*r/math.sin(half), y + (uy+vy)/m*r/math.sin(half)
        a0, a1 = math.atan2(y+uy*d-cy, x+ux*d-cx), math.atan2(y+vy*d-cy, x+vx*d-cx)
        da = (a1-a0+math.pi) % (2*math.pi) - math.pi
        out += [(cx + r*math.cos(a0+da*k/8), cy + r*math.sin(a0+da*k/8)) for k in range(9)]
    return out


def smooth(pts, n=10):
    """Curve through the points (Catmull-Rom)."""
    p = [pts[0], *pts, pts[-1]]; out = []
    for i in range(1, len(p)-2):
        for k in range(n):
            t = k/n; out.append(tuple(.5*(2*p[i][j] + (p[i+1][j]-p[i-1][j])*t + (2*p[i-1][j]-5*p[i][j]+4*p[i+1][j]-p[i+2][j])*t*t + (3*p[i][j]-p[i-1][j]-3*p[i+1][j]+p[i+2][j])*t**3) for j in (0, 1)))
    return out + [pts[-1]]


# ---- Markings ----
FRUTIGER = "Lato"                                 # nearest free font to Amtrak's
# The logo since 2000, traced from the photo of 25067, straightened. Upper edge and lower edge of each of its three strokes
STROKES = [([(-17, 2), (-10.6, 3.4), (-2.1, 3.9), (5.3, 3.1)], [(5.3, 3.1), (-2.1, 2.3), (-9.0, 1.1), (-12.8, -.3)]),
           ([(-10.4, -1.6), (-2.1, 1.5), (5, 2.7), (12.3, 3.3)], [(12.3, 3.3), (2.1, 1.0), (-3.0, -1.6), (-5.5, -3.5)]),
           ([(-3.2, -4.7), (4.0, .4), (10.6, 2.9), (18.1, 4.4)], [(18.1, 4.4), (9.8, .5), (5.6, -3.4), (3.4, -6.6)])]
def travelmark(p, x, z, w=29, col=WHITE):
    """Three strokes with AMTRAK over them, w inches wide."""
    k = w / 35.1; q = Pen(p.c, lambda a, b: p.f(x + (a-.5)*k, z + (b-.2)*k))
    for up, low in STROKES: q.poly(smooth(up) + smooth(low)); q.fill(col)
    q.text(2, 5.9, 2.2, "AMTRAK", col, "Nimbus Sans", width=27)
def wordmark(p, x, z, h, col, **o): p.text(x, z, h, "Amtrak", col, "Nimbus Sans", squeeze=.94, **o)
def number(p, x, z, num, h=4.3, col=WHITE): p.text(x, z, h, str(num), col, FRUTIGER, squeeze=.84)
def northeast_regional(p, x, z):
    """On the wall of the galley, Phase VI. Measured on 43391."""
    p.text(x-11.5, z, 5.2, "NORTHEAST", WHITE, FRUTIGER, width=56, align=1); p.text(x+11, z, 5.2, "REGIONAL", WHITE, FRUTIGER, width=57.5, align=0)
    p.circle(x, z+.6, 7.4); p.fill(WHITE); p.text(x+.6, z+1.6, 7.6, "R", BLUE6, FRUTIGER)
    for i in range(3): p.line([(x-5.6+2.2*i, z-6.6-.5*i), (x-1+2*i, z-3.4), (x+6.6, z-1.6-1.1*i)], BLUE6, .7)
def wheelchair(p, x, z, r, col=WHITE, back=None):
    p.circle(x, z, r); p.fill(col if back is None else back); c = INK if back is None else col; k = r/6
    p.circle(x-.5*k, z+3.7*k, .85*k); p.fill(c)
    p.line([(x-.5*k, z+2.4*k), (x-.4*k, z-.4*k), (x+1.9*k, z-.4*k), (x+2.9*k, z-3.0*k)], c, 1.0*k); p.line([(x-.4*k, z+1.1*k), (x+1.6*k, z+1.1*k)], c, .8*k)
    p.line([(x-.7*k + 2.4*k*math.cos(a), z-1.5*k + 2.4*k*math.sin(a)) for a in [math.radians(v) for v in range(125, 325, 10)]], c, .75*k)
def northeast_direct(p, x, z):
    for col, edge in ((WHITE, 1.1), (None, 0)):
        o = {"edge": (WHITE, 1.1)} if edge else {}
        p.text(x-14, z+5.3, 3.9, "Amtrak", BLUE4, "Nimbus Sans", bold=False, **o)
        p.text(x-33, z, 5.6, "NORTHEAST", BLUE4, "Nimbus Sans", width=37, slant=.25, align=0, **o); p.text(x+6, z, 5.6, "DIRECT", RED, "Nimbus Sans", width=26, slant=.25, align=0, **o)
        p.text(x+18, z-5.6, 3.9, "Service", BLUE4, "Nimbus Sans", bold=False, **o)
    p.line([(x+4, z-3.6), (x+31, z-3.6)], RED, .5)


class Side:
    """One side of a car. u: position as you look at it. at(x) turns the model's x, from the restroom end, into u."""
    def __init__(s, car, k): s.car, s.k = car, k
    def at(s, x): return x if s.k < 0 else L - x
    def door(s, left): return s.car != "long" or left == (s.k < 0)      # is there a door at the left, or right, end of this view
    def span(s): return (B0 if s.door(True) else 3.5, L - B0 if s.door(False) else L - 3.5)
    def posts(s): return [((POST[0], POST[1]) if left else (L-POST[1], L-POST[0])) for left in (True, False) if s.door(left)]
    def windows(s): return sorted(s.at(x) for x in CAR_WINS[s.car])
    def rest(s, d): return s.at(d)                                        # d inches from the restroom end
    def far(s, d): return s.at(L - d)                                     # d inches from the other end


def stripes(phase, cafe=False):
    """From the top down: (color, height)."""
    H = Z1 - Z0
    if phase in (1, 2): v = [(WHITE, 1.9), (RED, 11.6), (WHITE, 1.2), (BLUE12, 0), (WHITE, 1.9)]
    elif phase == 3: v = [(RED, H/3), (WHITE, H/3), (BLUE3, 0)]
    elif phase in (4, 6): v = [(WHITE, .6), (RED, 1.45), (WHITE, 1.4), (RED, 1.45), (WHITE, 1.4), (BLUE4 if phase == 4 else BLUE6, 0)]
    elif phase == 5: v = [(NAVY5 if cafe else TEAL5, 0)]
    else: v = [(NAVY7, 0)]
    rest = H - sum(h for _, h in v)
    return [(c, h or rest) for c, h in v]


def sweep(z, bottom, top, bow):
    """Edge of a white stroke of Phase VII: from bottom to top, bowed sideways."""
    t = (z - Z0)/(Z1 - Z0); return bottom + (top - bottom)*t + bow*4*t*(1-t)


def band(p, sd, phase, num):
    """The painted band with all that is on it, over its whole length."""
    c = p.c; a, b = sd.span(); short = sd.car == "short"; cafe = sd.car == "cafe"
    def flat(u0, u1):
        z = Z1
        for col, h in stripes(phase, cafe): p.bar(u0, u1, z-h, z, col); z -= h
    def ends(left):                               # Phase I: which way is out, the end of the band by the door, and the arrow's room and scale
        e, f = (a, 1) if left else (b, -1); far = abs(sd.windows()[0 if left else -1] - f*(WIN_W/2+7) - e); return e, f, far, min(1, far/92)
    if phase == 1:                                # the band stops short, on a slant
        c.save(); (e0, _, r0, _), (e1, _, r1, _) = ends(True), ends(False); p.poly([(e0+r0+1, Z0), (e1-r1-1, Z0), (e1-r1, Z1), (e0+r0, Z1)]); c.clip(); flat(a, b); c.restore()
    else: flat(a, b)
    if phase >= 3:
        for u0, u1 in sd.posts(): flat(u0, u1)
    if phase == 1:                                # the arrow, points toward the door at each end
        for left in (True, False):
            e, f, far, n = ends(left); m = (Z0+Z1)/2; X = lambda d: e + f*(far - d)                                                   # d: from the end of the band toward the door
            H = (Z1-Z0)/2
            p.poly([(X(0), Z1), (X(5*n), Z1), (X(24*n), m), (X(5*n), Z0), (X(-1), Z0)]); p.fill(WHITE)
            p.poly([(X(6*n), m+H), (X(16*n), m+H), (X(33*n), m), (X(16*n), m-H), (X(6*n), m-H), (X(23*n), m)]); p.fill(RED)
            for s in (1, -1):                     # blue: an arm along the red one, and one half of the shaft
                p.poly([(X(18.5*n), m+s*H), (X(30*n), m+s*H), (X(39*n), m+s*7.4), (e, m+s*7.4), (e, m+s*.7), (X(35.5*n), m+s*.7)]); p.fill(BLUE12)
    if phase == 2:
        z = Z1 - 1.9 - 5.8
        wordmark(p, GAP if sd.k < 0 else L-GAP, z, 6.6, WHITE)
        for u in ((a+38, b-38) if short else (a+38, b-38)): p.text(u, z, 5.6, "Amcoach", WHITE, "Nimbus Sans", width=31)
    if phase == 3 and cafe:                       # 43306
        for u in (a+45, b-45): p.text(u, (Z0+Z1)/2+1, 6, "Dinette", INK, "Nimbus Sans", bold=False)
        wheelchair(p, sd.rest(B0+10), Z0+4.4, 2.6)
    elif phase == 3:
        z = (Z0+Z1)/2
        wordmark(p, GAP if sd.k < 0 else L-GAP, z, 7.4, INK, edge=(WHITE, .7))
        if short:
            for u in (a+34, b-34): p.text(u, z, 6, "Coach", INK, "Nimbus Sans", bold=False)
        else: p.text(sd.rest(80), z, 6, "Coach", INK, "Nimbus Sans", bold=False); p.text(sd.far(48), z, 5.6, f"{num}  Coach", INK, "Nimbus Sans", bold=False)
    if phase == 4 and cafe:                       # 43043 and 20038
        for u in (a+22, b-22): p.text(u, Z0+13.5, 6.4, "Cafe", WHITE, "Nimbus Sans", squeeze=.86)
        wheelchair(p, sd.rest(B0+5), Z0+4.6, 2.6)
    elif phase == 4:
        zb = Z0 + 11.3
        if short:
            wordmark(p, sd.rest(97), zb, 8, WHITE); p.text(sd.far(66), Z0+17, 4, "Coach", WHITE, "Nimbus Sans", bold=False)
        else: wordmark(p, sd.far(60), zb, 8, WHITE); p.text(sd.rest(62), Z0+17, 4, "Coach", WHITE, "Nimbus Sans", bold=False)
        for v in ((sd.rest(145), sd.far(97)) if not short else (sd.far(97),)): number(p, v, Z0+6, num, 4)
    if phase == 5 and cafe:                       # 28350: a leaf at each end, and a green one over the galley
        for f, X in ((1, sd.rest), (-1, sd.far)):
            c.save(); p.poly(smooth([(X(66), Z1), (X(57), Z1-1.2), (X(50), Z0+23), (X(48.5), Z0+17), (X(53), Z0+9), (X(72), Z0)]) + smooth([(X(255), Z0), (X(236), Z0+9), (X(210), Z0+20), (X(186), Z1)])); p.fill(CAFE5); c.restore()
            u = X(88); p.text(u, Z0+20.5, 4, "Café", WHITE, FRUTIGER, bold=False, squeeze=.86); number(p, u, Z0+12.5, num, 4); wheelchair(p, X(46), Z0+8, 2.4)
        X = sd.rest; p.poly(smooth([(X(368), Z1), (X(425), Z1-.6), (X(480), Z0+24), (X(535), Z0+14), (X(590), Z0)]) + smooth([(X(316), Z0), (X(335), Z0+14), (X(368), Z1)])); p.fill(LEAF5)
    elif phase == 5:
        def leaf(e, f, d):                        # dark shape with a round nose toward the door
            top = [(e+f*(24+d), Z1), (e+f*(17+d), Z0+24.5), (e+f*(16+d), Z0+21), (e+f*(19+d), Z0+16), (e+f*(62+d), Z0)]
            c.save()
            p.poly(smooth(top[:4]) + [top[4], (e+f*(150+d), Z0), *smooth([(e+f*(150+d), Z0), (e+f*(140+d), Z0+16), (e+f*(112+d), Z1)])])
            g = cairo.LinearGradient(0, -Z1, 0, -Z0); g.add_color_stop_rgb(0, *DEEP5); g.add_color_stop_rgb(1, .13, .47, .64); c.set_source(g); c.fill(); c.restore()
        leaf(a, 1, 0); leaf(b, -1, 0); leaf(L/2-70, 1, 0)
        for e, f in ((a, 1), (b, -1)):
            p.text(e+f*42, Z0+22.5, 4, "Coachclass", WHITE, FRUTIGER, squeeze=.86); wheelchair(p, e+f*8, Z0+8, 2.6)
        number(p, sd.rest(142), Z0+4.6, num, 3.6)
    if phase == 6 and cafe:                       # 43391, and 43351 for the letters at the doors
        zb = Z0 + 11.2
        for e, f, X in ((a, 1, sd.rest if sd.k < 0 else sd.far), (b, -1, sd.far if sd.k < 0 else sd.rest)):
            p.text(e+f*9.8, zb-.7, 3.7, "Cafe", WHITE, FRUTIGER, bold=False, squeeze=.84); wheelchair(p, e+f*8.6, zb-6.7, 2.4)
        travelmark(p, sd.rest(106), zb+1, 34); number(p, sd.rest(144.5), Z0+6, num); number(p, sd.far(99.5), Z0+6, num); northeast_regional(p, sd.at(479), Z0+11.6)
    elif phase == 6:
        zb = Z0 + 11.2
        travelmark(p, sd.rest(107) if short else sd.far(56), zb, 33)
        for e, f, d in ((a, 1, sd.door(True)), (b, -1, sd.door(False))):
            if not d: continue
            p.text(e+f*3, zb+1.2, 3.4, "Coachclass", WHITE, FRUTIGER, bold=False, squeeze=.84, align=0 if f > 0 else 1)
            wheelchair(p, e+f*6, zb-7.0, 2.4); p.circle(e+f*12, zb-7.0, 2.4); p.fill(WHITE)
        for v in ((sd.rest(145) if not short else sd.rest(76)), sd.far(97)): number(p, v, Z0+(6.4 if not short else 4.6), num)
    if phase == 7:
        zs = [Z0-.2 + (Z1-Z0+.4)*i/24 for i in range(25)]
        g = -1 if sd.k < 0 else 1; mid = GAP if sd.k < 0 else L - GAP - (13 if cafe else 0); END, WORD = (BLUE7, "Cafe") if cafe else (GREEN7, "Coach Class")
        def stroke(b0, t0, bow0, b1, t1, bow1): p.poly([(sweep(z, b0, t0, bow0), z) for z in zs] + [(sweep(z, b1, t1, bow1), z) for z in zs[::-1]]); p.fill(WHITE)
        p.poly([(sweep(z, mid-1, mid+49, -7), z) for z in zs] + [(b, Z1+.2), (b, Z0-.2)]); p.fill(BLUE7)
        stroke(mid-14, mid+44, -5, mid-1, mid+49, -7)                      # the sweep in the middle always leans to the right, on both sides of the car
        for left in (True, False):                                         # and one at each end
            door = sd.door(left); e, f = (0, 1) if left else (L, -1); B, T = (41.5, 92.5) if door else (3.5, 60)
            if door: p.poly([(sweep(z, e+f*(B+2), e+f*(T+2), f*1), z) for z in zs] + [(a if left else b, Z1+.2), (a if left else b, Z0-.2)]); p.fill(END)
            stroke(e+f*B, e+f*T, f*.5, e+f*(B+11), e+f*(T+5), f*3)
            if door:
                p.text(e+f*(B0+2.5), Z1-4.3, 3.1 if not cafe else 3.7, WORD, WHITE, FRUTIGER, bold=False, slant=.2, squeeze=.84, align=0 if left else 1)
                wheelchair(p, e+f*50, Z0+15, 5.4, back=NAVY7) if cafe or left == (sd.k < 0) else None
            else: p.text(e+f*8, Z1-6, 4, "Coach Class", WHITE, FRUTIGER, bold=False, slant=.2, squeeze=.84, align=0 if left else 1)
            number(p, e+f*(B+30), Z0+4.3, num)
        for (u0, u1), left in zip(sd.posts(), [x for x in (True, False) if sd.door(x)]): p.bar(u0, u1, Z0, Z1, END)
        travelmark(p, sd.rest(131 if sd.car == "long" else 111), Z0+11.4, 29)


def sill(p, sd, phase):
    """Stripe along the bottom of the side: reflective red, since 2000."""
    if phase < 5: return
    for u0, u1 in [sd.span(), *sd.posts()]:
        if phase == 7: p.bar(u0, u1, 46.2, 48.8, RED); p.bar(u0, u1, 48.8, 50.2, WHITE)
        else: p.bar(u0, u1, 46.6, 48.1, RED)


def cut_band(p, sd, phase, num, m=.4):
    """The band without the windows and, on the Amfleet II, the train name sign."""
    z0, z1 = WIN_Z[sd.car]; c = p.c; c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); p.rrect(L/2, (Z0+Z1)/2, L+20, Z1-Z0)
    for u in sd.windows(): p.rrect(u, (z0+z1)/2, WIN_W+2*m, z1-z0+2*m, 3.5+m)
    if sd.car == "long": p.rrect(sd.at(105.5), 95.9, 15.4, 5.8, 2.8)
    c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING); band(p, sd, phase, num); c.restore()


def art(c, car, phase, num, k, plate=True):
    """Everything on one side, for the pictures and the placing plan. k = 1 or -1 as in amfleet.scad."""
    sd = Side(car, k); p = Pen(c); cut_band(p, sd, phase, num); sill(p, sd, phase)
    if plate:
        board(p, sd.at(PLATE[0]), PLATE[1], num)
        if car == "cafe": food(p, sd.rest(BOARD[0]), BOARD[1]); food(p, sd.far(BOARD[0]), BOARD[1])


def food(p, u, z): p.text(u, z, 4.4, "FOOD SERVICE CAR", INK, "Nimbus Sans", width=45.5)
def board(p, u, z, num): p.text(u, z, 5.4, " ".join(str(num)), INK, "Nimbus Sans", width=27)


# ---- Sheets ----
def new_page(c, w, h): c.get_target().set_size(w*MM, h*MM)
def at(c, x, y, f):
    """f(pen) draws in prototype inches round (x, y) mm from the top left."""
    c.save(); c.translate(x*MM, y*MM); c.scale(IN, IN); f(Pen(c)); c.restore()
def say(c, x, y, txt, size=7, bold=False, col=(.35, .35, .38), align=0):
    c.select_font_face("Nimbus Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    c.move_to(x*MM - align*c.text_extents(txt).x_advance, y*MM); c.text_path(txt); c.set_source_rgb(*col); c.fill()
def ruler(c, x, y):
    c.set_source_rgb(0, 0, 0); c.set_line_width(.5)
    for i in range(101):
        c.move_to((x+i)*MM, y*MM); c.line_to((x+i)*MM, (y - (3.2 if i % 10 == 0 else 2.2 if i % 5 == 0 else 1.4))*MM)
    c.stroke(); c.move_to(x*MM, y*MM); c.line_to((x+100)*MM, y*MM); c.stroke()
    say(c, x, y+3, "0", 5.5); say(c, x+50, y+3, "50", 5.5, align=.5); say(c, x+100, y+3, "100 mm: must measure 100 mm", 5.5)


def pieces(sd, phase):
    """Each side is two pieces, cut between the two groups of windows; in Phases II and III, and on the cafe car, farther on, since there is a word."""
    a, b = sd.span(); j = sd.at(563 if sd.car == "cafe" else (WINS[4]+WINS[5])/2 if phase in (2, 3) else GAP); return [(a, j + 1.5), (j, b)]
SIDE = {-1: "left", 1: "right"}


def clip_piece(sd, phase, num, u0, u1, z0, z1, f):
    def go(p):
        c = p.c; c.translate(-u0, z1); c.rectangle(u0-.7, -z1-.7, u1-u0+1.4, z1-z0+1.4); c.set_source_rgb(.72, .72, .74); c.set_line_width(.5); c.stroke()       # cutting line, just outside
        c.rectangle(u0, -z1, u1-u0, z1-z0); c.clip(); f(p, sd)
    return go


def sheet(car, phase, num, path):
    s = cairo.PDFSurface(path, 279.4*MM, 215.9*MM); c = cairo.Context(s); name = f"AMFLEET {NAMES[car].upper()}  {num}    PHASE {ROMAN[phase]}"
    s.set_metadata(cairo.PDFMetadata.TITLE, f"Amfleet {NAMES[car]} {num}, Phase {ROMAN[phase]}: HO decals")
    head = f"{name}    HO 1:87.1    print at 100%"; H = (Z1-Z0)*25.4/SCALE; U = 25.4/SCALE
    # 1: clear film
    say(c, 12, 14, f"1  CLEAR FILM    {head}", 9, True, INK)
    say(c, 12, 24, "N  number boards: 2 per car, 6 spare"); [at(c, 18+i*14, 29, lambda p: board(p, 0, 0, num)) for i in range(8)]
    if phase == 3 and car != "cafe":
        say(c, 12, 40, "W  spare words, to go over your own painted stripes")
        for i in range(4): at(c, 20+i*16, 46, lambda p: wordmark(p, 0, 0, 7.4, INK)); at(c, 90+i*12, 46, lambda p: p.text(0, 0, 6, "Coach", INK, "Nimbus Sans", bold=False)); at(c, 142+i*12, 46, lambda p: p.text(0, 0, 5.6, str(num), INK, "Nimbus Sans", bold=False))
    if car == "cafe":
        say(c, 12, 40, "S  FOOD SERVICE CAR boards: 4 per car, 2 spare"); [at(c, 20+i*17, 45, lambda p: food(p, 0, 0)) for i in range(6)]
    ruler(c, 12, 66); c.show_page()
    # 2: white film
    say(c, 12, 14, f"2  WHITE FILM    {head}    cut inside the gray lines, and cut out the windows", 9, True, INK); y = 22
    letters = iter("ABCD"); key = {}
    for k in (-1, 1):
        sd = Side(car, k)
        for n, (u0, u1) in enumerate(pieces(sd, phase)):
            key[k, n] = next(letters); say(c, 12, y, f"{key[k, n]}  {SIDE[k]} side, {'left' if n == 0 else 'right'} half"); y += 1.6
            f = clip_piece(sd, phase, num, u0, u1, Z0, Z1, lambda p, sd: cut_band(p, sd, phase, num))
            at(c, 12, y, f); y += H + 5
    say(c, 12, y, "A spare for the longest pieces"); y += 1.6
    for k, n in ((-1, 0), (1, 1)) if phase in (2, 3) or car == "cafe" else ((-1, 1), (1, 0)):
        sd = Side(car, k); u0, u1 = pieces(sd, phase)[n]; at(c, 12, y, clip_piece(sd, phase, num, u0, u1, Z0, Z1, lambda p, sd: cut_band(p, sd, phase, num))); y += H + 3
    y += 3
    x2 = 176                                      # small things in the second column
    say(c, x2, 22, "E  posts at the outer edge of the doors" if phase >= 3 else "No pieces for the door posts in this scheme")
    if phase >= 3:
        i = 0
        for _ in range(2):                        # one set and one spare
            for k in (-1, 1):
                sd = Side(car, k)
                for u0, u1 in sd.posts(): at(c, x2+i*4, 23.6, clip_piece(sd, phase, num, u0, u1, Z0, Z1, lambda p, sd: band(p, sd, phase, num))); i += 1
    if phase == 4 and car == "short":
        say(c, x2, 40, "G  NortheastDirect, 1990s: 1 per side, over Amtrak; 2 spare")
        def ned(p): p.box(0, 0, 72, 21, BLUE4); northeast_direct(p, 0, 0)
        for i in range(4): at(c, x2+11+(i % 2)*24, 46+(i//2)*8, ned)
    if phase >= 6:
        say(c, x2, 40, "G  spare logos and numbers")
        for i in range(2): at(c, x2+6+i*13, 45, lambda p: (p.box(0, 0, 38, 17, BLUE6 if phase == 6 else (NAVY7 if car == "long" else BLUE7)), travelmark(p, 0, -.6, 33 if phase == 6 else 29)))
        for i in range(2): at(c, x2+31+i*8, 45, lambda p: (p.box(0, 0, 18, 7, BLUE6 if phase == 6 else (BLUE7, NAVY7)[i]), number(p, 0, 0, num)))
    if phase >= 5:
        z0, z1 = (46.2, 50.2) if phase == 7 else (46.6, 48.1); say(c, 12, y, "F  stripe along the sill: 2 halves per side, 1 spare, and pieces for the door posts"); y += 1.8
        for r in range(5):
            sd = Side(car, -1); u0, u1 = pieces(sd, phase)[1] if car == "long" else (B0, B0+470)
            at(c, 12, y, clip_piece(sd, phase, num, u0, u1, z0, z1, lambda p, sd: p.bar(0, 999, 46.2, 48.8, RED) or p.bar(0, 999, 48.8, 50.2, WHITE) if phase == 7 else p.bar(0, 999, 46.6, 48.1, RED))); y += (z1-z0)*U + 1.4
    ruler(c, 12, 208); c.show_page()
    # 3: placing plan
    say(c, 12, 14, f"3  WHERE THEY GO    {name}", 9, True, INK)
    say(c, 12, 19, "Left and right are as you sit in the car facing the restroom end: the end with the group of " + ("three" if car == "cafe" else "four") + " windows. A picture for placing, not for cutting.")
    for i, k in enumerate((-1, 1)):
        sd = Side(car, k); y0 = 74 + i*66; f = .95*U
        c.save(); c.translate(12*MM, y0*MM); c.scale(f*MM*.88, f*MM*.88); drawing(c, car, phase, num, k); c.restore()
        g = f*.88
        def tag(u, z, t, up):
            X, Y = 12 + u*g, y0 - z*g; Y1 = y0 - (166 if up else 5)*g
            c.set_source_rgb(.1, .25, .5); c.set_line_width(.6); c.move_to(X*MM, Y*MM); c.line_to(X*MM, Y1*MM); c.stroke()
            c.arc(X*MM, Y1*MM, 6, 0, 7); c.fill(); say(c, X, Y1+.9, t, 7, True, WHITE, .5)
        for n, (u0, u1) in enumerate(pieces(sd, phase)): tag((u0+u1)/2, Z1-1, key[k, n], True)
        tag(sd.at(PLATE[0]), PLATE[1], "N", False)
        if phase >= 5: tag(300, 47.5, "F", False)
        if car == "cafe": [tag(X(BOARD[0]), BOARD[1], "S", True) for X in (sd.rest, sd.far)]
        if phase >= 3:
            for u0, u1 in sd.posts(): tag((u0+u1)/2, 95, "E", True)
        say(c, 12, y0+6, f"{SIDE[k].capitalize()} side: restroom end at the {'left' if k < 0 else 'right'}", 7.5, True, INK)
    c.show_page()
    # 4: paint
    paint_page(c, car, phase, num, name); s.finish()


def drawing(c, car, phase, num, k):
    """The side of a car in plain colors, with its decals."""
    sd = Side(car, k); p = Pen(c); z0, z1 = WIN_Z[car]
    p.bar(0, L, SILL, 146, SILVER); p.box(L/2, 148, L-14, 7, SILVER, 3)
    for z in [53.5+2.87*i for i in range(9)] + [115.6+2.9*i for i in range(10)]: p.line([(B0+2, z), (L-(4 if car == "long" else B0+2), z)] if k < 0 or car != "long" else [(4, z), (L-B0-2, z)], (.68, .69, .71), .5)
    p.box(sd.at(PLATE[0]), PLATE[1], 33, 8, SILVER, .5)
    for x in (139, 853):
        for d in (-51, 51): p.circle(x+d, 18, 18); p.fill((.45, .45, .46))
    for left in (True, False):
        if sd.door(left):
            u = DOOR_X if left else L-DOOR_X
            p.poly([(u-DOOR_X, SILL), (u-DOOR_X, 30), (u+DOOR_X, 30), (u+DOOR_X+(20 if left else 0), SILL)]); p.fill(SILVER)
            p.rrect(u, (FLOOR+DOOR_T)/2, DOOR_W, DOOR_T-FLOOR, 5); p.stroke((.4, .4, .42), .9)
            p.box(u, *((108.2, 17, 28.5) if car == "long" else (94.4, 19.4, 19.5)), GLASS, 4)
    for u in sd.windows(): p.box(u, (z0+z1)/2, WIN_W, z1-z0, (.70, .71, .72), 3.5); [p.box(u+d*16.5, (z0+z1)/2, 30, z1-z0-2.6, GLASS, 2) for d in (-1, 1)]
    if car == "long": p.box(sd.at(105.5), 95.9, 15, 5.4, GLASS, 2.6)
    else: [p.box(u, 118.7, 15, 5.7, GLASS, 2.6) for u in (60.6, L-60.6)]
    if car == "cafe": [p.box(u, BOARD[1], 49, 7, SILVER, .3) for u in (BOARD[0], L-BOARD[0])]
    p.rrect(L/2, (SILL+151.5)/2, L, 151.5-SILL, 5); p.stroke((.4, .4, .42), 1); art(c, car, phase, num, k)


SOURCES = {
    1: ["Stripes from photos of cars without the arrow (21020); the arrow from an Amtrak postcard of about 1975, which is a painting: its size and place are a guess.",
        "Amtrak's guide says cars had the arrow at one or both ends. For one end only, use the pieces of the Phase II sheet at the other."],
    2: ["21020 at Chicago (Passenger Train Journal), and trains at Ann Arbor in June 1976 and Bowie in 1980. Words placed to about 5 in."],
    3: ["Amfleet I 21267 in 2002 (trainweb.org) and Amfleet II lounge 28013 (Passenger Train Journal). All Amfleet IIs came from Budd in this scheme.",
        "The coach lettering of the Amfleet II follows the lounge: no photo of a coach was close enough to read."],
    4: ["Cars at Harrisburg in 2002, 21160 in 2003, and the NortheastDirect car at Wilmington in the 1990s. In 2003 21160 had only the word Coach.",
        "The NortheastDirect lettering is drawn by eye."],
    5: ["82009 in 2000 and 82513 in 2002 (trainweb.org). Only Amfleet Is wore it. Business class cars had a darker blue; this is the coach.",
        "The shape at each end is from the photos. The one in the middle is a guess."],
    6: ["25067 in 2025, 25043, 25085, and 25100. The pieces and lettering of 25067 were measured in the photo, to about 2 in.",
        "For the Amfleet I, a photo of a model of 82500 shows what goes where: no photo of a real one was measured."],
    7: ["82611 (Amfleet I) and 25003 (Amfleet II), both measured in photos of 2025, to about 2 in. One side of each: the other is taken to match.",
        "Business class cars have light blue ends instead of green. The words Amfleet I on the sill stripe are left out: too small to print."]}
CAFE_SOURCES = {
    3: ["43306 at Schenectady in 2003 (trainweb.org), seen from the restroom end: the word Dinette, and no Amtrak on that side.", "The other side and the other end are taken to match."],
    4: ["43043 at Springfield, Massachusetts, and 20038 at Rensselaer, both in 2002 (trainweb.org): only the word Cafe, at each end."],
    5: ["28350 at Springfield in 2002 (trainweb.org), the right side, seen from the restroom end. Drawn by eye from a small photo.", "The left side and the leaf at the far end are a guess."],
    6: ["43391 at Metropark in 2013, the left side, measured in the photo to about 2 in; 43351 and 43379 for the letters.", "Not every cafe car says Northeast Regional: paint over it, or use the spare logo."],
    7: ["43377 in 2025 and 43384 in 2026, the right side of both, measured on 43377 to about 2 in. The left side is taken to match."]}


def paint_page(c, car, phase, num, name):
    y = 14; say(c, 12, y, f"4  PAINT AND ORDER OF WORK    {name}, {YEARS[phase]}", 9, True, INK); y += 9
    say(c, 12, y, "Paint before the decals", 8, True, INK); y += 5
    for col, what, note in [(SILVER, "Whole shell, and the step wells on the chassis", "stainless steel: fine silver, with a gloss coat for the decals"), ((.55, .55, .54), "End walls", "gray, a little darker than the sides; marker lights red"),
                            ((.13, .13, .14), "Diaphragm frame, window frames", "black rubber; the frames around the side windows can stay bare metal"), ((.25, .26, .27), "Chassis and trucks", "dark gray; tread of the wheels steel"),
                            ((.36, .26, .19) if car == "cafe" else (.27, .31, .42), "Seats", "booths and tables; the 2009 photos show brown and black stripes and white tables" if car == "cafe" else "dark blue or gray leather now; brown, orange, and red cloth when new. Carpet dark blue" if phase > 3 else "brown, orange, and red cloth when new; walls beige")]:
        c.set_source_rgb(*col); c.rectangle(12*MM, (y-3)*MM, 5*MM, 4*MM); c.fill_preserve(); c.set_source_rgb(.2, .2, .2); c.set_line_width(.4); c.stroke()
        say(c, 20, y, what, 7.5, True, INK); say(c, 105, y, note, 7); y += 6
    def block(title, lines):
        nonlocal y; y += 3; say(c, 12, y, title, 8, True, INK); y += 5
        for l in lines: say(c, 12, y, l, 7, col=INK); y += 4.4
    block("Printing", ["Print page 1 on clear and page 2 on white waterslide film, at 100% (\"actual size\"). The ruler on each page must measure 100 mm.", "Try both on plain paper first and hold the pieces against the shell.",
                       "Inkjet: two or three coats of clear acrylic over the dry print, or the ink will run in the water. Laser: one light coat helps.", "Printers cannot print white: the white here is the film."])
    block("Putting them on", ["1. Cut out the band pieces just inside the gray lines, then the windows, with a new blade. The band fits between the two raised moldings.",
                              "2. A to D: start at the door. The two halves of a side overlap by half a millimeter " + ("on the blank wall, beside a window." if car == "cafe" else "between two windows."),
                              "3. Setting solution makes the film lie down over the raised window frames. Slit it at the corners if it does not settle.",
                              *(["4. E on the narrow posts between the doors and the end of the car."] if phase >= 3 else []),
                              *(["5. F below the last rib, just above the edge of the sill. Trim to length; the leftover ends are for the door posts."] if phase >= 5 else []),
                              ("N on the raised number boards, S on the boards by the doors. " if car == "cafe" else "N on the raised number boards. ") + "On the real car the digits are cast. Finish with satin clear."])
    block("What is copied from what", (CAFE_SOURCES if car == "cafe" else SOURCES)[phase] + ["Amtrak's name and logos are trademarks of the National Railroad Passenger Corporation. These are for your own models."])
    c.show_page()


def main():
    a = sys.argv[1:]; todo = SHEETS
    if a:
        car, phase = a[0], int(a[1]) if len(a) > 1 and a[1].isdigit() else 0
        if (car, phase) not in SHEETS: sys.exit(__doc__ + "\nSheets: " + ", ".join(f"{c} {p}" for c, p in SHEETS))
        todo = {(car, phase): int(a[2]) if len(a) > 2 else SHEETS[car, phase]}
    for (car, phase), num in todo.items():
        path = os.path.join(HERE, f"Amfleet_{NAMES[car].replace(' ', '_')}_phase_{ROMAN[phase]}_{num}.pdf"); sheet(car, phase, num, path); print(os.path.relpath(path))


if __name__ == "__main__":
    main()
