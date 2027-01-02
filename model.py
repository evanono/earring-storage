"""Rotating jewellery stand, layer 1: a foot, and a turning housing with four quarter-circle drawers.
Z up, z = 0 on the table. The drawer that points along +X is the one that is modelled.

Remix of "Rotating stand for earrings, rings and small necklaces" by Habitaritus (MakerWorld 170768, BY-NC-SA).

The housing turns on a smooth collar on the post. What comes next screws down onto the END of that
collar, so the screw joint is tight while the housing underneath stays free.
"""
from math import cos, pi, radians, sin, sqrt, tan
import sys
from pathlib import Path
from build123d import *

HERE = Path(__file__).parent
OUT = HERE / "print"

# ---- Column: shared by every layer ----
POST_R = 12.0           # collar the layers turn on
BORE_GAP = 0.3          # round the collar
SPIN_GAP = 0.5          # above a hub, so the column never clamps it
FLANGE_R, FLANGE_T = 20.0, 4.0
THREAD_R, THREAD_DEEP, PITCH = 9.2, 1.5, 4.0    # 45 degree flanks, prints without support
THREAD_L = 16.0
THREAD_GAP = 0.3        # added to the radius of the female thread

# ---- Foot ----
FOOT_R, FOOT_T = 105.0, 6.4
WELL_BASE = 1.4         # floor under the six wells that hold coins or washers as weight; they are FOOT_T less this deep
WELL_R0, WELL_R1, ARM_W = 24.0, 82.0, 10.0      # the wells: from and to this far from the centre, and the arms between them
GLIDE_R0, GLIDE_R1, GLIDE_H = 85.0, 91.0, 0.8   # ring the housing glides on

PAD_D, PAD_N, PAD_AT = 25.0, 6, 91.3     # stick-on grip pads: size, how many, and distance from the centre
PAD_LINE, PAD_DEEP = 0.8, 0.4           # circle engraved under the foot round each pad; 0 deep for none

# ---- Housing ----
R = 100.0
FLOOR = 2.4
DIV = 3.0               # walls between the drawers
HUB_R, HUB_TOP_R = 20.0, 17.0
LID_T, LID_IN = 3.0, 1.2        # LID_IN: how far the walls go into the lid
RIM_W, RIM_H = 2.4, 2.0

# ---- Drawers ----
DRAWER_H = 28.8
TOP_GAP, SIDE_GAP = 0.8, 0.5
BACK_X = HUB_R + 0.6
FRONT_R = R - 0.5
D_FLOOR, D_WALL, D_FRONT = 4.0, 1.8, 2.4
SPLIT_T = 1.8                   # wall down the middle of each drawer
LABELS = []             # one extra engraved drawer for each: text such as "A", or a name from SYMBOLS. They print poorly on the front
LABEL_SIZE, LABEL_DEEP, LABEL_Z = 12.0, 0.8, 7.6     # LABEL_Z: middle of the text
SYMBOL_ANGLE = 24.0             # symbols sit this far round the front from the middle

# ---- Rail: guides the drawer, clicks it shut and stops it. All widths are half widths ----
RAIL_H, RAIL_W = 2.6, 4.7       # TOP_GAP lower when the drawer lifts against the lid, and 1.8 is enough to hold it
GROOVE_H = 3.0
PRONG_X0, TIP_X = 56.0, 80.0    # the springy end of the rail
PRONG_T = 2.25
BUMP_W = 5.5
GROOVE_W = 5.8          # where the bumps run
MOUTH_W, MOUTH_L = 4.95, 4.5    # narrow back end: the bumps stop here
CLICK_W = 5.2           # narrow spot the bumps pass just before the drawer is shut
TALL_CLICK_W = 4.95     # the same on the tall drawer, which has no tray to hold it down: firmer, as on the two-dot test strip. Keep it above RAIL_W
TALL_CLICKS = (5.05, 4.95)      # what its test pieces compare

# ---- Double drawer: two shallow drawers in one quarter, on a frame and a shelf that drop into the housing ----
LOW_IN, HIGH_IN = 13.2, 10.0    # inside heights; together they can't be more than 23.2
THIN = 1.4              # drawer floor; it is thicker only over the rail
SHELF_T = 2.0
FRAME_T, FRAME_GAP = 1.6, 0.3   # side walls of the frame and shelf, and their gap to the housing
ARC_T = 1.2             # joins the frame's sides round the hub
FIN_T, FIN_L = 3.2, 9.0         # pinch handles
FIN_Y, HIGH_FIN_Y = 0.0, 12.0   # how far they are from the middle: on the lower and tall drawers, and on the sliding upper drawer

GRID_T = 1.4            # small walls that divide the compartments; 0 for none
NECK_R, NECK_A = (52.0, 74.5), 21.5     # necklaces, 8 cells: curved walls this far from the centre, and a wall this many
                        # degrees either side of the middle in the outer band
RING_R = (68.0,)        # rings, 4 compartments: one curved wall

# ---- Fixed tray: instead of the shelf and upper drawer ----
TRAY_FLOOR, TRAY_WALL = 1.6, 2.0
SCOOP = 3.0             # rounding at the bottom of the cells, so chains can be swept out

# ---- Still cover: clamped between the post and the column, so it stays put while the housing and drawers turn under it ----
STILL_Z = 33.9          # its underside above the housing's own underside: 0.7 over the walls
STILL_T, STILL_RIM = 3.0, 3.0   # plate, thick enough to bend less than the gap under it with jewellery on top; and the rim at the front
STILL_CLAMP = 2.0       # ring at the centre, between the post and the column: everything above sits this much higher
CLAMP_TURN = 360 * STILL_CLAMP / PITCH   # the cap or column stops this much further round on the thread
STILL_PLAY = 0.15       # between the lift-out quarter and the slopes it rests on
TAB_W, TAB_L = 26.0, 5.0        # lip at the front to lift the quarter by
STILL_NOSE = 0.8         # slope under the edges of the opening, so something sticking up is pushed down as the drawers turn
STILL_STOP, STILL_STOP_H = 4.0, 2.0        # length and height of the ends of the three-quarter piece's front edge: they keep the lift-out quarter from sliding forward
TALL_H = 30.8           # height of the tall drawer, and of the top of the fixed trays: it has to stay close under the still cover, or it can jump its rail

# ---- Earring layer: a column on the post, and a wheel that turns on top of it ----
COLUMN_H = 97.5         # from the end of the post to the ledge the wheel rests on: 10 cm from the bottom of the notches to the covers
COLUMN_2_H = 61.5       # the second column: the layer is 7 cm tall, and 5 cm earrings on it end 1.6 cm above the first wheel
COLUMN_3_H = 64.5       # the third column, under the hook wheel: 5 cm hoops end 2 cm above the second wheel
TEST_COLUMN_H = 97.5     # the test column: the same height
WHEEL_R, WHEEL_H, WHEEL_RIM = 92.0, 8.0, 3.4    # outside, height, and thickness of the rim
WHEEL_HUB = 19.0        # radius of the hub; the ledge under it is a little wider
WHEEL_ARMS, WHEEL_ARM_W = 6, 3.8
SLOT_W, SLOT_DEEP, SLOT_N = 2.6, 4.0, 72        # notches for hooks and stud posts, and how many round the rim
ARM_SLOTS = (33, 40, 47, 54, 61, 68, 75)        # notches along each arm, this far from the centre

# ---- Hook wheel: the top layer, for hoops, rings and bracelets ----
HOOK_N, HOOK_W = 24, 3.0        # how many hooks, and how wide each is
HOOK_REACHES = (2.8, 4.8, 7.5, 10.5)            # what the second test piece compares: they stick out 9.5, 11.5, 14 and 17 mm in all
HOOK_ROWS = (5.3, 10.5)          # room on the wheel's hooks, from the rim to the upturned tip: short and long in turn, for two rows of jewellery. They stick out 12 and 17 mm in all
HOOK_DIP, HOOK_DIP_L = 1.0, 6.0          # hollow before the tip of the long hooks: depth and length, for a pair of hoops, so they don't slide back to the rim
HOOK_RIM_R = 82.0               # outside of the rim that carries them; the hooks reach out to the housing's edge
HOOK_BASE, HOOK_TIP = 5.0, 13.5 # height of the part things hang on, and of the upturned tip

# ---- Heights in the housing (z = 0 under its floor) and in the stand ----
LID_Z = FLOOR + DRAWER_H + TOP_GAP
HUB_H = LID_Z + LID_T + 0.4
HOUSE_Z = FOOT_T + GLIDE_H
SEAT_Z = HOUSE_Z + HUB_H + SPIN_GAP     # the next part of the column sits here
TRAVEL = (TIP_X - 2.9) - (BACK_X + MOUTH_L)


def cyl(r, z0, z1):
    return Pos(0, 0, (z0 + z1) / 2) * Cylinder(r, z1 - z0)

def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)

def slab(pts, z0, z1):
    return extrude(Plane.XY.offset(z0) * make_face(Polyline(*pts, close=True)), z1 - z0)

def mirrored(pts):
    """Outline from its +Y half, given from back to front."""
    return pts + [(x, -y) for x, y in reversed(pts)]

def lathe(pts_rz):
    return revolve(Plane.XZ * make_face(Polyline(*pts_rz, close=True)), Axis.Z)


def thread(length, gap=0.0):
    """Right-hand thread from z = 0 up: one turned cross-section, so there is no seam to go wrong."""
    r1, r0 = THREAD_R + gap, THREAD_R - THREAD_DEEP + gap
    flank = 360 * THREAD_DEEP / PITCH
    flat = 180 - flank
    at = lambda r, a: (r * cos(radians(a)), r * sin(radians(a)))
    a = [0, flat, flat + flank, 2 * flat + flank]
    slope = lambda s, ra, rb: Spline(*[at(ra + (rb - ra) * i / 12, s + flank * i / 12) for i in range(13)])
    w = [ThreePointArc(at(r1, a[0]), at(r1, flat / 2), at(r1, a[1])), slope(a[1], r1, r0),
         ThreePointArc(at(r0, a[2]), at(r0, a[2] + flat / 2), at(r0, a[3])), slope(a[3], r0, r1)]
    f = make_face(w)
    return Solid.extrude_linear_with_rotation(f.face(), (0, 0, 0), (0, 0, length), 360 * length / PITCH)

def male():
    r = THREAD_R
    return thread(THREAD_L) & lathe([(0, 0), (r + 1, 0), (r + 1, THREAD_L - 2.4), (r - 1.4, THREAD_L), (0, THREAD_L)])

def female():
    """Cutter for the hole, from its mouth at z = 0 up."""
    r, l = THREAD_R + THREAD_GAP, THREAD_L + 1.5
    c = thread(l, THREAD_GAP)
    c += lathe([(0, -1), (r + 1.2, -1), (r + 0.2, 0), (r + 0.2, 0.8), (r - 1.3, 2.3), (0, 2.3)])
    return c + lathe([(0, l - 0.5), (r - 1.6, l - 0.5), (r - 1.6, l), (2, l + r - 3.6), (0, l + r - 3.6)])


def make_foot():
    f = cyl(FOOT_R, 0, FOOT_T)
    well = cyl(WELL_R1, WELL_BASE, 9) - cyl(WELL_R0, 0, 10)
    c = ARM_W / 2 / sin(radians(30))        # where the sides of two neighbouring arms meet
    well &= slab([(c, 0), (c + 200 * cos(radians(30)), 100), (c + 200 * cos(radians(30)), -100)], WELL_BASE, 9)
    well = fillet(well.edges().filter_by(Axis.Z), 3)
    for i in range(6):
        f -= Rot(0, 0, 30 + 60 * i) * well
    f = f & lathe([(0, 0), (FOOT_R - .5, 0), (FOOT_R, .5), (FOOT_R, FOOT_T - 1), (FOOT_R - 1, FOOT_T), (0, FOOT_T)])
    f += cyl(GLIDE_R1, FOOT_T - 1, HOUSE_Z) - cyl(GLIDE_R0, 0, 9)
    p = POST_R
    if PAD_DEEP:
        for i in range(PAD_N):
            ring = cyl(PAD_D / 2 + PAD_LINE / 2, -1, PAD_DEEP) - cyl(PAD_D / 2 - PAD_LINE / 2, -2, 9)
            f -= Rot(0, 0, 360 / PAD_N * i) * Pos(PAD_AT, 0, 0) * ring
    f += lathe([(0, 0), (p, 0), (p + 2, FOOT_T), (p, FOOT_T + 2), (p, SEAT_Z - .5), (p - .5, SEAT_Z), (0, SEAT_Z)])
    return f + Pos(0, 0, SEAT_Z) * male()


def make_rail(floor=FLOOR):
    """The rail along +X, and the cut that frees its springy end from the floor."""
    w, t, x0, x1 = RAIL_W, TIP_X, PRONG_X0, TIP_X
    b = BUMP_W - w
    rail = slab(mirrored([(HUB_R - 2, w), (t - 3.4 - b / 1.73, w), (t - 3.4, w + b), (t - 2.4, w + b), (t, w - .8)]), 0, floor + RAIL_H)
    gap = box(x0, x1 + 1, -(w - PRONG_T), w - PRONG_T, -1, 9)
    gap += Pos(x0, 0, 0) * cyl(w - PRONG_T, -1, 9)
    cut = box(x0, x1 + 1.6, -w - 2.2, w + 2.2, -1, floor)
    return rail, gap, cut

def make_housing():
    h = cyl(R, 0, FLOOR)
    rail, gap, cut = make_rail()
    for i in range(4):
        q = Rot(0, 0, 90 * i)
        h = h - q * cut + q * (rail - gap)
        h -= q * (gap & box(-9, 99, -9, 9, -1, 9))
    for i in range(4):
        d = box(0, 97, -DIV / 2, DIV / 2, 0, LID_Z + LID_IN) + box(0, R + 1, -DIV / 2, DIV / 2, 0, LID_Z)
        h += Rot(0, 0, 45 + 90 * i) * d
    h &= cyl(R, 0, LID_Z) + cyl(97, 0, LID_Z + LID_IN)
    h += cyl(HUB_R, 0, LID_Z) + cyl(HUB_TOP_R, 0, HUB_H)
    r = POST_R + BORE_GAP
    return h - lathe([(0, -1), (r + 3.2, -1), (r + 3.2, 0), (r, 3.2), (r, HUB_H - .6), (r + .6, HUB_H), (r + .6, HUB_H + 1), (0, HUB_H + 1)])

def lid_body(t=LID_T, rim=RIM_H):
    l = cyl(R, 0, t + rim) - cyl(R - RIM_W, t, 99)
    return l & lathe([(0, 0), (R - .5, 0), (R, .5), (R, t + rim - .8), (R - .8, t + rim), (0, t + rim)])

def make_lid():
    """z = 0 at its underside."""
    l = lid_body()
    l -= cyl(HUB_TOP_R + .25, -1, 99)
    for i in range(4):
        l -= Rot(0, 0, 45 + 90 * i) * box(0, 97.4, -DIV / 2 - .2, DIV / 2 + .2, -1, LID_IN)
    return l


def quarter(inset, back, r, h0, h1, corner):
    """Quarter-circle slab with its sides `inset` from the 45 degree lines."""
    k = inset * sqrt(2)
    s = slab(mirrored([(back, back - k), (200, 200 - k)]), h0, h1) & cyl(r, h0 - 1, h1 + 1)
    return fillet(s.edges().filter_by(Axis.Z), corner)

def make_plain_drawer():
    """No compartments or handle; only for the test slider."""
    side = DIV / 2 + SIDE_GAP
    hole = quarter(side + D_WALL, BACK_X + D_WALL, FRONT_R - D_FRONT, D_FLOOR, DRAWER_H + 5, 4.0)
    return quarter(side, BACK_X, FRONT_R, 0, DRAWER_H, 2.5) - hole - make_groove()

def make_groove(x=BACK_X, c=CLICK_W):
    """What the rail runs in, for a drawer whose back is at x. c: half width of the narrow spot that clicks."""
    m, g, t = MOUTH_W, GROOVE_W, TIP_X - 2.9
    groove = [(x - 1, m + .8), (x + .8, m), (x + MOUTH_L - 1, m), (x + MOUTH_L - 1 + (g - m) / 1.73, g),
              (t - 5.0, g), (t - 3.2, c), (t - 2.6, c), (t - 1.2, g), (t + 5, g)]
    return slab(mirrored(groove), -1, GROOVE_H)


LOW_H, HIGH_H = THIN + LOW_IN, THIN + HIGH_IN
SHELF_Z = LOW_H + TOP_GAP               # above the housing's floor
HIGH_Z = SHELF_Z + SHELF_T
assert HIGH_Z + HIGH_H + TOP_GAP <= LID_Z - FLOOR + .001, "the two drawers are too high for the housing"
LOW_BACK = HUB_R + FRAME_GAP + ARC_T + 0.6
TONGUES = ((34, 44), (76, 86))          # along the frame's sides: they lock the shelf to the frame

def sides(inset, t, r0, r1, z0, z1):
    """Two walls along the sides of the quarter, `inset` from the 45 degree lines."""
    w = box(r0, r1, inset, inset + t, z0, z1)
    return Rot(0, 0, -45) * w + Rot(0, 0, 45) * mirror(w, Plane.XZ)

def make_frame():
    """Stands on the housing's floor and carries the shelf. z = 0 under it."""
    a = DIV / 2 + FRAME_GAP
    r0 = HUB_R + FRAME_GAP
    f = sides(a, FRAME_T, 15, 120, 0, SHELF_Z) & (cyl(FRONT_R, -1, 99) - cyl(r0, -2, 100))
    arc = cyl(r0 + ARC_T, 0, SHELF_Z) - cyl(r0, -1, 99)
    f += arc & slab(mirrored([(0, -a * sqrt(2)), (200, 200 - a * sqrt(2))]), 0, SHELF_Z)
    f -= box(0, 40, -RAIL_W - .8, RAIL_W + .8, -1, RAIL_H + .8)
    for p, q in TONGUES:
        f += sides(a + .4, FRAME_T - .8, p, q, SHELF_Z - .1, SHELF_Z + 1.0)
    return f

def make_shelf():
    """The upper drawer's floor, rail and sides. z = 0 under it."""
    a = DIV / 2 + FRAME_GAP
    top = LID_Z - FLOOR - SHELF_Z - .3
    k = a * sqrt(2)
    s = slab(mirrored([(k, 0), (200, 200 - k)])[:-1], 0, SHELF_T)
    s += sides(a, FRAME_T, 15, 120, 0, top)
    rail, gap, cut = make_rail(SHELF_T)
    s = s - cut + (rail - gap)
    s -= gap
    s = s & (cyl(FRONT_R, -1, 99) - cyl(HUB_R + FRAME_GAP, -2, 100))
    for p, q in TONGUES:
        s -= sides(a + .2, FRAME_T - .4, p - .3, q + .3, -1, 1.3)
    return s

def grid(arcs, angle, z0, z1):
    """Curved walls round the centre, and one wall each side of the middle outside the last of them."""
    t = GRID_T / 2
    g = [cyl(r + t, z0, z1) - cyl(r - t, z0 - 1, z1 + 1) for r in arcs]
    if angle:
        g += [Rot(0, 0, a) * box(arcs[-1], 120, -t, t, z0, z1) for a in (-angle, angle)]
    return sum(g[1:], g[0])

def make_slim(inside, back, fin_y, arcs=(), angle=0, side=DIV / 2 + FRAME_GAP + FRAME_T + SIDE_GAP, fin_h=None, click=CLICK_W):
    """A drawer with a floor that is thick only over the rail, where the splitter stands."""
    h = THIN + inside
    d = quarter(side, back, FRONT_R, 0, h, 2.5)
    half = quarter(side + D_WALL, back + D_WALL, FRONT_R - D_FRONT, THIN, h + 5, 4.0) & box(0, 200, SPLIT_T / 2, 200, 0, 99)
    half = fillet(half.edges().filter_by(Axis.Z).filter_by(lambda e: abs(e.center().Y - SPLIT_T / 2) < .01), 3.0)
    w, z = GROOVE_W + 1.4, GROOVE_H + 1.0
    half -= extrude(Plane.YZ * make_face(Polyline((-1, 0), (w + z, 0), (w, z), (-1, z), close=True)), 200)
    half += mirror(half, Plane.XZ)
    d -= half
    if GRID_T and arcs:
        d += grid(arcs, angle, THIN, h) & half
    x = sqrt(FRONT_R**2 - fin_y**2)
    fin = box(x - D_FRONT + .4, x + FIN_L, fin_y - FIN_T / 2, fin_y + FIN_T / 2, 0, fin_h or h)
    fin = fillet(fin.edges().filter_by(Axis.Z).group_by(Axis.X)[-1], 1.5)
    d += fin
    return d - make_groove(back, click)

def make_drawer():
    """The tall drawer, shut, z = 0 under it: the lower double drawer's compartments and handle at the full height."""
    return make_slim(DRAWER_H - THIN, BACK_X, FIN_Y, RING_R, side=DIV / 2 + SIDE_GAP, fin_h=LOW_H)

def make_double():
    """The four parts, each in its place above the housing's floor."""
    return {"double_frame": make_frame(), "double_shelf": Pos(0, 0, SHELF_Z) * make_shelf(),
            "double_low": make_slim(LOW_IN, LOW_BACK, FIN_Y, RING_R),
            "double_high": Pos(0, 0, HIGH_Z) * make_slim(HIGH_IN, BACK_X, HIGH_FIN_Y, NECK_R, NECK_A)}


def make_tray():
    """Fixed upper tray, on the same frame as the shelf. z = 0 under it. Its walls end level with the tall drawer, close
    under the still cover, so it can't lift far enough to let the lower drawer jump its rail."""
    a, h = DIV / 2 + FRAME_GAP, TALL_H - SHELF_Z
    t = quarter(a, BACK_X, FRONT_R, 0, h, 2.5)
    c = quarter(a + TRAY_WALL, BACK_X + TRAY_WALL, FRONT_R - D_FRONT, TRAY_FLOOR, h + 5, 4.0) - box(0, 200, -SPLIT_T / 2, SPLIT_T / 2, 0, 99)
    if GRID_T:
        c -= grid(NECK_R, NECK_A, 0, 99)
    t -= fillet(c.edges().group_by(Axis.Z)[0], SCOOP)
    for p, q in TONGUES:
        t -= sides(a + .2, FRAME_T - .4, p - .3, q + .3, -1, 1.3)
    return t

def make_tall_drawer(click=TALL_CLICK_W):
    """The tall drawer for the still cover, shut, z = 0 under it."""
    return make_slim(TALL_H - THIN, BACK_X, FIN_Y, RING_R, side=DIV / 2 + SIDE_GAP, fin_h=LOW_H, click=click)

def make_click_test():
    """Strips from the middle of the tall drawer, with its handle, to slide on the housing's own rail. One dot: TALL_CLICKS[0], two dots: the other."""
    out = []
    for i, c in enumerate(TALL_CLICKS):
        t = make_tall_drawer(c) & (box(0, R, -11, 11, -1, 6) + box(FRONT_R - D_FRONT - 1, 130, -11, 11, -1, LOW_H))
        for k in range(i + 1):
            t -= Pos(84 - 5 * k, 8.3, 0) * cyl(1.3, -1, 99)
        out.append(Pos(0, 30 * i, 0) * t)
    return Compound(children=out)

def still_body():
    """The whole round cover, z = 0 at the plate's underside. The ring at the centre is higher, to clear the housing's hub."""
    a, t, h = SEAT_Z - HOUSE_Z - STILL_Z, STILL_T, STILL_T + STILL_RIM
    b, k = a + STILL_CLAMP, HUB_TOP_R + .6
    return lathe([(THREAD_R + .4, a), (POST_R + .6, a), (POST_R + .6, a + .2), (k, a + .2), (k, 0), (R - .5, 0), (R, .5), (R, h - .8), (R - .8, h),
                  (R - RIM_W, h), (R - RIM_W, t), (HUB_R + .2, t), (HUB_R + .2, b), (THREAD_R + .4, b)])

def beyond(pts, r=0):
    """The front quarter past an outline (inset from the 45 degree lines, height), and at least r from the centre."""
    p = extrude(Plane.YZ.offset(-150) * make_face(Polyline(*pts, (300, 9), (300, -1), close=True)), 300)
    q = (Rot(0, 0, -45) * p) & (Rot(0, 0, 45) * mirror(p, Plane.XZ)) & box(0, 200, -200, 200, -2, 10)
    return q - cyl(r, -3, 11) if r else q

def make_still_cover(support=False):
    """Three quarters in one piece. The edges of its opening slope, and the lift-out quarter rests on them.
    support: with the small loose piece printed under the raised ring; it falls out or peels off afterwards."""
    t, n, s, h, edge = STILL_T, STILL_NOSE, STILL_STOP, STILL_STOP_H, R - RIM_W - 1
    under = lambda s: [(s + t - 2 * n, -1), (s + t - 2 * n, 0), (s + t - n, n)]
    gap = beyond([*under(0), (0, t), (0, 9)], HUB_R + .2) & cyl(edge, -2, 10)
    gap += beyond([*under(s), (s + t - h, h), (t - h, h), (0, t), (0, 9)], edge)
    c = still_body() - gap
    if support:
        a = SEAT_Z - HOUSE_Z - STILL_Z
        p = cyl(HUB_TOP_R - .1, 0, .4)
        for r, h in ((10.6, a - .2), (11.6, a - .2), (12.5, a - .2), (13.7, a), (14.8, a), (15.9, a), (16.9, a)):
            p += cyl(r, 0, h) - cyl(r - .5, -1, 9)
        for i in range(6):
            p += Rot(0, 0, 60 * i) * box(10.2, 16.6, -.25, .25, 0, a - .4)
        c = Compound(children=[c, p - cyl(THREAD_R + .8, -1, 9)])
    return c

def make_still_front():
    """The quarter that lifts out. Raise it 2.5 mm and pull it towards you."""
    t, g, edge, top = STILL_T, STILL_PLAY, R - RIM_W - 1, STILL_T + STILL_RIM
    s, h = STILL_STOP + STILL_T - STILL_STOP_H + STILL_PLAY, STILL_STOP_H
    b = still_body() - cyl(HUB_R + .6, -2, 10)
    c = b & cyl(edge - .2, -2, 10) & beyond([(t + 1 + g, -1), (.6 + g, t - .6), (.6 + g, 9)])
    c += b & beyond([(s + h + 1, -1), (s, h), (s, h + .2), (s + h + .2 - top, top), (s + h + .2 - top, 9)]) - cyl(edge - .3, -2, 10)
    tab = box(R - 4, R + TAB_L, -TAB_W / 2, TAB_W / 2, 0, t)
    return c + fillet(tab.edges().filter_by(Axis.Z).group_by(Axis.X)[-1], 4.0) - (cyl(R - RIM_W, t, 9))


def make_fixed():
    """The fixed-tray version, each part in its place above the housing's floor."""
    d = make_double()
    return {"double_frame": d["double_frame"], "double_low": d["double_low"],
            "double_tray": Pos(0, 0, SHELF_Z) * make_tray()}


def make_whole():
    """The drawer layer: three quarters with a fixed tray over a ring drawer, one with a tall drawer, and the still cover,
    with its lift-out quarter over quarter 0. (part, quarter) -> shape. The cap is where the column goes."""
    up, still = HOUSE_Z + FLOOR, Pos(0, 0, HOUSE_Z + STILL_Z)
    w = {("foot", 0): make_foot(), ("housing", 0): Pos(0, 0, HOUSE_Z) * make_housing(), ("cap", 0): Pos(0, 0, SEAT_Z + STILL_CLAMP) * Rot(0, 0, CLAMP_TURN) * make_cap(),
         ("tall_drawer", 3): Rot(0, 0, 270) * Pos(0, 0, up) * make_tall_drawer(), ("still_cover", 0): still * make_still_cover(), ("still_front", 0): still * make_still_front()}
    f = make_fixed()
    return w | {(k, i): Rot(0, 0, 90 * i) * Pos(0, 0, up) * v for i in range(3) for k, v in f.items()}


def necklace():
    """A beaded chain with a drop pendant, about 21 x 21 mm. Every line is at least 1.2 wide, so it prints clearly."""
    chain = Spline(*[(9.3 * cos(pi * (1 + i / 12)), 9.2 + 13.2 * sin(pi * (1 + i / 12))) for i in range(13)])
    s = trace(chain, line_width=1.2)
    s += [Pos(chain @ (i / 12)) * Circle(1.35) for i in range(13) if i != 6]
    y, r = -7.7, 2.7        # the drop: a circle, and a tip that touches the chain
    return s + Pos(0, y) * Circle(r) + make_face(Polyline((0, -3.6), (-r * .87, y + r * .5), (r * .87, y + r * .5), close=True))

SYMBOLS = {"necklace": necklace}

def engrave(drawer, label):
    """The label on the front, the same depth all the way round the curve. Symbols go to one side."""
    symbol = label in SYMBOLS
    t = SYMBOLS[label]() if symbol else Text(label, font_size=LABEL_SIZE, font_style=FontStyle.BOLD, align=(Align.CENTER, Align.CENTER))
    t = extrude(Plane((FRONT_R + 1, 0, DRAWER_H / 2 if symbol else LABEL_Z), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * t, -6)
    t = Rot(0, 0, -SYMBOL_ANGLE if symbol else 0) * t
    return drawer - (t - cyl(FRONT_R - LABEL_DEEP, -1, 40))


def make_cap():
    """Screws onto the post and holds the layer down; later it becomes the top of the stand."""
    r, t, h = FLANGE_R, FLANGE_T, 28.0
    c = lathe([(0, 0), (r - .6, 0), (r, .6), (r, t - 1), (r - 1, t), (POST_R + 3, t), (POST_R, t + 3), (POST_R, h - 4), (POST_R - 4, h), (0, h)])
    for i in range(10):
        c -= Rot(0, 0, 36 * i) * Pos(POST_R + 1.4, 0, 0) * cyl(2.4, t + 3, h + 1)
    return c - female()


def make_column(h=COLUMN_H):
    """Screws onto the post in place of the cap. z = 0 where it sits; its top is the same collar and thread, for the next part."""
    p, f, top = POST_R, FLANGE_R, h + WHEEL_H + SPIN_GAP
    c = lathe([(0, 0), (f - .6, 0), (f, .6), (f, 3), (p, f - p + 3), (p, h - 26), (p + 1, h - 16), (p + 4, h - 7), (f, h - 1), (f, h),
               (p, h), (p, top - .5), (p - .5, top), (0, top)])
    return c - female() + Pos(0, 0, top) * male()

def make_test_column(h=TEST_COLUMN_H):
    """A light, quick column for trying out a height; carries the real wheel and cap. Two halves that screw together:
    printed side by side they take half as long, because the printer waits about 12 s on every layer of a small part."""
    p, f, j, top = POST_R, FLANGE_R, POST_R + 3, h + WHEEL_H + SPIN_GAP
    m = top / 2                      # height of the joint
    foot = lathe([(0, 0), (f - .6, 0), (f, .6), (f, 2), (p, f - p + 2), (p, m - 6), (j, m - 3), (j, m - .5), (j - .5, m), (0, m)])
    head = lathe([(0, 0), (j - .6, 0), (j, .6), (j, 3), (p, 6), (p, h - m - 13), (f, h - m - 1), (f, h - m), (p, h - m), (p, top - m - .5), (p - .5, top - m), (0, top - m)])
    return {"foot": foot - female() + Pos(0, 0, m) * male(), "head": Pos(0, 0, m) * (head - female() + Pos(0, 0, top - m) * male())}

def make_wheel():
    """Turns on the column's collar. z = 0 at its underside, on the ledge."""
    r, h, e = WHEEL_R, WHEEL_H, .5
    ring = lambda a, b: lathe([(a + e, 0), (b - e, 0), (b, e), (b, h - e), (b - e, h), (a + e, h), (a, h - e), (a, e)])
    w = ring(r - WHEEL_RIM, r) + ring(POST_R + BORE_GAP, WHEEL_HUB)
    slot = lambda x0, x1: box(x0, x1, -SLOT_W / 2, SLOT_W / 2, h - SLOT_DEEP, h + 1)
    arm = box(WHEEL_HUB - 1.5, r - WHEEL_RIM + 1, -WHEEL_ARM_W / 2, WHEEL_ARM_W / 2, 0, h)
    for x in ARM_SLOTS:
        arm -= box(x - SLOT_W / 2, x + SLOT_W / 2, -9, 9, h - SLOT_DEEP, h + 1)
    for i in range(SLOT_N):
        w -= Rot(0, 0, 360 / SLOT_N * (i + .5)) * slot(r - WHEEL_RIM - 1, r + 1)
    for i in range(WHEEL_ARMS):
        w += Rot(0, 0, 360 / WHEEL_ARMS * i) * arm
    return w

def make_hook(w=HOOK_W, reach=HOOK_ROWS[1], dip=0):
    """One hook along +X, with rounded edges, so it can't scratch. dip: depth of the hollow before the tip."""
    b, t, r = HOOK_BASE, HOOK_TIP, HOOK_RIM_R
    q = r + reach
    foot = [(q, b), (r - 2, b)]
    if dip:
        foot = [(q - dip * 4 / (t - b), b - dip), (q - HOOK_DIP_L, b - dip), (q - HOOK_DIP_L - dip, b), (r - 2, b)]
    f = make_face(Polyline((r - 2, 0), (q + 2, 0), (q + 7, t - 1.5), (q + 4, t), *foot, close=True))
    f = fillet([v for v in f.vertices() if v.X > q - 1.5 and v.Y > 1], 1.2)
    if dip:
        f = fillet([v for v in f.vertices() if q - HOOK_DIP_L - dip - .1 < v.X < q - HOOK_DIP_L + .1 and v.Y > 1], 1.0)
    h = extrude(Plane.XZ * f, w / 2, both=True)
    return fillet([e for e in h.edges() if abs(abs(e.center().Y) - w / 2) < .01 and e.center().X > r - 1 and e.center().Z > .1], .8)

def make_hook_wheel():
    """Turns on the third column's collar like the other wheels. z = 0 at its underside."""
    o, h, e = HOOK_RIM_R, WHEEL_H, .5
    ring = lambda a, b: lathe([(a + e, 0), (b - e, 0), (b, e), (b, h - e), (b - e, h), (a + e, h), (a, h - e), (a, e)])
    w = ring(o - WHEEL_RIM, o) + ring(POST_R + BORE_GAP, WHEEL_HUB)
    for i in range(WHEEL_ARMS):
        a = box(WHEEL_HUB - 1.5, o - 1, -WHEEL_ARM_W / 2, WHEEL_ARM_W / 2, 0, h)
        for x in ARM_SLOTS[:-1]:
            a -= box(x - SLOT_W / 2, x + SLOT_W / 2, -9, 9, h - SLOT_DEEP, h + 1)
        w += Rot(0, 0, 360 / WHEEL_ARMS * i) * a
    for i in range(HOOK_N):
        w += Rot(0, 0, 360 / HOOK_N * (i + .5)) * make_hook(HOOK_W, HOOK_ROWS[i % 2], HOOK_DIP * (i % 2))
    return w

def make_hook_test():
    """A piece of the rim with three hooks, 3, 4 and 5 mm wide."""
    o, a = HOOK_RIM_R, 360 / HOOK_N
    t = (cyl(o, 0, WHEEL_H) - cyl(o - WHEEL_RIM, -1, 99)) & slab([(0, 0), (200, -200 * tan(radians(a * 1.4))), (200, 200 * tan(radians(a * 1.4)))], 0, WHEEL_H)
    for i, w in enumerate((3.0, 4.0, 5.0)):
        t += Rot(0, 0, a * (i - 1)) * make_hook(w)
    return t

def rim_piece(reaches, n, dots=(), dip=0):
    """A piece of a rim with n hooks: one hook for each reach, and round dots on the rim at these angles.
    dip: for the long hooks."""
    o, a, e = HOOK_RIM_R, 360 / n, (len(reaches) - 1) / 2
    k = tan(radians(a * e + 6))
    t = (cyl(o, 0, WHEEL_H) - cyl(o - WHEEL_RIM, -1, 99)) & slab([(0, 0), (200, -200 * k), (200, 200 * k)], 0, WHEEL_H)
    for i, g in enumerate(reaches):
        t += Rot(0, 0, a * (i - e)) * make_hook(HOOK_W, g, dip * (g == HOOK_ROWS[1]))
    for d in dots:
        t -= Rot(0, 0, d) * Pos(o - WHEEL_RIM / 2, 0, 0) * cyl(.9, WHEEL_H - .8, 99)
    return t

def make_reach_test():
    """A hook for each reach, and as many dots on the rim as its place in the row."""
    a, e = 360 / HOOK_N, (len(HOOK_REACHES) - 1) / 2
    return rim_piece(HOOK_REACHES, HOOK_N, [a * (i - e) + 2.2 * (j - i / 2) for i in range(len(HOOK_REACHES)) for j in range(i + 1)])

def make_rows_test():
    """Short and long hooks in turn, for two rows of jewellery. One dot: spaced for 24 hooks. Two dots: for 30."""
    p = [drop(rim_piece(HOOK_ROWS * 2, n, d)) for n, d in ((24, [0]), (30, [-1.1, 1.1]))]
    return Compound(children=[p[0], Pos(p[0].bounding_box().size.X + 8, 0, 0) * p[1]])

def make_slot_test():
    """A piece of the rim and an arm. From the end without the arm: three notches each of 2.0, 2.6 and 3.2 mm."""
    a, h = 360 / SLOT_N, WHEEL_H
    t = (cyl(WHEEL_R, 0, h) - cyl(WHEEL_R - WHEEL_RIM, -1, h + 1)) & slab([(0, 0), (200, -200 * tan(radians(a * 5))), (200, 200 * tan(radians(a * 5)))], 0, h)
    for i, w in enumerate((2.0,) * 3 + (2.6,) * 3 + (3.2,) * 3):
        t -= Rot(0, 0, a * (i - 4)) * box(80, 99, -w / 2, w / 2, h - SLOT_DEEP, h + 1)
    arm = box(64, WHEEL_R - WHEEL_RIM + 1, -WHEEL_ARM_W / 2, WHEEL_ARM_W / 2, 0, h)
    for x, w in ((68, 2.0), (75, 2.6), (82, 3.2)):
        arm -= box(x - w / 2, x + w / 2, -9, 9, h - SLOT_DEEP, h + 1)
    return t + Rot(0, 0, a * 4.5) * arm


def make_tests():
    """Small pieces that check every fit: collar, thread, rail, click and stop."""
    h, w = 8.0, 14.5        # a low drawer in a narrow housing, with a roof where the lid would be
    top = FLOOR + h + TOP_GAP + 1.6
    house = make_housing() & (box(-21, R, -w, w, -1, FLOOR + RAIL_H) + cyl(HUB_R, -1, top))
    for x0, x1 in ((26, 38), (62, 97)):         # open in between, to watch the springy end
        house += box(x0, x1, -w, w, 0.5, top) - box(x0 - 1, x1 + 1, -w + 2.5, w - 2.5, 0, top - 1.6)
    draw = make_plain_drawer() & box(0, R, -11, 11, -1, h)
    draw += box(BACK_X + 1, FRONT_R - 1, -11, 11, GROOVE_H + .5, h) + box(FRONT_R - 2, FRONT_R + 14, -8, 8, 0, h)
    post = make_foot() & cyl(POST_R, SEAT_Z - 14, SEAT_Z + 50)
    return {"TEST_rail": house, "TEST_slider": draw, "TEST_post": post, "TEST_notches": make_slot_test()}


def drop(p):
    b = p.bounding_box()
    return Pos(-b.min.X, -b.min.Y, -b.min.Z) * p

def placed(open_by=(0, 0, 0, 0)):
    """The whole layer; open_by moves each drawer out."""
    p = {"foot": make_foot(), "housing": Pos(0, 0, HOUSE_Z) * make_housing(), "lid": Pos(0, 0, HOUSE_Z + LID_Z) * make_lid(),
         "cap": Pos(0, 0, SEAT_Z) * make_cap()}
    d = make_drawer()
    for i, s in enumerate(open_by):
        p[f"drawer{i + 1}"] = Rot(0, 0, 90 * i) * Pos(s, 0, HOUSE_Z + FLOOR) * (engrave(d, LABELS[i]) if i < len(LABELS) else d)
    return p

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    only = sys.argv[1:]             # e.g. double_low; nothing = build everything
    parts = {}
    if not only or any(k.startswith("drawer") for k in only):
        parts["drawer"] = make_drawer()
        parts |= {f"drawer_{c}": engrave(parts["drawer"], c) for c in LABELS}
    if not only or not all(k.startswith("drawer") for k in only):
        parts |= {"foot": make_foot(), "housing": make_housing(), "lid": make_lid(), "cap": make_cap(), **make_tests(), **make_double(), **make_fixed(), "tall_drawer": make_tall_drawer(), "still_cover": make_still_cover(True), "still_front": make_still_front(), "column_1_100mm": make_column(), "column_2_70mm": make_column(COLUMN_2_H), "column_3": make_column(COLUMN_3_H), "hook_wheel": make_hook_wheel(), "TEST_hooks": make_hook_test(), "TEST_hook_reach": make_reach_test(), "TEST_hook_rows": make_rows_test(), "TEST_click": make_click_test(), "TEST_hook_dip": rim_piece(HOOK_ROWS, HOOK_N, dip=HOOK_DIP), "TEST_column_100mm": Compound(children=[Pos(48 * i, 0, 0) * drop(v) for i, v in enumerate(make_test_column().values())]), "wheel_1": make_wheel()}
    for k, v in parts.items():
        if only and k not in only: continue
        v = drop(v)
        fine = k in ("foot", "cap", "TEST_post", "column_1_100mm", "column_2_70mm", "column_3", "TEST_column_100mm")        # a coarser mesh leaves little steps on the threads
        export_stl(v, str(OUT / f"{k}.stl"), tolerance=0.002 if fine else 0.02, angular_tolerance=0.1 if fine else 0.15)
        s = v.bounding_box().size
        print(f"{k:12s} {s.X:6.1f} x {s.Y:6.1f} x {s.Z:5.1f}  {v.volume / 1000:6.1f} cm3  solids {len(v.solids())}")
    print(f"housing turns between z {HOUSE_Z} and {SEAT_Z}; drawers open {TRAVEL:.0f} mm")
    if not only: export_step(Compound(children=[Compound(label=k, children=[v]) for k, v in placed().items()]), str(HERE / "assembly.step"))
