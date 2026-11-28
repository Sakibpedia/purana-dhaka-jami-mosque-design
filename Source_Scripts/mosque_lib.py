"""Shared parameters, helpers and Qibla geometry for the Purana Dhaka mosque design."""
import math
import os
import sys

sys.path.insert(0, r"E:\CAD_Tools\pylibs")
import ezdxf

OUT = r"F:\zzz\58\Mosque_Purana_Dhaka"
os.makedirs(OUT, exist_ok=True)

# ---- True Qibla from Dhaka to Makkah (great-circle initial bearing) ----
LAT1, LON1 = math.radians(23.70), math.radians(90.375)   # Dhaka
LAT2, LON2 = math.radians(21.4167), math.radians(39.8167)  # Makkah
dL = LON2 - LON1
_y = math.sin(dL) * math.cos(LAT2)
_x = math.cos(LAT1) * math.sin(LAT2) - math.sin(LAT1) * math.cos(LAT2) * math.cos(dL)
QIBLA_DEG = (math.degrees(math.atan2(_y, _x)) + 360) % 360   # ~277.6 deg from true north
TH = math.radians(QIBLA_DEG)
U = (math.sin(TH), math.cos(TH))        # local +u points toward Makkah
V = (-math.cos(TH), math.sin(TH))       # local +v is 90 deg CCW from +u
SITE_ORIGIN = (29.0, 17.0)              # local (0,0) in site coordinates
SITE_W, SITE_D = 44.0, 34.0


def W(u, v):
    """Local (u,v) -> site (east, north) coordinates."""
    return (SITE_ORIGIN[0] + U[0] * u + V[0] * v,
            SITE_ORIGIN[1] + U[1] * u + V[1] * v)


def north_in_local():
    """Unit vector of true north expressed in local (u,v) axes."""
    return (math.cos(TH), math.sin(TH))


LAYERS = [
    ("WALL", 7), ("WALL2", 8), ("COLUMN", 1), ("DOOR", 3), ("WINDOW", 4),
    ("DIM", 8), ("TEXT", 7), ("GRID", 5), ("CENTER", 6), ("NORTH", 7),
    ("SITE", 8), ("WATER", 5), ("FURN", 8), ("STRUCT", 1), ("HIDDEN", 9),
    ("TITLE", 7), ("ELEV", 7), ("DETAIL", 7),
]


def newdoc():
    doc = ezdxf.new("R2010", setup=True)
    doc.header["$INSUNITS"] = 6  # metres
    doc.header["$LUNITS"] = 2
    doc.header["$LUPREC"] = 2
    existing = {l.dxf.name for l in doc.layers}
    for name, color in LAYERS:
        if name not in existing:
            doc.layers.add(name, color=color)
    return doc, doc.modelspace()


def save(doc, fname):
    path = os.path.join(OUT, fname)
    doc.saveas(path)
    print("DXF:", path)
    return path


def ln(m, p1, p2, layer="WALL", linetype=None):
    d = {"layer": layer}
    if linetype:
        d["linetype"] = linetype
    m.add_line(p1, p2, dxfattribs=d)


def pl(m, pts, layer="WALL", close=False, linetype=None):
    d = {"layer": layer}
    if linetype:
        d["linetype"] = linetype
    m.add_lwpolyline(pts, close=close, dxfattribs=d)


def box(m, x0, y0, x1, y1, layer="WALL"):
    pl(m, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], layer, close=True)


def ci(m, cx, cy, r, layer="WALL"):
    m.add_circle((cx, cy), r, dxfattribs={"layer": layer})


def ar(m, cx, cy, r, a1, a2, layer="WALL"):
    m.add_arc((cx, cy), r, a1, a2, dxfattribs={"layer": layer})


def tx(m, x, y, s, h=0.35, layer="TEXT", rot=0):
    m.add_text(s, height=h, dxfattribs={"layer": layer, "insert": (x, y),
                                        "rotation": rot})


def arrow(m, x0, y0, x1, y1, layer="NORTH", head=0.55):
    ln(m, (x0, y0), (x1, y1), layer)
    ang = math.atan2(y1 - y0, x1 - x0)
    for a in (ang + 2.6, ang - 2.6):
        ln(m, (x1, y1), (x1 + head * math.cos(a), y1 + head * math.sin(a)), layer)


def north_arrow(m, x, y, scale=1.0, layer="NORTH"):
    nu, nv = north_in_local()
    arrow(m, x, y, x + 2.5 * scale * nu, y + 2.5 * scale * nv, layer)
    tx(m, x - 0.3, y + 2.7 * scale, "N", 0.5, layer)


def qibla_arrow(m, x, y, length=4.0, layer="NORTH"):
    arrow(m, x, y, x + length, y, layer)
    tx(m, x + 0.2, y + 0.45, "QIBLA %.1f deg" % QIBLA_DEG, 0.32, layer)


def dim(m, x1, x2, y, text, ext_y, layer="DIM", h=0.35):
    """Horizontal dimension line with extension lines, arrowheads and text."""
    ln(m, (x1, ext_y), (x1, y + (0.3 if y > ext_y else -0.3)), layer)
    ln(m, (x2, ext_y), (x2, y + (0.3 if y > ext_y else -0.3)), layer)
    ln(m, (x1, y), (x2, y), layer)
    s = 1 if x2 > x1 else -1
    for xx, dr in ((x1, s), (x2, -s)):
        ln(m, (xx, y), (xx + 0.45 * dr, y + 0.14), layer)
        ln(m, (xx, y), (xx + 0.45 * dr, y - 0.14), layer)
    tx(m, (x1 + x2) / 2 - len(text) * h * 0.28, y + 0.18, text, h, layer)


def dimv(m, x, y1, y2, text, ext_x, layer="DIM", h=0.35):
    """Vertical dimension line."""
    ln(m, (ext_x, y1), (x + (0.3 if x > ext_x else -0.3), y1), layer)
    ln(m, (ext_x, y2), (x + (0.3 if x > ext_x else -0.3), y2), layer)
    ln(m, (x, y1), (x, y2), layer)
    s = 1 if y2 > y1 else -1
    for yy, dr in ((y1, s), (y2, -s)):
        ln(m, (x, yy), (x + 0.14, yy + 0.45 * dr), layer)
        ln(m, (x, yy), (x - 0.14, yy + 0.45 * dr), layer)
    tx(m, x + 0.22, (y1 + y2) / 2, text, h, layer, 90)


def wall(m, a, b, thick, openings=None, layer="WALL", door=False, window=False):
    """Wall segment between a,b with openings given as distance ranges along the wall."""
    openings = openings or []
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    nx, ny = -uy, ux
    cuts = [0.0] + [v for op in sorted(openings) for v in op] + [length]
    for i in range(0, len(cuts) - 1, 2):
        t0, t1 = cuts[i], cuts[i + 1]
        if t1 - t0 < 0.001:
            continue
        p0 = (a[0] + ux * t0, a[1] + uy * t0)
        p1 = (a[0] + ux * t1, a[1] + uy * t1)
        o = thick / 2
        for sgn in (1, -1):
            ln(m, (p0[0] + sgn * nx * o, p0[1] + sgn * ny * o),
               (p1[0] + sgn * nx * o, p1[1] + sgn * ny * o), layer)
    for t0, t1 in sorted(openings):
        p0 = (a[0] + ux * t0, a[1] + uy * t0)
        p1 = (a[0] + ux * t1, a[1] + uy * t1)
        o = thick / 2
        ln(m, (p0[0] + nx * o, p0[1] + ny * o),
           (p0[0] - nx * o, p0[1] - ny * o), layer)
        ln(m, (p1[0] + nx * o, p1[1] + ny * o),
           (p1[0] - nx * o, p1[1] - ny * o), layer)
        if door:
            w = t1 - t0
            ar(m, p0[0], p0[1], w, 0, 90 if ny >= 0 else -90, "DOOR")
            ln(m, p0, (p0[0] + nx * w, p0[1] + ny * w), "DOOR")
        if window:
            ln(m, (p0[0] + nx * o, p0[1] + ny * o),
               (p1[0] - nx * o, p1[1] - ny * o), "WINDOW")
            ln(m, (p0[0] - nx * o, p0[1] - ny * o),
               (p1[0] + nx * o, p1[1] + ny * o), "WINDOW")


def column(m, x, y, size=0.45, layer="COLUMN"):
    box(m, x - size / 2, y - size / 2, x + size / 2, y + size / 2, layer)


def titleblock(m, x, y, title, scale, sheet, subtitle="PURANA DHAKA JAMI MOSQUE"):
    w, h = 13.0, 2.6
    box(m, x, y, x + w, y + h, "TITLE")
    ln(m, (x, y + 1.55), (x + w, y + 1.55), "TITLE")
    ln(m, (x, y + 0.8), (x + w, y + 0.8), "TITLE")
    ln(m, (x + 8.2, y), (x + 8.2, y + 1.55), "TITLE")
    tx(m, x + 0.25, y + 1.85, subtitle, 0.42, "TITLE")
    tx(m, x + 0.25, y + 1.05, title, 0.4, "TITLE")
    tx(m, x + 0.25, y + 0.25, "Designer: S M Nazmuz Sakib | CAD-assisted concept | metres",
       0.22, "TITLE")
    tx(m, x + 8.45, y + 1.05, "SCALE " + scale, 0.3, "TITLE")
    tx(m, x + 8.45, y + 0.25, "SHEET " + sheet, 0.3, "TITLE")


def note_block(m, x, y, lines, h=0.28, layer="TEXT", gap=0.42):
    for i, s in enumerate(lines):
        tx(m, x, y - i * gap, s, h, layer)


# Key dimensions (metres)
COURT_U0, COURT_U1 = -6.0, 8.0
COURT_V0, COURT_V1 = -8.0, 8.0
HALL_U0, HALL_U1 = 8.0, 22.0
HALL_V0, HALL_V1 = -8.0, 8.0
COL_US = (12.5, 16.5, 20.5)
COL_VS = (-4.5, 4.5)
DOME_C = (18.0, 0.0)
DOME_R = 3.60
MINARET_C = (-7.0, 9.5)
PLINTH = 0.60
HALL_FLOOR = 0.75
GALLERY_LEVEL = 3.60
ROOF_TOP = 5.55
DOME_SPRING = 6.90
DOME_CROWN = 11.40
MINARET_HEIGHT = 27.0
