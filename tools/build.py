#!/usr/bin/env python3
"""Export the STLs from amfleet.scad and metroliner.scad and check them. Needs openscad, numpy and scipy.

    python3 tools/build.py                  # all parts, then all interference checks
    python3 tools/build.py shell_long truck     # only these parts
    python3 tools/build.py --checks         # only the interference checks
    python3 tools/build.py check_screws     # only this kind of check
    python3 tools/build.py --metroliner     # only the Metroliner; --amfleet: only the Amfleets

Everything runs in parallel. STLs are written as binary, in stl/.
"""
import os, re, shutil, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'stl')
CARS, METRO = ('short', 'long', 'cafe'), ('metroliner', 'metroliner_rebuilt')
PARTS = {f'{p}_{c}{x}': 1 for c in CARS + METRO for p, x in (('shell', ''), ('chassis', ''), ('interior', '_front'), ('interior', '_rear'), ('assembled', ''))}
PARTS.update(truck=1, truck_metal=1, wheels=6, wheels_hollow=6, wheels_metal=4, truck_metroliner=1, truck_metroliner_metal=1, pantograph_metroliner=2)                        # and how many solids each should be
BED = 256                                                        # mm
IN = 25.4 / 87.1
SIZE_METRO = [(10 + 1001) * IN, 126 * IN + 2 * .35, 172 * IN - .07 + 1.6 + .7]       # with buffer beam and pantograph
SIZE = [(992 + 2 * 10) * IN, 126 * IN + 2 * .35, 152 * IN + .7 + .35]   # the assembled car: published width and height plus flanges and raised trim; length measured
LONG, CAFE = {'long': True}, {'cafe': True}
GEARS = ('printed', 'hollow', 'metal', 'flush')
LOWER = [[.5, 5, 13], [1, 7, 16], [2, 9, 19], [3, 11, 22], [4, 25, 28]]
# name, options, whether it should come out empty. The last ones are controls: they must NOT be empty
CHECKS = []
for o in ({}, LONG, CAFE):
    CHECKS += [(c, o, True) for c in ('check_chassis', 'check_insert', 'check_interior', 'check_halves', 'check_screws')]
    CHECKS += [('check_lower', {'lower': z, **o}, True) for z in LOWER]
    CHECKS += [('check_swing', {'swing': [-12, 0, 12], 'gear': g, **o}, True) for g in GEARS]
CHECKS += [('check_axles', {'gear': g}, True) for g in ('printed', 'hollow', 'metal', 'flush', 'sleeve')] + [('check_sleeve', {}, True), ('check_glue', {}, True)]
CHECKS += [('check_chassis', {'clr': -.1, 'fresh': 'chassis'}, False), ('check_interior', {'yw': 15.2, 'fresh': 'interior'}, False), ('check_swing', {'swing': [25]}, False),
           ('check_swing', {'swing': [12], 'gear': 'hollow', 'hub_out': 2, 'fresh': 'running'}, False), ('check_halves', {'half_gap': .2}, False),
           ('check_axles', {'gear': 'sleeve', 'journal_d': 3}, False), ('check_glue', {'push': .1}, False), ('check_screws', {'head_d': 6.5}, False)]
# the Metroliner: m picks its file
M, MR = {'m': 1}, {'m': 1, 'rebuilt': True}
for o in (M, MR):
    CHECKS += [(c, o, True) for c in ('check_chassis', 'check_insert', 'check_interior', 'check_halves', 'check_screws', 'check_extras')]
    CHECKS += [('check_lower', {'lower': z, **o}, True) for z in LOWER]
    CHECKS += [('check_swing', {'swing': [-12, 0, 12], 'gear': g, **o}, True) for g in GEARS]
CHECKS += [('check_axles', {'gear': g, **M}, True) for g in GEARS]
CHECKS += [('check_swing', {'swing': [25], **M}, False), ('check_extras', {'push': .3, **M}, False), ('check_axles', {'gear': 'metal', 'metal_d': 3.2, **M}, False)]

BIG = [f'{p}_{c}' for c in CARS + METRO for p in ('shell', 'chassis', 'interior')] + [f'running_{r}{g}' for r in ('', 'metroliner_') for g in GEARS]     # slow to work out: done once, and reused by whatever needs them


def needs(name, defs={}):
    """The big parts that a part or check uses."""
    metro = 'metroliner' in name or 'm' in defs
    c = METRO['rebuilt' in name or 'rebuilt' in defs] if metro else next((c for c in CARS[1:] if c in name or defs.get(c)), 'short')
    what = {'shell': ['shell'], 'chassis': ['chassis'], 'interior': ['interior'], 'assembled': ['shell', 'chassis', 'interior'], 'check_chassis': ['shell', 'chassis'], 'check_insert': ['shell', 'chassis'],
            'check_interior': ['shell', 'chassis', 'interior'], 'check_screws': ['shell', 'chassis', 'interior'], 'check_lower': ['shell', 'interior'], 'check_swing': ['shell', 'chassis', 'running'],
            'check_halves': ['interior'], 'check_extras': ['shell']}.get(name if name.startswith('check') else name.split('_')[0], [])
    return ['running_' + 'metroliner_' * metro + defs.get('gear', 'printed') if w == 'running' else f'{w}_{c}' for w in what]


SLOTS = threading.Semaphore(max(2, (os.cpu_count() or 4) * 2 // 3))


def scad(out, defs):
    with SLOTS:
        return run_scad(out, defs)


def run_scad(out, defs):
    t = time.time()
    defs = dict(defs); metro = bool(defs.pop('m', 0)) or 'metroliner' in defs['part']
    if metro and defs['part'].split('_')[0] in ('truck', 'pantograph'): defs['part'] = defs['part'].replace('_metroliner', '')        # the file names say which car, the parts do not
    args = [a for k, v in defs.items() for a in ('-D', f'{k}="{v}"' if isinstance(v, str) else f'{k}={str(v).lower()}')]
    r = subprocess.run(['openscad', '-o', out, *args, os.path.join(ROOT, 'metroliner.scad' if metro else 'amfleet.scad')], capture_output=True, text=True)
    return r.stderr, time.time() - t


def read_ascii(path):
    v = re.findall(r'vertex (\S+) (\S+) (\S+)', open(path).read())
    return np.array(v, float).reshape(-1, 3, 3)


def write_binary(path, tri):
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-20)
    rec = np.zeros(len(tri), dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])
    rec['n'], rec['v'] = n, tri
    with open(path, 'wb') as f:
        f.write(b'Amfleet HO'.ljust(80)); f.write(np.uint32(len(tri)).tobytes()); f.write(rec.tobytes())


def read_binary(path):
    b = open(path, 'rb').read()
    return np.frombuffer(b[84:], dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])['v'].astype(float)


def slicer_verdict(path):
    """A second opinion on the finished file, if PrusaSlicer is installed."""
    if not shutil.which('prusa-slicer'):
        return 'no slicer', True
    log = subprocess.run(['prusa-slicer', '--info', path], capture_output=True, text=True).stdout
    good = 'manifold = yes' in log and not re.search(r'(open_edges|facets_reversed|backwards_edges|degenerate_facets|edges_fixed|facets_removed) = [1-9]', log)
    return 'slicer: manifold' if good else 'slicer: ' + ' '.join(l.strip() for l in log.splitlines() if 'manifold' in l or 'edges' in l or 'facets' in l), good


def inspect(tri):
    """Open or non-manifold edges, solids, volume, size."""
    pts, ix = np.unique(np.round(tri.reshape(-1, 3), 5), axis=0, return_inverse=True)
    f = ix.reshape(-1, 3)
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0])]
    ed = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    _, cnt = np.unique(ed[:, 0].astype(np.int64) * len(pts) + ed[:, 1], return_counts=True)     # directed: each once
    und = np.sort(ed, axis=1)
    _, c2 = np.unique(und[:, 0].astype(np.int64) * len(pts) + und[:, 1], return_counts=True)    # undirected: each twice
    bad = int((c2 != 2).sum() + (cnt != 1).sum())
    ncomp, lab = connected_components(coo_matrix((np.ones(len(ed)), (ed[:, 0], ed[:, 1])), shape=(len(pts),) * 2), directed=False)
    p = pts[f]
    vol = np.einsum('ij,ij->i', p[:, 0], np.cross(p[:, 1], p[:, 2])) / 6
    comp = [(round(float(vol[lab[f[:, 0]] == c].sum()), 2), pts[lab == c].min(0).round(1).tolist(), pts[lab == c].max(0).round(1).tolist()) for c in range(ncomp)]
    return bad, comp, vol.sum(), np.ptp(pts, axis=0)


def build(part, tmp):
    path = os.path.join(tmp, part + '.stl')
    log, t = scad(path, {'part': part, 'pre': tmp})
    if not os.path.exists(path) or 'WARNING' in log or 'ERROR' in log:
        return f'{part:30} FAILED\n' + '\n'.join(l for l in log.splitlines() if 'WARN' in l or 'ERR' in l)[:800], False
    tri = read_ascii(path)
    out = os.path.join(OUT, part + '.stl')
    write_binary(out, tri)
    bad, comp, vol, size = inspect(read_binary(out))           # the file as written, not what OpenSCAD said
    verdict, good = slicer_verdict(out)
    good &= bad == 0 and len(comp) == PARTS[part] and vol > 0
    if part.startswith('assembled'):
        want = SIZE_METRO if 'metroliner' in part else SIZE; right = bool(abs(size - want).max() < .1)
        good &= right
        verdict += ', size as published' if right else f', SIZE SHOULD BE {np.round(want, 1)}'
    else:
        good &= bool(size.max() < BED)
    msg = f'{part:30} {"ok " if good else "BAD"} {len(tri):6} faces, {bad} bad edges, {len(comp)} solid(s), {vol/1000:.1f} cm3, {" x ".join("%.1f" % x for x in size)} mm, {verdict}, {t:.0f} s'
    if len(comp) != PARTS[part]:
        msg += ''.join(f'\n     {c}' for c in sorted(comp)[:12])
    return msg, good


def check(c, tmp, i):
    name, defs, want_empty = c
    path = os.path.join(tmp, f'c{i}.stl')
    log, t = scad(path, {'part': name, 'pre': tmp, **defs})
    empty = 'top level object is empty' in log
    good = empty == want_empty and (empty or os.path.exists(path)) and 'WARNING' not in log and 'ERROR' not in log and 'Can\'t' not in log
    what = 'empty' if empty else 'touching'
    if not empty and os.path.exists(path):
        tri = read_ascii(path); p = tri.reshape(-1, 3)
        what += f' {p.min(0).round(1).tolist()} to {p.max(0).round(1).tolist()}, {inspect(tri)[2]:.2f} mm3'
    return f'{name:15} {str(defs):50} {"ok " if good else "BAD"} {what}{"" if want_empty else "  (control: should touch)"}, {t:.0f} s', good


def saving(n):
    if n.startswith('running'): return {'part': 'save_running', 'gear': n.split('_')[-1], **(M if 'metroliner' in n else {})}
    return {'part': 'save_' + n}


def main():
    names = [a for a in sys.argv[1:] if not a.startswith('-')]
    which = [w for w in (False, True) if ('--amfleet', '--metroliner')[not w] not in sys.argv]            # leaves one car out
    todo = [c for c in CHECKS if (not names or c[0] in names) and ('m' in c[1]) in which]
    parts = [p for p in PARTS if ('metroliner' in p) in which]
    only = '--checks' in sys.argv or bool(names) and not set(names) - {c[0] for c in CHECKS}
    names = [n for n in names if n in PARTS]
    full = not names
    os.makedirs(OUT, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(max(2, (os.cpu_count() or 4) * 2 // 3)) as ex:
        wanted = {n for p in ([] if only else names or parts) for n in needs(p)} | ({n for c, d, _ in todo for n in needs(c, d)} if only or full else set())
        saved = {n: ex.submit(scad, os.path.join(tmp, n + '.nef3'), saving(n)) for n in BIG if n in wanted}

        def ready(f, c, *a):                                   # the small parts and checks need not wait for the big parts
            name, defs = (c, {}) if isinstance(c, str) else c[:2]
            return ex2.submit(lambda: ([saved[n].result() for n in needs(name, defs)], f(c, tmp, *a))[1])
        ex2 = ThreadPoolExecutor(64)                           # these mostly wait; the number that run at once is limited in scad()
        jobs = [] if only else [ready(build, p) for p in (names or parts)]
        if only or full:
            jobs += [ready(check, c, i) for i, c in enumerate(todo)]
        ok = True
        for j in as_completed(jobs):
            msg, good = j.result(); print(msg, flush=True); ok &= good
    print('ALL OK' if ok else 'SOMETHING IS WRONG')
    sys.exit(0 if ok else 1)


main()
