#!/usr/bin/env python3
"""Draws the README's pictures from the STLs, with paint and decals in place.

    python3 docs/pictures.py [--draft] [--gpu] [picture ...]      # needs pycairo, OpenSCAD and Blender 4.2 or later

Pictures: train, end, cafe, snackbar, liveries, exploded, interior, cutaway, truck, family, and of the Metroliner: metroliner, metroliner_rebuilt, metroliner_noses,
metroliner_liveries, metroliner_truck, metroliner_interior (default: all). Writes docs/<picture>.jpg. Renders on the CPU unless told otherwise.
family also needs two other projects: the LIRR M3, https://github.com/jsoltren/lirr_mnr_m3, in ../lirr_m3 or in the folder $M3, and
the NYC Subway R46, https://github.com/jsoltren/nyc_subway_r46, in ../r46 or in the folder $R46.
--draft: half size and quick, into the folder $DRAFTS or the current one.
The script runs twice: under Python it draws the paint and decals as textures, then Blender runs it again to render. After the M3's docs/pictures.py.
"""
import math, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PICTURES = ("train", "end", "cafe", "snackbar", "liveries", "exploded", "interior", "cutaway", "truck", "family",
            "metroliner", "metroliner_rebuilt", "metroliner_noses", "metroliner_liveries", "metroliner_truck", "metroliner_interior")
M3 = os.path.abspath(os.environ.get("M3", os.path.join(ROOT, "..", "lirr_m3")))
R46 = os.path.abspath(os.environ.get("R46", os.path.join(ROOT, "..", "r46")))
K = 9                                            # texture pixels per prototype inch
SCALE, L, DIA = 87.1, 992, 10
def s(v): return v * 25.4 / SCALE
Z0, Z1 = 28, 156                                 # texture window: heights
LIVERIES = [("short", 1), ("short", 2), ("short", 3), ("short", 4), ("short", 5), ("short", 6), ("short", 7), ("long", 3), ("long", 4), ("long", 6), ("long", 7),
            ("cafe", 3), ("cafe", 4), ("cafe", 5), ("cafe", 6), ("cafe", 7)]

METRO = ("prr", "pc", "arrow", "amtrak1", "amtrak2")                   # sets of decals/metroliner.py; the last is for the rebuilt cars
NOSE = 951.5                                     # x_shell in metroliner.scad: the painted nose begins here

# ================= Under Python: textures, and the parts that have no STL of their own =================
def scad(tmp, name, include, what, *more):
    f = os.path.join(tmp, name + ".scad"); open(f, "w").write(f'include <{include}>\npart="none";\n{what}\n')
    return subprocess.Popen(["openscad", "-q", "-o", f[:-4] + "stl", *more, f])

def metro_textures(tmp):
    """Sides of both cars of every pair, and their noses with the black frames, joints, and lights."""
    import cairo, metroliner as T
    from decals import Pen
    def canvas(w):
        im = cairo.ImageSurface(cairo.FORMAT_ARGB32, w*K, (Z1-Z0)*K); c = cairo.Context(im); o = cairo.FontOptions(); o.set_hint_style(cairo.HINT_STYLE_NONE); o.set_hint_metrics(cairo.HINT_METRICS_OFF); c.set_font_options(o)
        c.scale(K, K); c.translate(0, Z1); return im, c
    for which in METRO:
        for i, num in enumerate(T.SETS[which][2:]):
            for k in (-1, 1): im, c = canvas(L); T.art(c, which, num, k); im.write_to_png(os.path.join(tmp, f"metro_{which}{i}{k:+d}.png"))
            im, c = canvas(140); c.translate(70, 0); T.nose_art(c, which, num); p = Pen(c); black = (.03, .03, .035)
            for y in (-26, 0, 26): p.bar(y-.7, y+.7, 51, 134, black)
            p.bar(-26, 26, 133.3, 134.7, black); p.bar(-43, 43, 42, 50.3, black); p.box(0, 144.9, 46, 10.5, (.16, .16, .17), 2.5)
            for y, w in ((-42.75, 24.5), (-12.75, 15.5)): p.box(y, 100.5, w+3.6, 23.6, black, 5)
            for y in (-12.5, 0, 12.5): p.circle(y, 145, 2.9); p.fill((1, .97, .82))
            for y in (-45, 45): p.circle(y, 132, 4.6); p.fill((.6, .6, .6)); p.circle(y, 132, 2.6); p.fill((.55, .02, .02))
            im.write_to_png(os.path.join(tmp, f"metro_{which}{i}_nose.png"))

def prepare(tmp, family):
    sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(ROOT, "decals"))
    import cairo, decals as D
    for car, phase in LIVERIES:
        for k in (-1, 1):
            im = cairo.ImageSurface(cairo.FORMAT_ARGB32, L*K, (Z1-Z0)*K); c = cairo.Context(im)
            o = cairo.FontOptions(); o.set_hint_style(cairo.HINT_STYLE_NONE); o.set_hint_metrics(cairo.HINT_METRICS_OFF); c.set_font_options(o)
            c.scale(K, K); c.translate(0, Z1); D.art(c, car, phase, D.SHEETS[car, phase], k); im.write_to_png(os.path.join(tmp, f"side_{car}{phase}{k:+d}.png"))
    src = os.path.join(ROOT, "amfleet.scad"); jobs = []
    glass = "difference() { body(-.9); body(-1.05); translate([-20,-50,0]) cube([400,100,s(82)]); translate([-20,-50,s(126)]) cube([400,100,50]); for (x=[-20,s(Lb)-2]) translate([x,-50,0]) cube([22,100,99]); }"
    loose = lambda k, what: f"translate([0,{k}*7.2,0]) rotate([{-90*k},0,0]) {{ {what} }}"
    jobs += [scad(tmp, "wheelset", src, "wheelset();"), scad(tmp, "glass", src, glass), scad(tmp, "rod", src, "rotate([90,0,0]) translate([0,0,-wheel_gap/2]) hollow_axle();"),
             scad(tmp, "disks", src, "".join(loose(k, "translate([0,0,4]) hollow_wheel();") for k in (-1, 1))),
             scad(tmp, "screws", src, "".join(loose(k, "translate([0,0,10]) difference() { union() { cylinder(d=2, h=6); translate([0,0,5.99]) cylinder(d1=5, d2=4.2, h=1.7); }"
                  " for (a=[0,90]) rotate(a) translate([-1.3,-.3,6.9]) cube([2.6,.6,2]); }") for k in (-1, 1)))]
    hole = "translate([22,-30,s(80)]) cube([213,29,60]);"                        # for the look inside: the near wall is taken away over most of its length
    jobs += [scad(tmp, "glass_cut", src, f"difference() {{ {glass} {hole} }}"),
             scad(tmp, "shell_cut_short", src, f"translate([0,0,-s(z_sill)]) diag() difference() {{ shell(); {hole} }}"),
             scad(tmp, "shell_cut_cafe", src, f"cafe=true;\ntranslate([0,0,-s(z_sill)]) diag() difference() {{ shell(); {hole} }}")]
    metro_textures(tmp); msrc = os.path.join(ROOT, "metroliner.scad")
    jobs += [scad(tmp, "metro_glass", msrc, "difference() { body(-.9); body(-1.05); translate([-20,-50,0]) cube([400,100,s(80)]); translate([-20,-50,s(126)]) cube([400,100,50]); translate([-20,-50,0]) cube([22,100,99]); }"),
             scad(tmp, "metro_deck", msrc, "translate([0,0,s(z_pad)]) pan_deck();"), scad(tmp, "metro_frame", msrc, "translate([0,0,s(z_ins)]) pan_frame();")]
    if family:                                    # the other projects' own scripts draw their decals; they run apart from this one because each has a decals.py
        for name, home, args in (("m3", M3, "sys.argv[2]"), ("r46", R46, "sys.argv[2], []")):
            f = os.path.join(tmp, name); os.mkdir(f)
            jobs.append(subprocess.Popen([sys.executable, "-B", "-c", f"import sys; sys.path.insert(0, sys.argv[1]); import pictures; pictures.prepare({args})", os.path.join(home, "docs"), f]))
        f = os.path.join(tmp, "r46", "truck.scad"); open(f, "w").write(f'include <{R46}/r46.scad>\npart="none";\ntruck();\n')      # the right way up
        jobs.append(subprocess.Popen(["openscad", "-q", "-o", f[:-4] + "stl", f]))
    if any([j.wait() for j in jobs]): sys.exit("OpenSCAD or one of the other projects' scripts failed")

def main():
    a = sys.argv[1:]; names = [x for x in a if not x.startswith("--")] or list(PICTURES)
    if set(names) - set(PICTURES) or {x for x in a if x.startswith("--")} - {"--draft", "--gpu"}: sys.exit(__doc__)
    if "family" in names and not all(os.path.exists(os.path.join(x, "docs", "pictures.py")) for x in (M3, R46)):
        if len(names) < len(PICTURES): sys.exit("family needs the M3 and R46 projects in ../lirr_m3 and ../r46, or their folders in $M3 and $R46")
        names.remove("family"); print("Leaving out family: it needs the M3 and R46 projects, see --help")
    with tempfile.TemporaryDirectory() as tmp:
        prepare(tmp, "family" in names)
        # the pictures do not depend on each other: a few at a time, sharing three quarters of the processors
        cores = max(1, (os.cpu_count() or 4)*3//4); lanes = 1 if "--gpu" in a else min(len(names), 3); jobs = []
        for i in range(lanes):
            threads = [] if "--gpu" in a else ["-t", str(max(1, cores//lanes))]
            jobs.append(subprocess.Popen(["blender", "-b", "--factory-startup", *threads, "--python-exit-code", "1", "-P", os.path.abspath(__file__), "--",
                                          tmp, "draft" if "--draft" in a else "final", "gpu" if "--gpu" in a else "cpu", *names[i::lanes]]))
        if any([j.wait() for j in jobs]): sys.exit("Blender failed")

# ================= Under Blender: scenes =================
def render(tmp, draft, cpu, names):
    import bpy, json
    import numpy as np
    from mathutils import Vector
    U = .1                                       # Blender units per mm

    def linear(rgb): return [v/12.92 if v <= .04045 else ((v + .055)/1.055)**2.4 for v in rgb]
    def material(name, rgb, rough=.45, metal=0.):
        m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
        return m
    def painted(name, rgb, png, metal, rough=.38):
        """Bare surface with the paint and decals of the picture png over it."""
        m = material(name, rgb, rough, metal); t = m.node_tree; b = t.nodes["Principled BSDF"]
        uv = t.nodes.new("ShaderNodeUVMap"); uv.uv_map = "art"
        im = t.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(tmp, png + ".png"), check_existing=True); im.extension = "CLIP"; t.links.new(uv.outputs[0], im.inputs[0])
        mix = t.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.inputs[6].default_value = (*rgb, 1)
        t.links.new(im.outputs["Alpha"], mix.inputs[0]); t.links.new(im.outputs["Color"], mix.inputs[7]); t.links.new(mix.outputs[2], b.inputs["Base Color"])
        sh = t.nodes.new("ShaderNodeMix"); sh.inputs[2].default_value = metal; sh.inputs[3].default_value = 0
        t.links.new(im.outputs["Alpha"], sh.inputs[0]); t.links.new(sh.outputs[0], b.inputs["Metallic"]); return m
    def glazing(name):
        """Tinted clear sheet, thin enough not to bend the light."""
        m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; new = t.nodes.new
        clear = new("ShaderNodeBsdfTransparent"); clear.inputs[0].default_value = (.50, .54, .57, 1)
        gloss = new("ShaderNodeBsdfGlossy"); gloss.inputs["Roughness"].default_value = .04
        fr = new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.35; mix = new("ShaderNodeMixShader")
        t.links.new(fr.outputs[0], mix.inputs[0]); t.links.new(clear.outputs[0], mix.inputs[1]); t.links.new(gloss.outputs[0], mix.inputs[2])
        t.links.new(mix.outputs[0], t.nodes["Material Output"].inputs["Surface"]); return m

    def load(path):
        bpy.ops.object.select_all(action="DESELECT"); bpy.ops.wm.stl_import(filepath=path)
        o = bpy.context.selected_objects[0]; v = np.empty(3*len(o.data.vertices)); o.data.vertices.foreach_get("co", v); return o, v.reshape(-1, 3)
    def store(o, v, at=(0, 0, 0), turned=False):
        """at: where the car's origin goes, in mm. turned: with the restroom end the other way."""
        if turned: v = v*(-1, -1, 1)
        o.data.vertices.foreach_set("co", (v + np.array(at)).ravel()); o.data.update(); o.scale = (U,)*3
    def straight(v, long=L):                     # the long parts lie at 45 degrees on the bed: turn them back
        r = math.sqrt(.5); return np.stack([r*(v[:, 0]-v[:, 1]) + s(long)/2, r*(v[:, 0]+v[:, 1]), v[:, 2]], 1)
    BARE = linear((.68, .69, .71)); STAINLESS = material("stainless", BARE, .38, .45)
    ENDS, RUBBER, LAMP = material("end wall", linear((.52, .52, .51)), .5, .2), material("rubber", (.018, .018, .02), .6), material("lamp", (.45, .01, .01), .25)
    GREY, DARK, STEEL = material("chassis", (.045, .047, .052), .55), material("truck", (.06, .06, .065), .5), material("wheel", (.45, .43, .41), .35, .8)
    SEAT, WALLS, CARPET = material("seats", linear((.24, .29, .40)), .55), material("walls", linear((.78, .77, .73)), .6), material("carpet", linear((.15, .18, .27)), .8)
    WOOD, BARS, BOOTH = material("wood", linear((.45, .22, .10)), .4), material("steel", linear((.60, .61, .62)), .35, .5), material("booth", linear((.40, .27, .18)), .6)
    GLASS = glazing("glass")
    STL = os.path.join(ROOT, "stl")
    def stl(name): return os.path.join(STL, name + ".stl")
    def paint(o, mats, index): o.data.materials.clear(); [o.data.materials.append(m) for m in mats]; o.data.polygons.foreach_set("material_index", index.astype(np.int32))
    def part(path, mat, fix=lambda v: v, **where):
        o, v = load(path); store(o, fix(v), **where); paint(o, [mat], np.zeros(len(o.data.polygons))); return o
    def faces(o, v):                             # corners, unit normals and middles of the triangles, in prototype inches
        me = o.data; idx = np.empty(3*len(me.polygons), int); me.loops.foreach_get("vertex_index", idx); p = (v[idx]/s(1)).reshape(-1, 3, 3)
        n = np.cross(p[:, 1]-p[:, 0], p[:, 2]-p[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]; return p, n, p.mean(1)

    def shell(car, phase, cut=False, **where):         # cut: an Amfleet I with a wall taken away
        o, v = load(os.path.join(tmp, f"shell_cut_{car}.stl") if cut else stl(f"shell_{car}")); v = straight(v); v[:, 2] += s(43); p, n, m = faces(o, v); tag = f"{car}{phase}"
        far = m[:, 1] > 0; uv = np.stack([np.where(far[:, None], L-p[..., 0], p[..., 0])/L, (p[..., 2]-Z0)/(Z1-Z0)], 2)
        out = (n[:, 1]*m[:, 1] > 0) & (np.abs(n[:, 1]) > .3) & (np.abs(m[:, 1]) > 51) & (m[:, 2] < 122); uv[~out] = -5
        e = np.minimum(m[:, 0], L-m[:, 0]); ix = far.astype(int)      # end walls, diaphragm frames, marker lights
        ix[(e < 4) & (np.abs(n[:, 0]) > .3) & (np.abs(m[:, 1]) > 30.2)] = 2; ix[(e < -.3) & (np.abs(m[:, 1]) < 26) & (m[:, 2] < 137.5)] = 3
        ix[(e < 4) & (np.hypot(np.abs(m[:, 1])-43, m[:, 2]-116) < 3.4)] = 4
        paint(o, [painted(f"side{tag}{k}", BARE, f"side_{tag}{k:+d}", .45) for k in (-1, 1)] + [ENDS, RUBBER, LAMP], ix)
        o.data.uv_layers.new(name="art").data.foreach_set("uv", uv.ravel()); store(o, v, **where)
        part(os.path.join(tmp, "glass_cut.stl" if cut else "glass.stl"), GLASS, **where)
    def under(car, **where):                     # the chassis is printed turned over
        o, v = load(stl(f"chassis_{car}")); v = straight(v)*(1, -1, -1) + (0, 0, s(51.5)); p, n, m = faces(o, v); e = np.minimum(m[:, 0], L-m[:, 0])
        side = (e < 73) & (np.abs(m[:, 1]) > 49.4) & (m[:, 2] > 28.8) & (m[:, 2] < 43); paint(o, [GREY, STAINLESS], side); store(o, v, **where)
    def truck(t=0, **where):
        part(stl("truck"), DARK, lambda v: v*(1, -1, -1) + (s(t), 0, 9.6), **where)
        for k in (-1, 1): part(os.path.join(tmp, "wheelset.stl"), STEEL, lambda v: v + (s(t + k*51), 0, 5.25), **where)
    def trucks(**where): truck(139, **where); truck(853, **where)
    HALF = {}
    for car in ("short", "long", "cafe"): o, v = load(stl(f"interior_{car}_front")); HALF[car] = v[:, 0].max(); bpy.data.objects.remove(o)
    def inside(car, apart=0, **where):               # apart: gap between the halves
        for name, dx in (("front", -apart/2), ("rear", HALF[car] + apart/2)):
            o, v = load(stl(f"interior_{car}_{name}")); v = v + (dx, 0, s(51.5)); p, n, m = faces(o, v); x = m[:, 0] - (dx/s(1) if name == "rear" else -apart/2/s(1)) + (HALF[car]/s(1) if name == "rear" else 0)
            first, last = {"short": (104, 912), "long": (177, 903), "cafe": (149, 888)}[car]; ix = np.where((x > first-.5) & (x < last), 0, 1)
            if car == "cafe":                    # the snack bar, and white tables
                bar = (x > 385.8) & (x < 572.2); ix[bar] = np.where((m[:, 1] > 30)[bar], 4, 1); w = np.array((188, 268, 348, 610, 690, 770, 850)); ix[~bar & (np.abs(x[:, None]-w).min(1) < 13.2)] = 1
                ix[bar & (m[:, 1] < 17) & (m[:, 1] > -13) & (m[:, 2] < 51.5+41) & (np.abs(n[:, 2]) < .5)] = 3; ix = np.where((ix == 0), 5, ix)
            ix[(m[:, 2] < 54.1) & (n[:, 2] > .9)] = 2; paint(o, [SEAT, WALLS, CARPET, WOOD, BARS, BOOTH], ix); store(o, v, **where)
    def car(car, phase, cut=False, **where): shell(car, phase, cut, **where); under(car, **where); trucks(**where); inside(car, **where)

    # ---- Metroliner ----
    PALE, BLACK, BLUE = linear((.88, .88, .86)), material("black", (.02, .02, .022), .5), material("pilot blue", linear((.13, .28, .56)), .45)
    LIGHT, PILOT, ORANGE_SEAT = material("light grey", PALE, .4), material("pilot grey", linear((.55, .60, .66)), .45), material("orange seats", linear((.66, .22, .12)), .6)
    def metro_kind(which): return "metroliner_rebuilt" if which == "amtrak2" else "metroliner"
    def metro_shell(which, i, **where):
        o, v = load(stl("shell_" + metro_kind(which))); v = straight(v); v[:, 2] += s(43); p, n, m = faces(o, v); tag = f"metro_{which}{i}"
        far = m[:, 1] > 0; z = (p[..., 2]-Z0)/(Z1-Z0); uv = np.stack([np.where(far[:, None], L-p[..., 0], p[..., 0])/L, z], 2)
        out = (n[:, 1]*m[:, 1] > 0) & (np.abs(n[:, 1]) > .3) & (np.abs(m[:, 1]) > 51) & (m[:, 2] < 122); uv[~out] = -5
        ahead = m[:, 0] > NOSE; ix = far.astype(int); ix[ahead] += 2; front = ahead & (m[:, 0] > 962) & (n[:, 0] > .45) & (n[:, 0] > np.abs(n[:, 1])); ix[front] = 4
        uv[front] = np.stack([(p[..., 1]+70)/140, z], 2)[front]
        ix[(m[:, 0] < 4) & (n[:, 0] < -.3) & (np.abs(m[:, 1]) > 30.2)] = 5; ix[(m[:, 0] < -.3) & (np.abs(m[:, 1]) < 26) & (m[:, 2] < 137.5)] = 6
        paint(o, [painted(f"{tag}{k}", BARE, f"{tag}{k:+d}", .45) for k in (-1, 1)] + [painted(f"{tag}{k} nose", PALE, f"{tag}{k:+d}", 0) for k in (-1, 1)] + [painted(f"{tag} face", PALE, f"{tag}_nose", 0), ENDS, RUBBER], ix)
        o.data.uv_layers.new(name="art").data.foreach_set("uv", uv.ravel()); store(o, v, **where); part(os.path.join(tmp, "metro_glass.stl"), GLASS, **where)
        part(os.path.join(tmp, "metro_deck.stl"), DARK, **where); part(os.path.join(tmp, "metro_frame.stl"), GREY, **where)
    def metro_under(which, **where):
        o, v = load(stl("chassis_" + metro_kind(which))); v = straight(v)*(1, -1, -1) + (0, 0, s(51.5)); p, n, m = faces(o, v); x, y = m[:, 0], np.abs(m[:, 1])
        side = (y > 49.4) & (m[:, 2] > 28.8) & (m[:, 2] < 43); ix = np.zeros(len(x), int); ix[side & (x < 73)] = 1; ix[side & (x > 911)] = 2; ix[(x > 971) & (m[:, 2] < 41.5)] = 3
        lamp = (x > 980.5) & (m[:, 2] > 32) & (m[:, 2] < 40); ix[lamp & (y > 41.5)] = 4; ix[lamp & (y > 34) & (y <= 41.5)] = 5
        paint(o, [GREY, STAINLESS, LIGHT, BLUE if which == "amtrak2" else PILOT, material("lens", (.85, .82, .7), .2), LAMP], ix); store(o, v, **where)
    def metro_truck(t=0, **where):
        part(stl("truck_metroliner"), DARK, lambda v: v*(1, -1, -1) + (s(t), 0, 9.6), **where)
        for k in (-1, 1): part(os.path.join(tmp, "wheelset.stl"), STEEL, lambda v: v + (s(t + k*51), 0, 5.25), **where)
    def metro_inside(kind, **where):
        o, v = load(stl(f"interior_{kind}_front")); half = v[:, 0].max(); bpy.data.objects.remove(o)
        for name, dx in (("front", 0), ("rear", half)):
            o, v = load(stl(f"interior_{kind}_{name}")); v = v + (dx, 0, s(51.5)); p, n, m = faces(o, v); x = m[:, 0]
            ix = np.where((x > 103.5) & (x < 878), 0, 1); ix[(m[:, 2] < 54.1) & (n[:, 2] > .9)] = 2; paint(o, [ORANGE_SEAT, WALLS, CARPET], ix); store(o, v, **where)
    def metro(which, i, **where):
        metro_shell(which, i, **where); metro_under(which, **where); metro_inside(metro_kind(which), **where); metro_truck(139, **where); metro_truck(853, **where)
    def metro_pair(which): metro(which, 0, turned=True); metro(which, 1, at=(s(32) + 1, 0, 0))      # blind end to blind end, 0 between them

    def commuter(num, **where):
        """An M3 as in 2001, after shell(), under(), trucks() and inside() in the M3's docs/pictures.py."""
        LM, HS, z0, z1, t = 1002, 95, 30, 160, os.path.join(tmp, "m3"); shape = json.load(open(os.path.join(t, "shape.json")))
        BACK, OUT = np.array(shape["plan"]).T; ROUND = np.array(shape["plan_s"]); STLM = os.path.join(M3, "stl"); odd = "odd_lav" if num % 2 else "even"
        def halfw(z): return np.interp(z, shape["z"], shape["halfw"])
        o, v = load(os.path.join(STLM, "shell.stl")); v = straight(v, LM); v[:, 2] += s(40); p, n, m = faces(o, v); cab = m[:, 0] < 20.2; far = m[:, 1] > 0
        uv = np.stack([np.where(far[:, None], LM-p[..., 0], p[..., 0])/LM, (p[..., 2]-z0)/(z1-z0)], 2)
        uv[~((n[:, 1]*m[:, 1] > 0) & (np.abs(n[:, 1]) > .5) & (np.abs(m[:, 1]) > halfw(m[:, 2]) - 3.5))] = -5
        w = halfw(p[..., 2])/63; x, y = p[..., 0]/w, np.abs(p[..., 1])/w; flat = (np.abs(m[:, 1])/halfw(m[:, 2])*63 < 59)[:, None]
        way = w*np.where(flat, np.interp(y, OUT, ROUND), np.interp(x, BACK, ROUND) + np.maximum(x - BACK[-1], 0))
        front = np.stack([(HS - np.sign(p[..., 1])*way)/(2*HS), (p[..., 2]-z0)/(z1-z0)], 2); front[(n[:, 0]*(m[:, 0]-40) + n[:, 1]*m[:, 1] <= 0) | (np.abs(n[:, 2]) > .8)] = -5; uv[cab] = front[cab]
        paint(o, [painted(f"m3 {num}{k}", BARE, f"m3/side_lirr01{num}{k:+d}", .45) for k in (-1, 1)] + [painted(f"m3 front {num}", linear((.70, .71, .72)), f"m3/front_lirr01{num}", .1)], np.where(cab, 2, far))
        o.data.uv_layers.new(name="art").data.foreach_set("uv", uv.ravel()); store(o, v, **where); part(os.path.join(t, "glass.stl"), GLASS, **where)
        red = material("m3 tray", (.42, .06, .05), .5); part(os.path.join(STLM, f"chassis_{odd}.stl"), GREY, lambda v: straight(v, LM)*(1, -1, -1) + (0, 0, s(48)), **where)
        o, v = load(os.path.join(STLM, "interior_front.stl")); half = v[:, 0].max(); bpy.data.objects.remove(o)
        part(os.path.join(STLM, "interior_front.stl"), red, lambda v: v + (0, 0, s(48)), **where); part(os.path.join(STLM, f"interior_rear_{odd}.stl"), red, lambda v: v + (half, 0, s(48)), **where)
        for q in (148.7, 862.7):
            part(os.path.join(STLM, "truck.stl"), DARK, lambda v: v*(1, -1, -1) + (s(q), 0, 9.6), **where)
            for k in (-1, 1): part(os.path.join(t, "wheelset.stl"), STEEL, lambda v: v + (s(q + k*51), 0, 4.8), **where)

    def subway(car, num, x0, y0):
        """An R46 car, after shell(), under(), trucks() and inside() in the R46's docs/pictures.py."""
        LS, T46, S46 = 896.5, os.path.join(tmp, "r46"), os.path.join(R46, "stl"); at = (x0, y0, 0); ORANGE = material("orange tray", (.78, .30, .06), .5)
        def turn(v): r = math.sqrt(.5); return np.stack([r*(v[:, 0]+v[:, 1]) + s(LS)/2, r*(v[:, 1]-v[:, 0]), v[:, 2]], 1)
        o, v = load(os.path.join(S46, car + "_shell.stl")); v = turn(v); v[:, 2] += s(34); p, n, m = faces(o, v); me = o.data; me.materials.clear()
        silver = (.40, .41, .43)
        for k in (-1, 1): me.materials.append(painted(f"r46 {num}{k}", silver, f"r46/side{num}{k:+d}", .25, .42))
        if car == "A": me.materials.append(painted("r46 front", silver, "r46/front", .25, .42))
        far = m[:, 1] > 0; index = far.astype(np.int32); z = (p[..., 2]-30)/105
        uv = np.stack([np.where(far[:, None], LS-p[..., 0], p[..., 0])/LS, z], 2)
        uv[~((n[:, 1]*m[:, 1] > 0) & (np.abs(m[:, 1]) > 52) & (np.abs(m[:, 1]) < 58.75) & (np.abs(n[:, 1]) > .8))] = -5
        if car == "A":
            face = (n[:, 0] < -.3) & (m[:, 0] < 40) & (m[:, 0] > 9.75 + m[:, 1]**2/276) & (np.abs(n[:, 2]) < .6)
            index[face] = 2; uv[face] = np.stack([(70-p[..., 1])/140, z], 2)[face]
        me.polygons.foreach_set("material_index", index); me.uv_layers.new(name="art").data.foreach_set("uv", uv.ravel()); store(o, v, at)
        part(os.path.join(S46, "chassis.stl"), GREY, lambda v: turn(v)*(1, -1, -1) + (0, 0, s(46)), at=at)
        part(os.path.join(S46, car + "_interior.stl"), ORANGE, lambda v: turn(v) + (0, 0, s(46)), at=at); part(os.path.join(T46, f"corners_{car}.stl"), ORANGE, at=at)
        for t, way in (((LS-648)/2, 1), ((LS+648)/2, -1)):
            part(os.path.join(T46, "truck.stl"), DARK, lambda v: v*(way, way, 1) + (s(t), 0, 0), at=at)
            for k in (-1, 1): part(os.path.join(T46, "wheelset.stl"), STEEL, lambda v: v + (s(t + k*41), 0, 4.8), at=at)
    def box(mat, a, b):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
        o.scale = [U*(q-p) for p, q in zip(a, b)]; o.location = [U*(p+q)/2 for p, q in zip(a, b)]; o.data.materials.append(mat)
    rail, tie = material("rail", (.35, .32, .30), .35, .7), material("tie", (.10, .075, .055), .8)
    def track(x0, x1, y=0, z=0):
        for k in (-1, 1): box(rail, (x0, y+k*8.65-.4, z-2), (x1, y+k*8.65+.4, z)); box(rail, (x0, y+k*8.65-.9, z-2.2), (x1, y+k*8.65+.9, z-1.9))
        for i in range(int((x1-x0)/6.5)): box(tie, (x0+6.5*i+2, y-15, z-4), (x0+6.5*i+4.8, y+15, z-2.2))
    def floor(z):
        bpy.ops.mesh.primitive_plane_add(size=900, location=(0, 0, U*z)); bpy.context.object.data.materials.append(material("floor", (.86, .87, .88), .7))

    def shoot(name, eye, aim, lens, w, h, sun=(-.45, -.75, .75), flat=None):
        """flat: width of the picture in mm, for a view without perspective."""
        sc = bpy.context.scene; cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
        cam.location = [U*v for v in eye]; cam.rotation_euler = (Vector(aim)-Vector(eye)).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens; cam.data.clip_end = 2000
        if flat: cam.data.type = "ORTHO"; cam.data.ortho_scale = U*flat
        for d, power, size in ((sun, 1, 14), ((sun[0]*.3, -sun[1], sun[2]*1.5), .35, 25)):       # key and fill
            l = bpy.data.lights.new("key", "AREA"); l.size = size; o = bpy.data.objects.new("key", l); sc.collection.objects.link(o)
            far = 2.2 if flat else 1; v = Vector(d).normalized()*32*far; o.location = Vector(aim)*U + v; o.rotation_euler = v.to_track_quat("Z", "Y").to_euler(); l.energy = 11000*power*far**2*(.42 if flat else 1)
        wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.93, .96, 1, 1); bg.inputs[1].default_value = .95 if flat else .5
        sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; pr = bpy.context.preferences.addons["cycles"].preferences
        for t in () if cpu else ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
            try: pr.compute_device_type = t; pr.get_devices()
            except Exception: continue
            if any(d.type == t for d in pr.devices):
                for d in pr.devices: d.use = d.type == t
                sc.cycles.device = "GPU"; break
        sc.cycles.samples = 40 if draft else 144; sc.cycles.use_denoising = True; sc.cycles.denoising_use_gpu = not cpu; sc.cycles.transparent_max_bounces = 24
        sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = -.45        # keeps the decal colors true
        sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.resolution_percentage = 50 if draft else 100
        sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 90
        sc.render.filepath = os.path.join(os.environ.get("DRAFTS", os.getcwd()) if draft else HERE, name + ".jpg"); bpy.ops.render.render(write_still=True)

    NEXT = s(1024) + 1                           # from one car to the next, coupled
    for name in names:
        bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete()
        if name == "train":                      # an Amfleet II, and an Amfleet I behind it
            car("long", 7); car("short", 7, at=(NEXT, 0, 0)); track(-150, 800); floor(-4); shoot(name, (-165, -265, 88), (118, 0, 9), 48, 2000, 860)
        elif name == "end":
            car("short", 6); track(-150, 450); floor(-4); shoot(name, (-118, -78, 58), (12, -3, 19), 62, 1400, 1100)
        elif name == "cafe":
            car("cafe", 6); car("short", 6, at=(NEXT, 0, 0)); track(-150, 800); floor(-4); shoot(name, (-80, -300, 78), (124, 0, 17), 46, 2000, 820)
        elif name == "snackbar":
            car("cafe", 7, cut=True); track(-150, 450); floor(-4); shoot(name, (60, -215, 118), (136, 0, 22), 50, 2000, 1000)
        elif name == "liveries":                 # Amfleet I left, its cafe car in the middle, Amfleet II right, oldest at the top
            for c, ph in LIVERIES: car(c, ph, at=({"short": 0, "cafe": 312, "long": 624}[c], 0, -62*(ph-1)))
            bpy.ops.mesh.primitive_plane_add(size=1500, location=(0, U*330, 0), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(material("wall", (.86, .87, .88), .8))
            shoot(name, (458, -900, -150), (458, 0, -166), 50, 3000, 1440, sun=(-.35, -.62, .9), flat=940)
        elif name == "exploded":
            trucks(); under("long", at=(0, 0, 24)); inside("long", apart=8, at=(0, 0, 54)); shell("long", 6, at=(0, 0, 94)); floor(-.72); shoot(name, (-50, -530, 205), (146, 0, 62), 58, 1800, 1200)
        elif name == "interior":                 # from the back: Amfleet I, Amfleet II, cafe car
            for i, c in enumerate(("short", "long", "cafe")): inside(c, at=(0, 54-54*i, 0))
            floor(s(51.5)-.8); shoot(name, (30, -300, 310), (139, -8, 14), 43, 2000, 1050)
        elif name == "cutaway":                  
            car("short", 7, cut=True); track(-150, 450); floor(-4); shoot(name, (-40, -250, 105), (118, 0, 20), 50, 2000, 1000)
        elif name == "truck":                    # and a wheelset that screws together, taken apart
            truck(at=(-6, 4, 0)); floor(-.72)
            for f, mat in (("rod", DARK), ("disks", STEEL), ("screws", STEEL)): part(os.path.join(tmp, f + ".stl"), mat, at=(31, 0, 5.25))
            shoot(name, (-66, -104, 66), (7, 0, 3), 66, 1400, 900)
        elif name in ("metroliner", "metroliner_rebuilt"):
            metro_pair("prr" if name == "metroliner" else "amtrak2"); track(-480, 520); floor(-4); shoot(name, (-430, -270, 92), (-165, 0, 13), 48, 2000, 860)
        elif name == "metroliner_noses":         # as built and rebuilt, side by side
            for w, y in (("pc", 28), ("amtrak2", -28)): metro(w, 1, at=(0, y, 0), turned=True); track(-480, 60, y)
            floor(-4); shoot(name, (-455, -80, 62), (-262, 1, 19), 68, 1600, 1000)
        elif name == "metroliner_liveries":      # right sides at the left, left sides at the right
            for j, w in enumerate(METRO): metro(w, 0, at=(0, 0, -62*j)); metro(w, 1, at=(312 + s(L), 0, -62*j), turned=True)
            bpy.ops.mesh.primitive_plane_add(size=1500, location=(0, U*330, 0), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(material("wall", (.86, .87, .88), .8))
            shoot(name, (302, -900, -86), (302, 0, -102), 50, 2600, 1330, sun=(-.35, -.62, .9), flat=640)
        elif name == "metroliner_truck":
            metro_truck(); floor(-.72); shoot(name, (-46, -88, 44), (0, 0, 5), 66, 1400, 900)
        elif name == "metroliner_interior":      # from the back: as built, rebuilt
            for i, kind in enumerate(("metroliner", "metroliner_rebuilt")): metro_inside(kind, at=(0, 27-54*i, 0))
            floor(s(51.5)-.8); shoot(name, (30, -300, 270), (143, -4, 14), 47, 2000, 900)
        elif name == "family":                   # all three projects: the Amfleet, a pair of LIRR M3s and an R46, as in about 2001
            car("short", 5, at=(-10, -26, 0)); car("short", 4, at=(NEXT-10, -26, 0))
            commuter(9821, at=(-48, 26, 0)); commuter(9822, at=(-48 + 2*s(1002 + 8.7) + 1, 26, 0), turned=True)
            subway("A", 6194, -68, 78); subway("B", 6195, s(896.5) - 65, 78)
            for y in (-26, 26, 78): track(-400, 800, y)
            floor(-4); shoot(name, (-318, -138, 110), (6, 12, 12), 52, 2000, 1000)

if __name__ == "__main__":
    if "bpy" in sys.modules or "--" in sys.argv:
        a = sys.argv[sys.argv.index("--")+1:]; render(a[0], a[1] == "draft", a[2] == "cpu", a[3:])
    else: main()
