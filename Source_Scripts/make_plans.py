"""Generate site plan, ground & roof plans, structural plan and details."""
from mosque_lib import *


# ----------------------------- 01 SITE PLAN -----------------------------
def site_plan():
    doc, m = newdoc()
    box(m, 0, 0, SITE_W, SITE_D, "SITE")
    box(m, 0, SITE_D, SITE_W, SITE_D + 6, "SITE")       # north lane
    box(m, SITE_W, 0, SITE_W + 6, SITE_D, "SITE")       # east road
    tx(m, 2, SITE_D + 2.2, "6 m ACCESS LANE", 0.5, "SITE")
    tx(m, SITE_W + 0.6, 12, "8 m ROAD", 0.5, "SITE", 90)
    tx(m, 2, 2, "PLOT 44.00 x 34.00 m  =  1496 m2 (approx 16,100 sq ft)", 0.4, "TEXT")

    # compound wall in site coordinates, eastern gate left open
    corners = [W(-10, -12), W(24, -12), W(24, 12), W(-10, 12)]
    pl(m, corners, "SITE", close=True, linetype="DASHED")
    for a, b in [(W(-10, -12), W(-10, -2.5)), (W(-10, 2.5), W(-10, 12))]:
        ln(m, a, b, "SITE")
    # gates
    for va, vb in [(-2.5, 2.5), (8.5, 11.0)]:
        p, q = W(-10, va), W(-10, vb)
        dd = math.hypot(q[0]-p[0], q[1]-p[1])
        ux, uy = (q[0]-p[0])/dd, (q[1]-p[1])/dd
        nx, ny = -uy, ux
        ln(m, (p[0]-nx*1.8, p[1]-ny*1.8), (p[0]+nx*1.8, p[1]+ny*1.8), "DOOR")
        ln(m, (q[0]-nx*1.8, q[1]-ny*1.8), (q[0]+nx*1.8, q[1]+ny*1.8), "DOOR")
    tx(m, W(-12, 0)[0], W(-12, 0)[1], "MAIN GATE", 0.4, "TEXT")
    tx(m, W(9.5, 13.5)[0], W(9.5, 13.5)[1], "WOMEN'S ENTRY", 0.4, "TEXT")

    # footprints
    def fp(u0, v0, u1, v1, layer, label, lu, lv):
        pts = [W(u0, v0), W(u1, v0), W(u1, v1), W(u0, v1)]
        pl(m, pts, layer, close=True)
        p = W(lu, lv)
        tx(m, p[0], p[1], label, 0.4, "TEXT")

    fp(-6, -8, 8, 8, "FURN", "OPEN COURTYARD 14 x 16 m", 1.0, 0.0)
    fp(8, -8, 22, 8, "WALL", "PRAYER HALL 14 x 16 m", 18.6, 0.0)
    ci(m, *W(*MINARET_C), 1.8, "WALL")
    tx(m, *W(-11, 10.5), "MINARET", 0.4, "TEXT")

    # north arrow + qibla arrow (site coords)
    arrow(m, 39, 29, 39, 34, "NORTH")
    tx(m, 38.6, 34.4, "N", 0.55, "NORTH")
    qx, qy = 30, 25
    arrow(m, qx, qy, qx + 6 * U[0], qy + 6 * U[1], "NORTH")
    tx(m, qx + 0.4, qy + 0.6, "QIBLA %.2f deg" % QIBLA_DEG, 0.4, "NORTH")
    dim(m, 0, SITE_W, -5, "44.00", 0, "DIM")
    dimv(m, -5, 0, SITE_D, "34.00", 0, "DIM")
    titleblock(m, 1, -14, "SITE PLAN 1:200", "1:200", "01")
    save(doc, "01_Site_Plan.dxf")


# ------------------------- 02 GROUND FLOOR PLAN -------------------------
def ground_plan():
    doc, m = newdoc()

    # compound wall
    wall(m, (-10, -12), (24, -12), 0.25)
    wall(m, (-10, 12), (24, 12), 0.25, [(18.5, 21.0)])
    wall(m, (-10, -12), (-10, 12), 0.25, [(9.5, 14.5)])
    wall(m, (24, -12), (24, 12), 0.25)

    # courtyard paving + walkway
    box(m, -6, -8, 8, 8, "FURN")
    box(m, -5.4, -7.4, 7.4, 7.4, "WALL2")

    # prayer hall walls: east entrance, west qibla, north/south windows
    door_ranges = [(3.5, 5.1), (7.2, 8.8), (10.9, 12.5)]
    win_ranges = [(2.5, 4.5), (6.5, 8.5), (10.5, 12.5)]
    wall(m, (8, -8), (8, 8), 0.375, door_ranges, door=True)
    wall(m, (22, -8), (22, 8), 0.375)
    wall(m, (8, -8), (22, -8), 0.375, win_ranges, window=True)
    wall(m, (8, 8), (22, 8), 0.375, win_ranges, window=True)
    for d0, d1 in door_ranges:
        tx(m, 8.6, (d0 + d1)/2 - 8 - 0.2, "DOOR 1600", 0.28, "TEXT")

    # mihrab niche (semicircle recessed into qibla wall)
    ar(m, 21.625, 0, 1.25, -90, 90, "WALL")
    ln(m, (21.625, -1.25), (22.9, -1.25), "WALL2")
    ln(m, (21.625, 1.25), (22.9, 1.25), "WALL2")
    tx(m, 20.0, 0.0, "MIHRAB", 0.32, "TEXT")
    # minbar to the right of the mihrab (facing qibla)
    box(m, 19.3, -4.4, 21.6, -2.9, "FURN")
    for i in range(3):
        ln(m, (19.3 + i*0.45, -4.4), (19.3 + i*0.45, -2.9), "FURN")
    tx(m, 18.3, -3.9, "MINBAR", 0.3, "TEXT")

    # columns
    for u in COL_US:
        for v in COL_VS:
            column(m, u, v, 0.45)
            ci(m, u, v, 0.09, "CENTER")
    for u in (8, 22):
        for v in (-8, 8):
            column(m, u, v, 0.4)
    # dome ring indication
    ci(m, *DOME_C, DOME_R, "CENTER")

    # portico (entrance canopy) with small domes
    ln(m, (5, -6), (5, 6), "WALL")
    for v in (-5, -1.7, 1.7, 5):
        ci(m, 5, v, 0.2, "COLUMN")
    for v in (-4.5, -1.5, 1.5, 4.5):
        ci(m, 6.5, v, 1.1, "WALL2")
    tx(m, 5.6, 6.7, "ENTRANCE PORTICO", 0.32, "TEXT")

    # women's gallery (above) + separate access stair
    box(m, 8.375, -7.625, 12.5, 7.625, "HIDDEN", )
    tx(m, 9.1, -6.5, "WOMEN'S GALLERY ABOVE +3.60", 0.3, "HIDDEN")
    box(m, 8.0, 8.25, 12.0, 10.75, "WALL2")
    for i in range(9):
        ln(m, (8.25 + i*0.42, 8.25), (8.25 + i*0.42, 10.75), "FURN")
    tx(m, 8.4, 11.1, "WOMEN'S STAIR", 0.3, "TEXT")

    # ablution + toilets + gate room
    box(m, -5, 4.5, 0, 8, "WALL2")
    box(m, -4.7, 7.2, -2.0, 7.8, "WATER")
    for i in range(8):
        ci(m, -4.3 + i*0.55, 5.1, 0.11, "WATER")
    tx(m, -5.2, 3.7, "WUDU - 8 TAPS", 0.32, "TEXT")
    box(m, -5, -8, -1, -5, "WALL2")
    for i in range(1, 4):
        ln(m, (-5 + i, -8), (-5 + i, -5), "WALL2")
    tx(m, -5.3, -5.6, "TOILETS", 0.32, "TEXT")
    box(m, -10, -7, -7, -4.5, "WALL2")
    tx(m, -9.8, -3.6, "GUARD", 0.3, "TEXT")

    # minaret base
    ci(m, *MINARET_C, 2.1, "WALL")
    ci(m, *MINARET_C, 1.6, "WALL2")
    for i in range(12):
        a = math.radians(i * 30)
        ar(m, MINARET_C[0], MINARET_C[1], 1.85, a, a + 5, "FURN")
    tx(m, -9.8, 12.2, "MINARET BASE", 0.32, "TEXT")

    # courtyard fountain
    ci(m, 1, 0, 1.5, "WATER")
    ci(m, 1, 0, 0.5, "WATER")
    for i in range(8):
        a = math.radians(i*45)
        ln(m, (1 + 0.5*math.cos(a), 0.5*math.sin(a)),
           (1 + 1.5*math.cos(a), 1.5*math.sin(a)), "WATER")
    tx(m, 2.8, 1.6, "FOUNTAIN", 0.28, "TEXT")

    # labels
    tx(m, 13.4, 0.0, "MAIN PRAYER HALL", 0.55, "TEXT")
    tx(m, 12.2, -1.2, "CAPACITY approx 320", 0.32, "TEXT")
    tx(m, -1.0, 0.0, "OPEN COURTYARD", 0.45, "TEXT")
    north_arrow(m, -9, 14.2)
    qibla_arrow(m, 11, 14.0, 4)
    # dimensions
    dim(m, 8, 22, -10.2, "16.00", -8.4)
    dim(m, -6, 8, -10.2, "14.00", -8.4)
    dimv(m, 24.5, -8, 8, "16.00", 22.5)
    dimv(m, -11, -12, 12, "24.00", -10.5)
    dim(m, 12.5, 16.5, -6.2, "4.00", -4.6)
    dim(m, 16.5, 20.5, -6.2, "4.00", -4.6)
    dimv(m, 7.0, -4.5, 4.5, "9.00", 5.5)
    titleblock(m, -11, -16.5, "GROUND FLOOR PLAN 1:100", "1:100", "02")
    save(doc, "02_Ground_Floor_Plan.dxf")


# -------------------- 03 GALLERY / ROOF PLAN -----------------------------
def roof_plan():
    doc, m = newdoc()
    box(m, 8, -8, 22, 8, "WALL")
    box(m, 8.25, -7.75, 21.75, 7.75, "WALL2")
    ci(m, *DOME_C, 4.5, "WALL")       # drum
    ci(m, *DOME_C, DOME_R, "WALL2")   # dome springing
    for i in range(16):
        a = math.radians(i*22.5)
        ln(m, (DOME_C[0] + DOME_R*math.cos(a), DOME_R*math.sin(a)),
           (DOME_C[0] + 4.5*math.cos(a), 4.5*math.sin(a)), "WALL2")
    tx(m, 18.5, 5.4, "MAIN DOME DIA 7.20 m", 0.35, "TEXT")
    for v in (-4.5, -1.5, 1.5, 4.5):
        ci(m, 6.5, v, 1.1, "WALL2")
    for u in COL_US:
        for v in COL_VS:
            ci(m, u, v, 0.24, "COLUMN")
    ci(m, *MINARET_C, 1.6, "WALL")
    ci(m, *MINARET_C, 2.1, "WALL2")
    # gallery below
    box(m, 8.375, -7.625, 12.5, 7.625, "HIDDEN")
    tx(m, 8.9, -5.8, "WOMEN'S GALLERY (BELOW) LEVEL +3.60", 0.3, "HIDDEN")
    # staircase to roof / minaret
    box(m, 11.0, 8.3, 14.0, 10.8, "WALL2")
    tx(m, 11.2, 11.2, "ROOF STAIR & MINARET ACCESS", 0.3, "TEXT")
    # section cuts
    for (y, u0, u1, lab) in [(0, -10, 24, "A"), ]:
        ln(m, (u0, y), (u1, y), "CENTER", "DASHED")
        arrow(m, u0, y, u0+1.5, y, "CENTER")
        arrow(m, u1, y, u1-1.5, y, "CENTER")
        tx(m, u0-0.9, y+0.4, lab, 0.5, "CENTER")
        tx(m, u1+0.3, y+0.4, lab, 0.5, "CENTER")
    ln(m, (18.5, -10), (18.5, 10), "CENTER", "DASHED")
    tx(m, 18.8, -9.6, "B", 0.5, "CENTER")
    tx(m, 18.8, 9.6, "B", 0.5, "CENTER")
    dim(m, 8, 22, -10.2, "16.00", -8.4)
    dimv(m, 24.5, -8, 8, "16.00", 22.5)
    note_block(m, -10, 14.5, [
        "ROOF: 150 mm RC slab, top level +5.55 m, 1:20 fall to drains.",
        "MAIN DOME: 7.20 m dia, RC shell 150 mm, drum 1.50 m high.",
        "4No. portico domes, 2.20 m dia. Parapet 900 mm high.",
        "Dome crown +11.40 m; finial +12.90 m; minaret +27.00 m.",
    ])
    north_arrow(m, -9, 10.5)
    titleblock(m, -11, -16.5, "GALLERY / ROOF PLAN 1:100", "1:100", "03")
    save(doc, "03_Gallery_Roof_Plan.dxf")


# ------------------------ 06 STRUCTURAL PLAN ----------------------------
def structural_plan():
    doc, m = newdoc()
    box(m, 8, -8, 22, 8, "WALL")
    # grid lines
    u_labels = "ABCDE"
    for lab, u in zip(u_labels, (8, 12.5, 16.5, 20.5, 22)):
        ln(m, (u, -11), (u, 11), "GRID", "DASHED")
        ci(m, u, -11.8, 0.55, "GRID")
        tx(m, u - 0.14, -12.1, lab, 0.45, "GRID")
    for i, v in enumerate((-8, -4.5, 0, 4.5, 8)):
        ln(m, (5.5, v), (24.5, v), "GRID", "DASHED")
        ci(m, 4.7, v, 0.55, "GRID")
        tx(m, 4.55, v - 0.16, str(i+1), 0.45, "GRID")
    # columns and footings
    cols = [(u, v) for u in COL_US for v in COL_VS] + \
           [(u, v) for u in (8, 22) for v in (-8, 8)]
    for u, v in cols:
        size = 0.45 if (u, v) in [(u, v) for u in COL_US for v in COL_VS] else 0.4
        column(m, u, v, size, "STRUCT")
        pl(m, [(u-0.9, v-0.9), (u+0.9, v-0.9), (u+0.9, v+0.9), (u-0.9, v+0.9)],
           "HIDDEN", close=True, linetype="DASHED")
    # plinth / ground beams
    for u in COL_US:
        ln(m, (u, -4.5), (u, 4.5), "STRUCT")
    for v in COL_VS:
        ln(m, (12.5, v), (20.5, v), "STRUCT")
    # dome ring beam
    ci(m, *DOME_C, 4.4, "STRUCT")
    # minaret foundation
    ci(m, *MINARET_C, 2.4, "STRUCT")
    note_block(m, -10, 14.5, [
        "STRUCTURAL BASIS (preliminary - to be checked by a licensed engineer):",
        "Concrete M20; reinforcement Fe500; nominal cover 40 mm.",
        "C1 columns 450x450 (interior), C2 400x400 (corner); 6+4 columns.",
        "F1 footing 1800x1800x600; F2 (corner) 1500x1500x600.",
        "Ground beam B1 230x450; floor/roof slab 150 mm; dome shell 150 mm.",
        "Assumed safe bearing capacity 150 kN/m2; plinth level +0.60 m.",
        "Dhaka: wind ~45 m/s (verify BNBC 2020), seismic zone II.",
        "Qibla wall faces %.2f deg (true); structure set out on this grid." % QIBLA_DEG,
    ])
    north_arrow(m, -9, 9.5)
    qibla_arrow(m, -9, 7.0, 3.5)
    dim(m, 12.5, 16.5, -6.0, "4.00", -4.6)
    dim(m, 16.5, 20.5, -6.0, "4.00", -4.6)
    titleblock(m, -11, -16.5, "STRUCTURAL SET-OUT 1:100", "1:100", "06")
    save(doc, "06_Structural_Plan.dxf")


# ----------------------------- 07 DETAILS -------------------------------
def details():
    doc, m = newdoc()
    # Mihrab elevation
    tx(m, 2, 17, "1. MIHRAB ELEVATION", 0.4, "DETAIL")
    box(m, 2, 8, 4.5, 11.4, "DETAIL")
    ar(m, 3.25, 11.4, 1.25, 0, 180, "DETAIL")
    box(m, 2.18, 8, 4.32, 11.3, "WALL2")
    ar(m, 3.25, 11.3, 1.07, 0, 180, "WALL2")
    for i in range(1, 6):
        ln(m, (2.18, 8 + i*0.55), (4.32, 8 + i*0.55), "FURN")
    ln(m, (2, 8), (5.8, 8), "DETAIL")
    box(m, 4.8, 8, 5.8, 10.6, "DETAIL")
    for i in range(4):
        ln(m, (4.8, 8 + i*0.65), (5.8, 8 + i*0.65), "FURN")
    tx(m, 2.4, 7.2, "MIHRAB 2500 wide x 4200 high", 0.28, "TEXT")
    tx(m, 4.6, 7.2, "MINBAR", 0.28, "TEXT")

    # Arched window
    tx(m, 8, 17, "2. ARCHED WINDOW WITH JAALI", 0.4, "DETAIL")
    box(m, 8, 9.5, 9.2, 12.1, "DETAIL")
    ar(m, 8.6, 12.1, 0.6, 0, 180, "DETAIL")
    box(m, 8.1, 9.7, 9.1, 12.05, "WALL2")
    ar(m, 8.6, 12.05, 0.5, 0, 180, "WALL2")
    for i in range(1, 6):
        ln(m, (8.1, 9.7 + i*0.42), (9.1, 9.7 + i*0.42), "FURN")
    for i in range(1, 3):
        ln(m, (8.1 + i*0.33, 9.7), (8.1 + i*0.33, 12.05), "FURN")
    tx(m, 8, 8.9, "1200 x 2600, sill +900", 0.28, "TEXT")

    # Dome section
    tx(m, 12.5, 17, "3. DOME SECTION", 0.4, "DETAIL")
    cx, cy, r, hh = 14.5, 8.0, 1.9, 2.0
    pl(m, [(cx - r*math.cos(math.radians(a)), cy + hh*math.sin(math.radians(a)))
           for a in range(0, 181, 10)], "DETAIL")
    ri, hi = r - 0.07, hh - 0.075
    pl(m, [(cx - ri*math.cos(math.radians(a)), cy + hi*math.sin(math.radians(a)))
           for a in range(0, 181, 10)], "WALL2")
    box(m, cx-r-0.15, cy-0.65, cx+r+0.15, cy, "DETAIL")
    ln(m, (cx, cy+hh), (cx, cy+hh+0.5), "DETAIL")
    tx(m, 12.3, 7.0, "RC shell 150, drum 1500 high", 0.28, "TEXT")

    # Stair detail
    tx(m, 20, 17, "4. STAIR TO GALLERY", 0.4, "DETAIL")
    pts = [(20, 8)]
    for i in range(10):
        pts.append((20 + (i+1)*0.28, 8))
        pts.append((20 + (i+1)*0.28, 8 + (i+1)*0.17))
    pl(m, pts, "DETAIL")
    box(m, 22.9, 9.7, 24.2, 9.9, "DETAIL")
    tx(m, 20, 7.2, "TREAD 280 / RISER 170", 0.28, "TEXT")

    # Wudu detail
    tx(m, 25.5, 17, "5. WUDU POOL", 0.4, "DETAIL")
    box(m, 25.5, 8, 29.5, 8.8, "DETAIL")
    ln(m, (25.5, 8.6), (29.5, 8.6), "WATER")
    for i in range(4):
        ci(m, 26.2 + i*0.9, 9.1, 0.12, "WATER")
        ln(m, (26.2 + i*0.9, 8.8), (26.2 + i*0.9, 9.4), "WATER")
    tx(m, 25.5, 7.2, "4000 x 800, depth 600", 0.28, "TEXT")

    titleblock(m, 18, 2.0, "TYPICAL DETAILS 1:20", "1:20", "07")
    save(doc, "07_Details.dxf")


for fn in (site_plan, ground_plan, roof_plan, structural_plan, details):
    try:
        fn()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print("FAILED:", fn.__name__, exc)
print("PLAN SHEETS DONE")
