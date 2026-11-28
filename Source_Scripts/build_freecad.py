"""Build the 3D model inside FreeCAD (run with FreeCADCmd)."""
import FreeCAD as App
import Part
import math
import os

OUT = r"F:\zzz\58\Mosque_Purana_Dhaka"
QIBLA = 277.66
COL_US = (12.5, 16.5, 20.5)
COL_VS = (-4.5, 4.5)
DOME_C = (18.0, 0.0)
DOME_R = 3.6
MINARET_C = (-7.0, 9.5)

doc = App.newDocument("PuranaDhakaJamiMosque")
groups = {}
for g in ("Site", "Courtyard", "PrayerHall", "Structure", "Domes", "Minaret", "Ancillary"):
    groups[g] = doc.addObject("App::DocumentObjectGroup", g)


def add(name, shape, group):
    o = doc.addObject("Part::Feature", name)
    o.Shape = shape
    groups[group].addObject(o)
    return o


def box(name, x0, y0, z0, x1, y1, z1, group):
    return add(name, Part.makeBox(x1-x0, y1-y0, z1-z0, App.Vector(x0, y0, z0)), group)


def cyl(name, x, y, z0, z1, r, group):
    return add(name, Part.makeCylinder(r, z1-z0, App.Vector(x, y, z0)), group)


def dome(name, x, y, z0, r, rise, group):
    sh = Part.makeSphere(r, App.Vector(x, y, z0), App.Vector(0, 0, 1), 0, 90, 360)
    m = App.Matrix()
    m.A33 = rise / r
    sh = sh.transformGeometry(m)
    return add(name, sh, group)


# Site ground (local axes; +u points to Makkah)
box("SiteGround", -18, -18, -0.15, 26, 18, 0, "Site")

# Courtyard
box("CourtyardPaving", -6, -8, 0, 8, 8, 0.15, "Courtyard")
box("Fountain", 1-1.5, -1.5, 0.15, 1+1.5, 1.5, 0.35, "Courtyard")
box("WuduBlock", -5, 4.5, 0, 0, 8, 2.8, "Ancillary")
box("ToiletBlock", -5, -8, 0, -1, -5, 2.8, "Ancillary")
box("GuardRoom", -10, -7, 0, -7, -4.5, 2.8, "Ancillary")
box("WomensStair", 8, 8.25, 0, 12, 10.75, 3.6, "Ancillary")

# Boundary wall
for nm, (a, b) in [
    ("BoundarySouth", ((-10, -12), (24, -11.75))),
    ("BoundaryNorth", ((-10, 11.75), (24, 12))),
    ("BoundaryEast", ((-10, -12), (-9.75, 12))),
    ("BoundaryWest", ((23.75, -12), (24, 12))),
]:
    box(nm, min(a[0], b[0]), min(a[1], b[1]), 0,
        max(a[0], b[0]), max(a[1], b[1]), 2.8, "Site")

# Prayer hall floor, plinth and roof
box("HallFloor", 8, -8, 0, 22, 8, 0.75, "PrayerHall")
box("GallerySlab", 8.375, -7.625, 3.45, 12.5, 7.625, 3.6, "PrayerHall")
for nm, a, b in [
    ("RoofAbuQibla", (8, -8), (14.4, 8)),
    ("RoofSideSouth", (14.4, -8), (21.6, -3.6)),
    ("RoofSideNorth", (14.4, 3.6), (21.6, 8)),
    ("RoofQiblaStrip", (21.6, -8), (22, 8)),
]:
    box(nm, a[0], a[1], 5.4, b[0], b[1], 5.55, "PrayerHall")

# Hall walls (entrance wall split at three doors)
for i, (a, b) in enumerate([(-8, -4.5), (-2.9, -0.8), (0.8, 2.9), (4.5, 8)]):
    box("EntranceWall%d" % i, 7.8125, a, 0.75, 8.1875, b, 5.4, "PrayerHall")
box("QiblaWall", 21.6, -8, 0.75, 22, 8, 5.4, "PrayerHall")
box("SouthWall", 8, -8, 0.75, 8.375, 8, 5.4, "PrayerHall")
box("NorthWall", 8, 7.625, 0.75, 22, 8, 5.4, "PrayerHall")
box("MihrabNiche", 21.6, -1.25, 0.75, 22.85, 1.25, 4.8, "PrayerHall")
box("Minbar", 19.3, -4.4, 0.75, 21.6, -2.9, 2.6, "PrayerHall")

# Columns + footings
for u in COL_US:
    for v in COL_VS:
        cyl("Col_%.1f_%.1f" % (u, v), u, v, 0.0, 5.4, 0.225, "Structure")
        box("Footing_%.1f_%.1f" % (u, v), u-0.9, v-0.9, -0.6, u+0.9, v+0.9, 0, "Structure")
for u in (8, 22):
    for v in (-8, 8):
        cyl("CornerCol_%.0f_%.0f" % (u, v), u, v, 0.0, 5.4, 0.2, "Structure")

# Dome + drum + finial
cyl("DomeDrum", DOME_C[0], DOME_C[1], 5.55, 6.9, DOME_R, "Domes")
dome("MainDome", DOME_C[0], DOME_C[1], 6.9, DOME_R, 4.3, "Domes")
box("DomeFinial", DOME_C[0]-0.08, DOME_C[1]-0.08, 11.2,
    DOME_C[0]+0.08, DOME_C[1]+0.08, 12.9, "Domes")

# Portico + small domes
for v in (-5, -1.7, 1.7, 5):
    cyl("PorticoCol_%.1f" % v, 5, v, 0.15, 4.2, 0.2, "PrayerHall")
box("PorticoBeam", 5, -6, 4.2, 5.3, 6, 4.5, "PrayerHall")
for v in (-4.5, -1.5, 1.5, 4.5):
    dome("PorticoDome_%.1f" % v, 6.5, v, 4.4, 1.1, 1.0, "Domes")

# Minaret
mx, my = MINARET_C
box("MinaretFooting", mx-2.5, my-2.5, -0.9, mx+2.5, my+2.5, 0, "Minaret")
box("MinaretBase", mx-1.8, my-1.8, 0, mx+1.8, my+1.8, 1.2, "Minaret")
cyl("MinaretShaft", mx, my, 1.2, 18.0, 1.45, "Minaret")
box("MinaretBalcony", mx-2.0, my-2.0, 18.0, mx+2.0, my+2.0, 18.6, "Minaret")
cyl("MinaretUpperShaft", mx, my, 18.6, 24.0, 1.1, "Minaret")
dome("MinaretDome", mx, my, 24.0, 1.1, 2.5, "Minaret")
box("MinaretFinial", mx-0.06, my-0.06, 26.5, mx+0.06, my+0.06, 29.0, "Minaret")

doc.recompute()
fcstd = os.path.join(OUT, "10_FreeCAD_3D_Model.FCStd")
doc.saveAs(fcstd)
print("SAVED:", fcstd)

solids = [o for o in doc.Objects if o.TypeId == "Part::Feature" and not o.Shape.isNull()]
step = os.path.join(OUT, "11_Model.step")
try:
    Part.export(solids, step)
    print("EXPORTED:", step)
except Exception as e:
    print("STEP export failed:", e)

try:
    import Import
    ifc = os.path.join(OUT, "12_Model.ifc")
    Import.export(solids, ifc)
    print("EXPORTED:", ifc)
except Exception as e:
    print("IFC export unavailable:", e)

print("OBJECTS:", len(solids))
print("DONE")
