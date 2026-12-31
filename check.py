"""Checks: fit | slide | thread | mesh | render FILE | double | render_double FILE | fixed | render_fixed FILE | cover | whole | render_whole FILE | layer [test] | layer2 | layer3"""
import sys
from math import degrees
from model import *

def vol(a, b):
    r = a & b
    if r is None: return 0.0
    try: return sum(s.volume for s in r.solids())
    except AttributeError: return sum(s.volume for x in r for s in x.solids())

mode = sys.argv[1]
if mode == "fit":           # everything in place; every pair should be 0
    p = placed()
    names = list(p)
    for i, a in enumerate(names):
        print(a, {b: round(vol(p[a], p[b]), 2) for b in names[i + 1:]}, flush=True)
    q = placed((TRAVEL - 1,) * 4)
    print("all four drawers open:", {k: round(sum(vol(q[k], q[o]) for o in q if o != k), 2) for k in names if k.startswith("drawer")})
elif mode == "slide":       # overlap with the rail, in mm3: only the click and the stop should touch
    near = box(0, 170, -12, 12, -1, FLOOR + 3)
    h, d = make_housing() & near, Pos(0, 0, FLOOR) * make_drawer() & near
    at = lambda s, up=0.05: round(vol(h, Pos(s, 0, up) * d), 2)
    print("pushed in 0.4:", at(-.4), "| shut:", at(0), "| click:", {s: at(s) for s in (1, 2, 3, 4, 5, 6)})
    print("sliding:", {s: at(s) for s in (10, 20, 30, 40, 48)})
    print("stop:", {s: at(s) for s in (50, 51, 52, 53, 54, 55, 56, 58)}, "| stop with the back lifted:", {s: at(s, TOP_GAP) for s in (53, 54, 55)})
    tilt = lambda s: round(vol(h, Pos(R, 0, 0) * Rot(0, degrees(TOP_GAP / (R - BACK_X - s)), 0) * Pos(s - R, 0, .02) * d), 2)
    print("click with the drawer lifted to the lid:", {s: at(s, TOP_GAP) for s in (2, 3, 4)}, "| stop with the front drooping:", {s: tilt(s) for s in (50, 53, 54, 55)})
    t = make_tests()
    print("test piece, clash:", {s: round(vol(t["TEST_rail"], Pos(s, 0, FLOOR + .05) * t["TEST_slider"]), 2) for s in (0, 3, 20, 45, 54, 75)}, "lifted:", round(vol(t["TEST_rail"], Pos(0, 0, FLOOR + TOP_GAP - .02) * t["TEST_slider"]), 2), "too far:", round(vol(t["TEST_rail"], Pos(0, 0, FLOOR + TOP_GAP + .2) * t["TEST_slider"]), 2))
    print("way in, further out:", {s: at(s) for s in (60, 65, 70)})
    E_, L, b = 2000.0, TIP_X - 3 - PRONG_X0, FLOOR + RAIL_H       # PETG, bent sideways
    for k, w in {"click": BUMP_W - CLICK_W, "stop": BUMP_W - MOUTH_W}.items():
        print(f"{k}: each prong bends {w:.2f} mm, {E_ * b * PRONG_T**3 * w / 4 / L**3:.1f} N, strain {150 * PRONG_T * w / L**2:.2f} %")
    out = TRAVEL
    inside = R - (BACK_X + out)
    print(f"open {out:.0f} mm: {inside:.0f} mm still inside, front drops about {TOP_GAP / inside * (FRONT_R - BACK_X - inside):.1f} mm")
elif mode == "double":      # the double drawer in one quarter: fit, then both drawers against their rails
    p = {"housing": make_housing(), "lid": Pos(0, 0, LID_Z) * make_lid(), **{k: Pos(0, 0, FLOOR) * v for k, v in make_double().items()}}
    names = list(p)
    for i, a in enumerate(names):
        print(a, {b: round(vol(p[a], p[b]), 2) for b in names[i + 1:]}, flush=True)
    for k in ("double_low", "double_high"):
        rest = [p[o] & box(0, 170, -99, 99, -9, 99) for o in names if o != k]
        at = lambda s, up=0.05: round(sum(vol(o, Pos(s, 0, up) * p[k]) for o in rest), 2)
        print(k, "click:", {s: at(s) for s in (1, 2, 3, 4, 5)}, "| sliding:", {s: at(s) for s in (10, 25, 40, 47)}, "| stop:", {s: at(s) for s in (49, 50, 51, 52, 53, 54, 55, 58)}, "| stop lifted:", at(54, TOP_GAP - .02), flush=True)
elif mode == "fixed":       # the fixed tray: fit, and the drawer below it
    p = {"housing": make_housing(), **{k: Pos(0, 0, FLOOR) * v for k, v in make_fixed().items()}}
    names = list(p)
    for i, a in enumerate(names):
        print(a, {b: round(vol(p[a], p[b]), 2) for b in names[i + 1:]}, flush=True)
    on = lambda x: round(sum(vol(p[o], Pos(x, 0, .05) * p["double_low"]) for o in names if o != "double_low"), 2)
    print("drawer below, sliding:", {x: on(x) for x in (10, 25, 40, 47)}, "| stop:", on(53))
elif mode == "cover":       # the still cover: turning under it, and lifting out its front quarter
    w = make_whole(); s, f = w["still_cover", 0], w["still_front", 0]
    print("cover:", {f"{k} {i}": round(vol(s, v), 2) for (k, i), v in w.items() if k in ("foot", "housing", "cap", "still_front")})
    print("housing and drawers turned:", {a: round(sum(vol(Rot(0, 0, a) * v, s) + vol(Rot(0, 0, a) * v, Pos(0, 0, -.15) * f) for (k, i), v in w.items() if k in ("housing", "double_tray", "tall_drawer")), 2) for a in (0, 20, 45, 70)}, flush=True)
    print("front quarter, settled 0.14:", round(vol(Pos(0, 0, -.14) * f, s), 2), "| rests on the slopes 0.3 down (should clash):", round(vol(Pos(0, 0, -.3) * f, s), 1), "| bumped forward (should clash):", {x: round(vol(Pos(x, 0, -.1) * f, s), 2) for x in (.5, 1, 3)})
    print("front quarter raised 2.3 and pulled out:", {x: round(vol(Pos(x, 0, 2.3) * f, s) + vol(Pos(x, 0, 2.3) * f, w["cap", 0]), 2) for x in (0, 1, 3, 10, 40, 80)})
    h, d = make_housing(), Pos(0, 0, FLOOR) * make_tall_drawer()
    print("tall drawer sliding:", {x: round(vol(h, Pos(x, 0, .05) * d), 2) for x in (10, 30, 48)}, "| click:", round(vol(h, Pos(3, 0, .05) * d), 2), "| stop:", round(vol(h, Pos(54, 0, .05) * d), 2), "| stop when lifted to the cover:", round(vol(h, Pos(54, 0, STILL_Z - FLOOR - TALL_H) * d), 2))
elif mode == "whole":       # the drawer layer: total overlap with everything else, should all be 0
    w = make_whole()
    near = lambda a, b: a[1] == b[1] or (a[1] - b[1]) % 4 in (1, 3) or "foot" in (a[0], b[0]) or "housing" in (a[0], b[0]) or "cap" in (a[0], b[0]) or "still" in a[0] + b[0]
    print({f"{a[0]} {a[1]}": round(sum(vol(w[a], w[b]) for b in w if b != a and near(a, b)), 2) for a in w if a[0] not in ("foot", "housing", "cap")})
    out = Rot(0, 0, 270) * Pos(TRAVEL - 1, 0, 0) * Rot(0, 0, 90) * w["tall_drawer", 3]
    print("tall drawer open:", round(sum(vol(out, w[b]) for b in w if b != ("tall_drawer", 3)), 2))
elif mode == "layer":       # the first earring layer on the stand
    test = "test" in sys.argv   # "layer test": with the slim test column
    w, ledge = make_whole(), SEAT_Z + STILL_CLAMP + (TEST_COLUMN_H if test else COLUMN_H)
    c, h = Pos(0, 0, SEAT_Z + STILL_CLAMP) * Rot(0, 0, CLAMP_TURN) * (Compound(children=list(make_test_column().values())) if test else make_column()), Pos(0, 0, ledge) * make_wheel()
    turn = Rot(0, 0, CLAMP_TURN)
    cap, foot = Pos(0, 0, ledge + WHEEL_H + SPIN_GAP) * turn * make_cap(), w["foot", 0]
    print("column:", {f"{k} {i}": round(vol(c, v), 2) for (k, i), v in w.items() if k in ("foot", "housing", "still_cover", "still_front")}, "| wheel:", round(vol(c, h), 2), "| cap:", round(vol(cap, c) + vol(cap, h), 2))
    print("column unscrewing:", {a: round(vol(foot, Pos(0, 0, PITCH * a / 360) * Rot(0, 0, a) * c), 3) for a in (90, 360, 900)}, "| wheel turned:", {a: round(vol(c, Rot(0, 0, a) * h), 3) for a in (7, 20)})
    if test:
        a, b = make_test_column().values()
        print("test column's own joint:", round(vol(a, b), 3), "| unscrewing:", {q: round(vol(a, Pos(0, 0, PITCH * q / 360) * Rot(0, 0, q) * b), 3) for q in (90, 360, 900)})
    print("front quarter raised 2.3 and pulled out under the column:", {x: round(vol(c, Pos(x, 0, 2.3) * w["still_front", 0]), 2) for x in (0, 3, 10, 30)})
    top = max(v.bounding_box().max.Z for (k, i), v in w.items() if "still" in k)
    print(f"notches hold at z {ledge + WHEEL_H - SLOT_DEEP:.1f}, covers end at {top:.1f}: 50 mm earrings leave {ledge + WHEEL_H - SLOT_DEEP - 50 - top:.0f} mm for a hand; total height {ledge + WHEEL_H + SPIN_GAP + 28:.0f}")
elif mode == "layer2":      # the second earring layer on top of the first
    z1 = SEAT_Z + STILL_CLAMP; l1 = z1 + COLUMN_H; z2 = l1 + WHEEL_H + SPIN_GAP; l2 = z2 + COLUMN_2_H; top = l2 + WHEEL_H + SPIN_GAP
    c1, h1, c2, h2, cap = Pos(0, 0, z1) * make_column(), Pos(0, 0, l1) * make_wheel(), Pos(0, 0, z2) * make_column(COLUMN_2_H), Pos(0, 0, l2) * make_wheel(), Pos(0, 0, top) * make_cap()
    print("second column on the first:", round(vol(c1, c2), 3), "| on the first wheel:", round(vol(c2, h1), 3), "| second wheel:", round(vol(c2, h2), 3), "| cap:", round(vol(cap, c2) + vol(cap, h2), 3))
    print("unscrewing:", {a: round(vol(c1, Pos(0, 0, PITCH * a / 360) * Rot(0, 0, a) * c2), 3) for a in (90, 360, 900)}, "| wheels turned:", {a: round(vol(c2, Rot(0, 0, a) * h1) + vol(c2, Rot(0, 0, a) * h2), 3) for a in (7, 20)})
    print(f"notches at z {l1 + WHEEL_H - SLOT_DEEP:.1f} and {l2 + WHEEL_H - SLOT_DEEP:.1f}: 50 mm earrings end {l2 - SLOT_DEEP - 50 - l1:.0f} mm above the first wheel; total height {top + 28:.0f}")
elif mode == "layer3":      # the hook wheel on top of the second layer
    l2 = SEAT_Z + STILL_CLAMP + COLUMN_H + WHEEL_H + SPIN_GAP + COLUMN_2_H; z3 = l2 + WHEEL_H + SPIN_GAP; l3 = z3 + COLUMN_3_H; top = l3 + WHEEL_H + SPIN_GAP
    c2, h2, c3, h3, cap = Pos(0, 0, z3 - COLUMN_2_H - WHEEL_H - SPIN_GAP) * make_column(COLUMN_2_H), Pos(0, 0, l2) * make_wheel(), Pos(0, 0, z3) * make_column(COLUMN_3_H), Pos(0, 0, l3) * make_hook_wheel(), Pos(0, 0, top) * make_cap()
    print("third column on the second:", round(vol(c2, c3), 3), "| on the second wheel:", round(vol(c3, h2), 3), "| hook wheel:", round(vol(c3, h3), 3), "| cap:", round(vol(cap, c3) + vol(cap, h3), 3))
    print("unscrewing:", {a: round(vol(c2, Pos(0, 0, PITCH * a / 360) * Rot(0, 0, a) * c3), 3) for a in (90, 360, 900)}, "| wheels turned:", {a: round(vol(c3, Rot(0, 0, a) * h2) + vol(c3, Rot(0, 0, a) * h3) + vol(cap, Rot(0, 0, a) * h3), 3) for a in (7, 20)})
    print(f"things hang at z {l3 + HOOK_BASE:.1f}: 50 mm hoops end {l3 + HOOK_BASE - 50 - l2 - WHEEL_H:.0f} mm above the second wheel; hook tips at {l3 + HOOK_TIP:.0f}; total height {top + 28:.0f}")
elif mode == "render_whole":
    import pyvista as pv
    def mesh(p):
        v, t = p.tessellate(0.05, 0.2)
        return pv.PolyData.from_regular_faces([tuple(q) for q in v], t)
    col = {"double_tray": "#a9d4ec", "double_low": "#f2c1c8", "tall_drawer": "#b99678", "foot": "#f1f0ec", "cap": "#f1f0ec", "double_frame": "#f1f0ec"}
    m = {k: mesh(v) for k, v in make_whole().items()}
    pl = pv.Plotter(off_screen=True, shape=(1, 2), window_size=(2400, 1100), border=False)
    def view(c, move, hide, cam, focus, zoom):
        pl.subplot(0, c); pl.set_background("white")
        for (k, i), g in m.items():
            if (k, i) in hide: continue
            s = move.get((k, i))
            if s: g = g.translate((s[0] * cos(pi / 2 * i), s[0] * sin(pi / 2 * i), s[1]), inplace=False)
            pl.add_mesh(g, color=col.get(k, "#efede6")); pl.add_mesh(g.extract_feature_edges(35), color="#26303f", line_width=1.2)
        pl.camera_position = [tuple(700 * a + b for a, b in zip(cam, focus)), focus, (0, 0, 1)]
        pl.camera.zoom(zoom)
    view(0, {}, (), (.55, -.6, .5), (0, 0, 20), 1.75)
    view(1, {("double_low", 0): (48, 0), ("tall_drawer", 3): (50, 0), ("still_front", 0): (75, 4)}, [("still_cover", 0), ("still_front", 0)], (.5, -.5, .95), (15, -15, 20), 1.45)
    pl.screenshot(sys.argv[2])
elif mode == "thread":
    near = cyl(21, SEAT_Z - 3, SEAT_Z + 60)
    f, c = make_foot() & near, Pos(0, 0, SEAT_Z) * make_cap()
    print("screwed down:", round(vol(f, c), 3), "| lifted without turning (should clash):", {u: round(vol(f, Pos(0, 0, u) * c), 1) for u in (.2, .5, 1, 1.7)})
    print("unscrewing, clash:", {a: round(vol(f, Pos(0, 0, PITCH * a / 360) * Rot(0, 0, a) * c), 3) for a in (90, 360, 900)})
    print("wrong-hand turn (should clash):", round(vol(f, Pos(0, 0, .9) * Rot(0, 0, -80) * c), 1))
elif mode == "mesh":
    import trimesh
    for f in sorted(OUT.glob("*.stl")):
        m = trimesh.load(f); n, a = m.face_normals, m.area_faces
        z = m.triangles_center[:, 2]
        over = (n[:, 2] < -0.75) & (z > 0.15)
        print(f"{f.stem:12s} watertight {m.is_watertight} bed contact {a[(n[:,2]<-.99)&(z<.05)].sum():6.0f} mm2  steep overhang {a[over].sum():5.0f} mm2 at z {sorted(set(z[over].round(1).tolist()))[:10]}")
elif mode in ("render_double", "render_fixed"):
    import pyvista as pv
    def mesh(p):
        v, t = p.tessellate(0.05, 0.2)
        return pv.PolyData.from_regular_faces([tuple(q) for q in v], t)
    fixed = mode == "render_fixed"
    d = make_fixed() if fixed else make_double()
    col = {"housing": "#e4e4e0", "lid": "#e4e4e0", "double_frame": "#f1f0ec", "double_shelf": "#f1f0ec", "double_low": "#f2c1c8", "double_high": "#a9d4ec", "double_tray": "#a9d4ec", "cap": "#f1f0ec", "foot": "#f1f0ec"}
    house, lid = mesh(make_housing()), mesh(Pos(0, 0, LID_Z) * make_lid())
    def parts(low, high, up=(0, 0, 0, 0)):
        m = {"double_frame": (0, up[0]), "double_shelf": (0, up[1]), "double_low": (low, up[2]), "double_high": (high, up[3])}
        return {"housing": house, **{k: mesh(Pos(x, 0, FLOOR + z) * d[k]) for k, (x, z) in m.items()}}
    pl = pv.Plotter(off_screen=True, shape=(2, 2), window_size=(2000, 1500), border=False)
    def view(r, c, ps, cam, focus, zoom, clip=None):
        pl.subplot(r, c); pl.set_background("white")
        for k, m in ps.items():
            if clip: m = m.clip(normal=clip, origin=(0, 30, 0))
            if not m.n_points: continue
            pl.add_mesh(m, color=col[k]); pl.add_mesh(m.extract_feature_edges(35), color="#10243a", line_width=1.2)
        pl.camera_position = [tuple(700 * a + b for a, b in zip(cam, focus)), focus, (0, 0, 1)]
        pl.camera.zoom(zoom)
    if fixed:
        ends = {"foot": mesh(Pos(0, 0, -HOUSE_Z) * make_foot()), "cap": mesh(Pos(0, 0, SEAT_Z - HOUSE_Z) * make_cap())}
        def show(low, *up):
            return {"housing": house, **{k: mesh(Pos(low if k == "double_low" else 0, 0, FLOOR + z) * d[k]) for k, z in zip(("double_frame", "double_low", "double_tray"), up)}}
        view(0, 0, {**ends, **show(0, 0, 0, 0)}, (.9, .3, .5), (10, 0, 20), 1.6)
        view(0, 1, {**ends, **show(48, 0, 0, 0)}, (.8, .3, .7), (30, 0, 35), 1.4)
        view(1, 0, show(0, 30, 65, 100), (.8, .3, .4), (40, 0, 75), 1.4)
        view(1, 1, show(0, 0, 0, 0), (0, -1, 0), (60, 0, 17), 4.2, clip="-y")
        pl.screenshot(sys.argv[2]); sys.exit()
    view(0, 0, {**parts(0, 0), "lid": lid}, (.9, .3, .35), (20, 0, 15), 1.8)
    view(0, 1, parts(48, 25), (.7, .35, .8), (30, 0, 15), 1.7)
    view(1, 0, parts(0, 0, (30, 65, 100, 135)), (.8, .3, .4), (40, 0, 75), 1.4)
    view(1, 1, {**parts(0, 0), "lid": lid}, (0, -1, 0), (60, 0, 17), 4.2, clip="-y")
    pl.screenshot(sys.argv[2])
elif mode == "render":
    import pyvista as pv
    def mesh(p):
        v, t = p.tessellate(0.05, 0.2)
        return pv.PolyData.from_regular_faces([tuple(q) for q in v], t)
    col = {"foot": "#33507a", "housing": "#5b8fc4", "lid": "#5b8fc4", "cap": "#33507a"}
    opened = {k: mesh(v) for k, v in placed((52, 25, 0, 0)).items()}
    shut = {k: mesh(v) for k, v in placed().items()}
    pl = pv.Plotter(off_screen=True, shape=(2, 2), window_size=(2000, 1500), border=False)
    def view(r, c, parts, cam, focus, zoom, clip=None, hide=()):
        pl.subplot(r, c); pl.set_background("white")
        for k, m in parts.items():
            if k in hide: continue
            if clip: m = m.clip(normal=clip, origin=(0, 0.01, 0))
            if not m.n_points: continue
            pl.add_mesh(m, color=col.get(k, "#e8c468")); pl.add_mesh(m.extract_feature_edges(35), color="#10243a", line_width=1.2)
        pl.camera_position = [tuple(700 * a + b for a, b in zip(cam, focus)), focus, (0, 0, 1)]
        pl.camera.zoom(zoom)
    view(0, 0, shut, (.8, .35, .5), (0, 0, 25), 1.7)
    view(0, 1, opened, (.8, .35, .55), (15, 5, 20), 1.5)
    view(1, 0, opened, (.6, .25, 1), (10, 0, 15), 1.5, hide=("lid", "cap"))
    view(1, 1, opened, (0, -1, .0), (45, 0, 30), 2.4, clip="-y")
    pl.screenshot(sys.argv[2])
