"""Generate elevations and sections (heights in metres)."""
from mosque_lib import *
from ezdxf.math import Matrix44 as Matrix


def arch_opening(m, x0, x1, y0, y1, layer="ELEV"):
    """Arched doorway/window outline, top of straight jambs at y1, semicircular head."""
    r = (x1 - x0) / 2
    cx = (x0 + x1) / 2
    ln(m, (x0, y0), (x0, y1), layer)
    ln(m, (x1, y0), (x1, y1), layer)
    ar(m, cx, y1, r, 0, 180, layer)


def dome_profile(m, cx, spring, r, rise, layer="ELEV"):
    pts = [(cx - r*math.cos(math.radians(a)), spring + rise*math.sin(math.radians(a)))
           for a in range(0, 181, 5)]
    pl(m, pts, layer)


def minaret(m, x, layer="ELEV"):
    box(m, x-1.6, 0, x+1.6, 1.2, layer)
    box(m, x-1.45, 1.2, x+1.45, 18.0, layer)
    box(m, x-2.0, 18.0, x+2.0, 18.6, layer)
    box(m, x-1.1, 18.6, x+1.1, 24.0, layer)
    dome_profile(m, x, 24.0, 1.1, 2.5, layer)
    ln(m, (x, 26.5), (x, 29.0), layer)
    ci(m, x, 26.9, 0.22, layer)
    ci(m, x, 28.0, 0.14, layer)
    for y in (6.0, 12.0):
        ln(m, (x-1.45, y), (x+1.45, y), "WALL2")



# ------------------------- 04 ELEVATIONS ---------------------------------
def elevations():
    doc, m = newdoc()

    # ---------- Front (courtyard / east) elevation ----------
    tx(m, -11, 24.5, "FRONT ELEVATION - FROM COURTYARD", 0.5, "TEXT")
    ln(m, (-12, 0), (14, 0), "SITE")
    box(m, -8, 0, 8, 0.6, "ELEV")               # plinth
    box(m, -8, 0.6, 8, 5.55, "ELEV")            # hall facade
    for c in (-3.7, 0.0, 3.7):
        arch_opening(m, c-0.8, c+0.8, 0.6, 2.6)
        tx(m, c-0.55, 3.1, "DOOR", 0.24, "TEXT")
    # portico
    for x in (-5, -1.7, 1.7, 5):
        box(m, x-0.2, 0.6, x+0.2, 4.2, "ELEV")
    for a, b in [(-5, -1.7), (-1.7, 1.7), (1.7, 5)]:
        ar(m, (a+b)/2, 4.2, (b-a)/2, 0, 180, "ELEV")
    for c in (-4.5, -1.5, 1.5, 4.5):
        dome_profile(m, c, 4.4, 1.1, 1.0, "ELEV")
    ln(m, (-6, 4.35), (6, 4.35), "ELEV")
    # main dome behind
    for x in (-3.6, 3.6):
        ln(m, (x, 5.55), (x, 6.9), "ELEV")
    ln(m, (-4.0, 6.9), (4.0, 6.9), "ELEV")
    dome_profile(m, 0, 6.9, DOME_R, 4.3, "ELEV")
    ln(m, (0, 11.2), (0, 12.9), "ELEV")
    ci(m, 0, 11.9, 0.18, "ELEV")
    ci(m, 0, 12.5, 0.10, "ELEV")
    # compound / gate
    box(m, -12, 0, -9.8, 3.0, "WALL2")
    box(m, 11.5, 0, 14, 3.0, "WALL2")
    minaret(m, 10.5)
    dimv(m, 14.8, 0, 5.55, "+5.55", 8.4)
    dimv(m, -9.7, 5.55, 11.2, "DOME +4.30", -8.2)
    note_block(m, -11, 22.5, [
        "Facing qibla: main entrance elevation. 3No. 1600 mm arched doors.",
        "Portico 3.00 m deep with four small domes. Clear hall height 5.00 m.",
    ])
    titleblock(m, -11, -6.0, "FRONT ELEVATION 1:100", "1:100", "04A")

    # ---------- Side (south) elevation ----------
    side_handles = {e.dxf.handle for e in m}
    tx(m, -11, 24.5, "SIDE ELEVATION - SOUTH", 0.5, "TEXT")
    ln(m, (-11, 0), (25, 0), "SITE")
    box(m, -10, 0, -9.6, 3.0, "WALL2")
    box(m, 23.6, 0, 24, 3.0, "WALL2")
    box(m, 8, 0, 22, 0.6, "ELEV")
    box(m, 8, 0.6, 22, 5.55, "ELEV")
    for c in (11.5, 15.5, 19.5):
        arch_opening(m, c-1.1, c+1.1, 1.5, 3.9)
        for i in range(1, 6):
            ln(m, (c-1.05 + i*0.35, 1.5), (c-1.05 + i*0.35, 3.9), "FURN")
    box(m, 5, 0.6, 8, 4.2, "WALL2")
    dome_profile(m, 6.5, 4.4, 1.1, 1.0, "ELEV")
    for x in (DOME_C[0]-DOME_R, DOME_C[0]+DOME_R):
        ln(m, (x, 5.55), (x, 6.9), "ELEV")
    dome_profile(m, DOME_C[0], 6.9, DOME_R, 4.3, "ELEV")
    ln(m, (DOME_C[0], 11.2), (DOME_C[0], 12.9), "ELEV")
    minaret(m, -7.0)
    dim(m, 8, 22, -1.6, "14.00", 0)
    dimv(m, 23.5, 0, 5.55, "+5.55", 22.2)
    note_block(m, -11, 22.5, [
        "3No. 2200 x 2600 arched windows with jaali screens per long wall.",
        "Plinth +0.60 m for flood resilience; courtyard level +0.15 m.",
    ])
    titleblock(m, 6, -6.0, "SIDE ELEVATION 1:100", "1:100", "04B")
    for e in m:
        if e.dxf.handle not in side_handles:
            e.transform(Matrix.translate(32, 0, 0))
    save(doc, "04_Elevations.dxf")


# --------------------------- 05 SECTIONS ---------------------------------
def sections():
    doc, m = newdoc()

    # ---------- Section A-A along qibla axis ----------
    tx(m, -11, 18, "SECTION A-A THROUGH PRAYER HALL (QIBLA AXIS)", 0.48, "TEXT")
    ln(m, (-11, 0), (25, 0), "SITE")
    ln(m, (-6, 0.15), (8, 0.15), "ELEV")        # courtyard
    box(m, 7.6, 0.15, 8, 0.75, "ELEV")          # steps
    box(m, 8, 0, 22, 0.75, "ELEV")              # hall floor + plinth
    box(m, 7.85, 0.75, 8.25, 5.4, "WALL")       # entrance wall
    box(m, 21.6, 0.75, 22, 5.4, "WALL")         # qibla wall
    box(m, 8, 5.4, 22, 5.55, "ELEV")            # roof slab
    # gallery cut
    box(m, 8.375, 3.45, 12.5, 3.6, "ELEV")
    ln(m, (12.5, 3.6), (12.5, 5.4), "WALL2")
    # columns
    for u in COL_US:
        box(m, u-0.225, 0.75, u+0.225, 5.4, "COLUMN")
    # dome / drum / finial
    box(m, DOME_C[0]-DOME_R, 5.55, DOME_C[0]-DOME_R+0.25, 6.9, "WALL")
    box(m, DOME_C[0]+DOME_R-0.25, 5.55, DOME_C[0]+DOME_R, 6.9, "WALL")
    dome_profile(m, DOME_C[0], 6.9, DOME_R, 4.3, "ELEV")
    ln(m, (DOME_C[0], 11.2), (DOME_C[0], 12.9), "ELEV")
    # mihrab recess
    box(m, 21.6, 0.75, 22.85, 4.8, "WALL2")
    ar(m, 22.85, 3.5, 1.3, 90, 270, "WALL2")
    dimv(m, 24.2, 0, 0.75, "+0.75", 22.5)
    dimv(m, 24.2, 0.75, 5.4, "4.65", 22.5)
    dim(m, 8, 22, -1.6, "14.00", 0)
    note_block(m, -11, 16.5, [
        "Courtyard +0.15, prayer hall floor +0.75, plinth +0.60.",
        "Gallery slab +3.60 (women). Clear prayer height 4.65 m to soffit.",
        "Dome: springing +6.90, crown +11.20, finial +12.90.",
    ])
    titleblock(m, -11, -6.0, "SECTION A-A 1:100", "1:100", "05A")

    # ---------- Section B-B across the hall ----------
    bb_handles = {e.dxf.handle for e in m}
    tx(m, -11, 18, "SECTION B-B ACROSS PRAYER HALL", 0.48, "TEXT")
    ln(m, (-10, 0), (10, 0), "SITE")
    box(m, -8, 0, 8, 0.75, "ELEV")
    box(m, -8, 0.75, -7.625, 5.4, "WALL")
    box(m, 7.625, 0.75, 8, 5.4, "WALL")
    box(m, -8, 5.4, 8, 5.55, "ELEV")
    for v in COL_VS:
        box(m, v-0.225, 0.75, v+0.225, 5.4, "COLUMN")
    for v in (-8, 8):
        arch_opening(m, v-1.1, v+1.1, 1.5, 3.9)
    box(m, -4.5, 3.45, 4.5, 3.6, "HIDDEN")
    box(m, -DOME_R, 5.55, -DOME_R+0.25, 6.9, "WALL")
    box(m, DOME_R-0.25, 5.55, DOME_R, 6.9, "WALL")
    dome_profile(m, 0, 6.9, DOME_R, 4.3, "ELEV")
    ln(m, (0, 11.2), (0, 12.9), "ELEV")
    dim(m, -8, 8, -1.6, "16.00", 0)
    dimv(m, 9.0, 0, 5.55, "+5.55", 8.2)
    dimv(m, -9.0, 0, 6.9, "+6.90", -8.2)
    note_block(m, -11, 16.5, [
        "6No. 450x450 columns in two rows; dome ring beam on columns.",
        "Ventilation: high-level jaali windows + courtyard stack effect.",
    ])
    titleblock(m, -4.5, -6.0, "SECTION B-B 1:100", "1:100", "05B")
    for e in m:
        if e.dxf.handle not in bb_handles:
            e.transform(Matrix.translate(0, -30, 0))
    save(doc, "05_Sections.dxf")


for fn in (elevations, sections):
    try:
        fn()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print("FAILED:", fn.__name__, exc)
print("ELEVATION / SECTION SHEETS DONE")
