"""S-series structural drawing set (DXF), preliminary / not for construction."""
from mosque_lib import *
import math

OUT_S = os.path.join(OUT, "Structural")
os.makedirs(OUT_S, exist_ok=True)


def sheet(title, scale, sheet_no):
    doc, m = newdoc()
    box(m, 0, 0, 70, 48, "TITLE")
    tx(m, 1, 46.3, "PRELIMINARY - NOT FOR CONSTRUCTION - NOT STAMPED / NOT SEALED", 0.55, "TITLE")
    tx(m, 1, 44.9, "PURANA DHAKA JAMI MOSQUE - STRUCTURAL SET - DESIGNER: S M NAZMUZ SAKIB - mm UNLESS NOTED",
       0.4, "TITLE")
    titleblock(m, 54, 1, title, scale, sheet_no)
    return doc, m


def table(m, x, y, col_w, rows, row_h=1.1, h=0.3):
    """Simple text grid: rows = list of lists of strings."""
    total = sum(col_w)
    for r, row in enumerate(rows):
        yy = y - r * row_h
        ln(m, (x, yy), (x + total, yy), "TITLE")
        cx = x
        for c, val in enumerate(row):
            tx(m, cx + 0.12, yy + 0.32, str(val), h, "TEXT")
            cx += col_w[c]
            if c < len(col_w)-1:
                ln(m, (cx, yy), (cx, yy + row_h), "TITLE")
    ln(m, (x, y - (len(rows)-1)*row_h), (x + total, y - (len(rows)-1)*row_h), "TITLE")
    for i in range(len(col_w)+1):
        xx = x + sum(col_w[:i])
        ln(m, (xx, y), (xx, y - len(rows)*row_h), "TITLE")


def grid(m, ox, oy, sx=1.0):
    """Column grid A-E / 1-5 in local building axes."""
    us = [8, 12.5, 16.5, 20.5, 22]
    vs = [-8, -4.5, 0, 4.5, 8]
    for lab, u in zip("ABCDE", us):
        ln(m, (ox+u*sx, oy-11*sx), (ox+u*sx, oy+11*sx), "GRID", "DASHED")
        tx(m, ox+u*sx-0.2, oy-12*sx, lab, 0.45, "GRID")
    for i, v in enumerate(vs):
        ln(m, (ox+5*sx, oy+v*sx), (ox+25*sx, oy+v*sx), "GRID", "DASHED")
        tx(m, ox+4.4*sx, oy+v*sx-0.2, str(i+1), 0.45, "GRID")
    return us, vs


# ------------------------------- S-001 -----------------------------------
def s001():
    doc, m = sheet("GENERAL NOTES & LEGENDS", "NTS", "S-001")
    tx(m, 2, 42.5, "S-001  GENERAL NOTES, DESIGN CRITERIA & LEGENDS", 0.75, "TEXT")
    note_block(m, 2, 41.0, [
        "1. DESIGN CODE: BNBC 2020 (Bangladesh National Building Code). ACI 318-19 used as supplementary reference only.",
        "2. CONCRETE: f'c = 20 MPa (M20). STEEL: fy = 500 MPa (Fe500). All concrete to be machine mixed and vibrated.",
        "3. NOMINAL COVER: footings 50 mm; columns 40 mm; beams 30 mm; slabs 20 mm (increases if aggressive soil).",
        "4. LAP SPLICES: tension 40d, compression 30d. HOOKS: 90 deg with 12d tail; stirrup hooks 135 deg with 10d tail.",
        "5. DEVELOPMENT LENGTH: as per BNBC 2020 / ACI 318; verify with bar size and concrete strength.",
        "6. ASSUMED SAFE SOIL BEARING CAPACITY: 150 kN/m2. MUST be confirmed by geotechnical test before design.",
        "7. LOADS: dead = self weight + 1.0 kN/m2 finishes; live: prayer hall 2.0, gallery 3.0, roof 1.5, stair 2.0 kN/m2.",
        "8. WIND: basic gust speed approx 44 m/s (Dhaka) - verify from BNBC wind map. SEISMIC: Dhaka zone II (moderate).",
        "9. LOAD COMBINATIONS: 1.4D; 1.2D+1.6L; 1.2D+1.3W; 0.9D+1.3W; 1.2D+1.0L+1.0E.",
        "10. ANALYSIS: 3D frame idealisation required; column/footing checks in this set are ILLUSTRATIVE hand checks only.",
        "11. Reinforcement shown is schematic. Bar bending schedules must be prepared after detailed design.",
        "12. ALL DIMENSIONS IN MILLIMETRES unless noted otherwise. Levels are relative to finished courtyard = +0.00.",
        "13. This document is a CONCEPT STUDY. It is NOT stamped, NOT permit-ready and NOT for construction.",
    ], h=0.36, gap=0.72)
    tx(m, 2, 30.5, "LEGEND / SYMBOLS", 0.55, "TEXT")
    rows = [
        ["MARK", "DESCRIPTION", "PRELIM SIZE / NOTE"],
        ["C1", "Interior RC column", "450 x 450, 4-T20 + T8 ties @150"],
        ["C2", "Corner RC column", "400 x 400, 4-T16 + T8 ties @150"],
        ["F1", "Isolated footing", "1800 x 1800 x 600"],
        ["F2", "Corner footing", "1500 x 1500 x 600"],
        ["F3", "Minaret raft", "5000 x 5000 x 900"],
        ["B1", "Ground beam", "230 x 450"],
        ["S1", "Floor / roof slab", "150 thick, T10 @150 c/c"],
    ]
    table(m, 2, 29.2, [5, 24, 28], rows, 0.85, 0.3)
    tx(m, 2, 18.0, "GENERAL DISCLAIMER", 0.55, "TEXT")
    note_block(m, 2, 17.2, [
        "A licensed structural engineer must verify all member sizes, reinforcement, foundation bearing,",
        "wind/seismic lateral stability, drift and reinforcement detailing against BNBC 2020 before construction.",
        "No geotechnical report, survey or authority approval was available at concept stage.",
    ], h=0.36, gap=0.7)
    doc.saveas(os.path.join(OUT_S, "S-001_General_Notes_Legends.dxf"))
    print("S-001 done")


# ------------------------------- S-002 -----------------------------------
def s002():
    doc, m = sheet("TYPICAL STANDARD DETAILS", "NTS", "S-002")
    tx(m, 2, 42.5, "S-002  TYPICAL REBAR & CONSTRUCTION DETAILS", 0.7, "TEXT")
    # hook detail
    tx(m, 3, 39, "A. STANDARD 90 DEG HOOK (12d TAIL)", 0.42, "TEXT")
    pl(m, [(3,36),(3,33),(7,33),(7,33.8)], "DETAIL")
    ci(m, 3, 33.5, 0.5, "CENTER")
    dim(m, 3, 7, 31.6, "12d", 33)
    dimv(m, 1.8, 33, 36, "d", 3)
    # stirrup hook
    tx(m, 12, 39, "B. STIRRUP/TIE HOOK (135 DEG, 10d TAIL)", 0.42, "TEXT")
    pl(m, [(12,34),(12,36.5),(17,36.5),(17,34),(16.2,34),(17.2,33.3)], "DETAIL")
    tx(m, 12, 32.8, "10d tail minimum", 0.32, "TEXT")
    # beam-column joint
    tx(m, 22, 39, "C. BEAM-COLUMN JOINT", 0.42, "TEXT")
    box(m, 23, 32, 27, 37, "WALL2")
    box(m, 27, 33.2, 33, 34.8, "WALL2")
    for yy in (32.6, 33.0, 33.4, 33.8, 34.2, 34.6, 35.0, 35.4, 35.8, 36.2, 36.6, 37.0):
        ln(m, (23.3, yy), (26.7, yy), "STRUCT")
    for yy in (33.4, 34.6):
        ln(m, (27, yy), (33, yy), "STRUCT")
    tx(m, 23, 31.4, "Ties @100 within joint; @150 elsewhere", 0.3, "TEXT")
    # slab opening
    tx(m, 36, 39, "D. SLAB OPENING REINFORCEMENT", 0.42, "TEXT")
    box(m, 37, 32, 47, 38, "WALL2")
    box(m, 41, 34, 43, 36, "HIDDEN")
    for k in range(-2, 3):
        ln(m, (41+k*0.7, 32.3), (43+k*0.7, 37.7), "STRUCT")
    ln(m, (39.5, 34), (44.5, 36), "STRUCT")
    ln(m, (39.5, 36), (44.5, 34), "STRUCT")
    tx(m, 37, 31.4, "Diagonal bars each corner + edge trim bars", 0.3, "TEXT")
    # construction joint
    tx(m, 50, 39, "E. CONSTRUCTION JOINT", 0.42, "TEXT")
    box(m, 51, 32, 60, 38, "WALL2")
    for x in [51.3+i*0.8 for i in range(11)]:
        ln(m, (x, 35), (x+0.4, 35.5), "STRUCT")
        ln(m, (x, 35.5), (x+0.4, 35), "STRUCT")
    tx(m, 51, 31.4, "Roughened keyed joint, clean before pour", 0.3, "TEXT")
    doc.saveas(os.path.join(OUT_S, "S-002_Typical_Standard_Details.dxf"))
    print("S-002 done")


# ------------------------------- S-100 -----------------------------------
def s100():
    doc, m = sheet("FOUNDATION & SUBSTRUCTURE PLAN", "1:100", "S-100")
    tx(m, 2, 42.5, "S-100  FOUNDATION / GRADE BEAM PLAN", 0.7, "TEXT")
    us, vs = grid(m, 8, 20, 1.0)
    box(m, 8+8, 20-8, 8+22, 20+8, "WALL2")
    cols = [(u, v) for u in (12.5, 16.5, 20.5) for v in (-4.5, 4.5)] + \
           [(u, v) for u in (8, 22) for v in (-8, 8)]
    for u, v in cols:
        interior = u in (12.5, 16.5, 20.5)
        s = 0.9 if interior else 0.75
        box(m, 8+u-s, 20+v-s, 8+u+s, 20+v+s, "STRUCT")
        tx(m, 8+u-s+0.1, 20+v-s+0.15, "F1" if interior else "F2", 0.28, "TEXT")
        box(m, 8+u-s-0.3, 20+v-s-0.3, 8+u+s+0.3, 20+v+s+0.3, "HIDDEN")
    # minaret raft
    mx, my = -7.0, 9.5
    box(m, 8+mx-2.5, 20+my-2.5, 8+mx+2.5, 20+my+2.5, "STRUCT")
    tx(m, 8+mx-1.4, 20+my-0.2, "F3 RAFT", 0.35, "TEXT")
    # grade beams
    for u in (12.5, 16.5, 20.5):
        ln(m, (8+u, 20-4.5), (8+u, 20+4.5), "STRUCT")
        ln(m, (8+u-0.115, 20-4.5), (8+u-0.115, 20+4.5), "WALL2")
        ln(m, (8+u+0.115, 20-4.5), (8+u+0.115, 20+4.5), "WALL2")
    for v in (-4.5, 4.5):
        ln(m, (8+12.5, 20+v), (8+20.5, 20+v), "STRUCT")
    note_block(m, 2, 8.0, [
        "F1 1800x1800x600; F2 1500x1500x600; F3 5000x5000x900 (minaret).",
        "Grade beam B1 230x450; excavation 300 mm beyond footing with working space.",
        "Bearing 150 kN/m2 ASSUMED - geotechnical confirmation required.",
        "Foundation depths relative to courtyard level +0.00; adjust to actual flood level.",
    ])
    north_arrow(m, 60, 40)
    doc.saveas(os.path.join(OUT_S, "S-100_Foundation_Plan.dxf"))
    print("S-100 done")


# ------------------------------- S-101 -----------------------------------
def s101():
    doc, m = sheet("FOUNDATION SCHEDULES & SECTIONS", "1:20 / NTS", "S-101")
    tx(m, 2, 42.5, "S-101  FOOTING SCHEDULE & TYPICAL SECTIONS", 0.7, "TEXT")
    rows = [
        ["MARK", "SIZE (mm)", "THK", "BOTTOM BARS", "TOP BARS", "CONC"],
        ["F1", "1800x1800", "600", "T12 @150 each way", "T10 @200 each way", "M20"],
        ["F2", "1500x1500", "600", "T12 @175 each way", "T10 @200 each way", "M20"],
        ["F3", "5000x5000", "900", "T16 @150 e.w. T&B", "T16 @150 e.w. T&B", "M20"],
    ]
    table(m, 2, 40, [5, 12, 5, 16, 16, 6], rows, 1.0, 0.3)
    # F1 section
    tx(m, 3, 33, "SECTION THROUGH F1", 0.45, "TEXT")
    box(m, 4, 23, 18, 24, "DETAIL")
    box(m, 6.5, 28.5, 15.5, 29.8, "COLUMN")
    box(m, 4, 24, 18, 25, "DETAIL")
    for i in range(10):
        x = 4.3 + i*1.45
        ln(m, (x, 23.2), (x, 24.6), "STRUCT")
        ci(m, x, 23.2, 0.08, "STRUCT")
    dim(m, 4, 18, 21.6, "1800", 23)
    dimv(m, 2.8, 23, 24, "600", 4)
    tx(m, 4, 20.5, "Bottom T12 @150 c/c T12 @150 c/c", 0.32, "TEXT")
    # F3 section
    tx(m, 24, 33, "SECTION THROUGH F3 (MINARET RAFT)", 0.45, "TEXT")
    box(m, 25, 22, 47, 23.5, "DETAIL")
    box(m, 34, 23.5, 38, 38, "COLUMN")
    for i in range(12):
        x = 25.4 + i*1.8
        ln(m, (x, 22.2), (x, 23.3), "STRUCT")
    for i in range(12):
        x = 25.4 + i*1.8
        ln(m, (x, 37.5), (x, 38.5), "STRUCT")
    dim(m, 25, 47, 20.6, "5000", 22)
    tx(m, 25, 19.4, "T16 @150 c/c both ways, top and bottom", 0.32, "TEXT")
    note_block(m, 50, 33, [
        "All dimensions in mm.",
        "Cover 50 mm to footing concrete.",
        "Provide 75 mm lean concrete below raft.",
        "Verify uplift / overturning of minaret under wind.",
    ], h=0.32, gap=0.7)
    doc.saveas(os.path.join(OUT_S, "S-101_Foundation_Schedules_Sections.dxf"))
    print("S-101 done")


# ------------------------------- S-200 -----------------------------------
def s200():
    doc, m = sheet("FLOOR FRAMING & SLAB PLAN", "1:100", "S-200")
    tx(m, 2, 42.5, "S-200  FLOOR FRAMING & SLAB REINFORCEMENT", 0.7, "TEXT")
    us, vs = grid(m, 8, 20, 1.0)
    box(m, 16, 12, 30, 28, "WALL2")
    # beams along grid
    for u in (12.5, 16.5, 20.5):
        for s in (-0.115, 0.115):
            ln(m, (8+u+s, 20-4.5), (8+u+s, 20+4.5), "STRUCT")
        tx(m, 8+u-0.3, 20+5.0, "B1", 0.3, "TEXT")
    for v in (-4.5, 4.5):
        for s in (-0.115, 0.115):
            ln(m, (8+12.5, 20+v+s), (8+20.5, 20+v+s), "STRUCT")
    # slab reinforcement notation
    for i in range(1, 11):
        ln(m, (8+8.3+i*1.2, 20-7.5), (8+8.3+i*1.2, 20+7.5), "FURN")
    for i in range(1, 9):
        ln(m, (8+8.3, 20-7.3+i*1.7), (8+21.7, 20-7.3+i*1.7), "FURN")
    # dome opening reinforcement ring
    ci(m, 8+18.0, 20, 3.6, "STRUCT")
    ci(m, 8+18.0, 20, 3.9, "HIDDEN")
    tx(m, 8+14.0, 20+4.6, "OPENING 7200 DIA - ring bar T12", 0.3, "TEXT")
    note_block(m, 2, 9.5, [
        "S1: 150 mm slab, T10 @150 c/c bottom both ways; T10 @200 c/c top over supports.",
        "B1: 230x450, 2-T16 top / 2-T16 bottom, T8 stirrups @150 c/c.",
        "Gallery slab at +3.60 m: 150 mm, similar reinforcement - verify separately.",
        "Dome ring beam 300x450 around opening; check punching shear at columns.",
    ])
    doc.saveas(os.path.join(OUT_S, "S-200_Floor_Framing_Slab_Plan.dxf"))
    print("S-200 done")


# ------------------------------- S-300 -----------------------------------
def s300():
    doc, m = sheet("COLUMN LAYOUT & SCHEDULES", "1:100 / NTS", "S-300")
    tx(m, 2, 42.5, "S-300  COLUMN LAYOUT, SCHEDULE & TYPICAL REINFORCEMENT", 0.7, "TEXT")
    us, vs = grid(m, 8, 20, 1.0)
    cols = [(u, v) for u in (12.5, 16.5, 20.5) for v in (-4.5, 4.5)] + \
           [(u, v) for u in (8, 22) for v in (-8, 8)]
    for u, v in cols:
        interior = u in (12.5, 16.5, 20.5)
        s = 0.225 if interior else 0.2
        box(m, 8+u-s, 20+v-s, 8+u+s, 20+v+s, "STRUCT")
        tx(m, 8+u-s-0.1, 20+v+s+0.15, "C1" if interior else "C2", 0.28, "TEXT")
    # column elevation C1
    tx(m, 42, 39, "TYPICAL C1 ELEVATION", 0.45, "TEXT")
    box(m, 44, 22, 48, 36, "WALL2")
    for x in (44.3, 47.7):
        ln(m, (x, 22.3), (x, 35.7), "STRUCT")
    for i in range(11):
        yy = 22.5 + i*1.2
        pl(m, [(44.3, yy), (47.7, yy), (47.9, yy+0.25), (44.1, yy+0.25)], "STRUCT", close=True)
    dimv(m, 50, 22, 36, "4500", 48)
    tx(m, 42, 20.5, "C1: 450x450, 4-T20, T8 ties @150 c/c", 0.32, "TEXT")
    tx(m, 42, 19.4, "(ties @100 within beam-column joints)", 0.3, "TEXT")
    rows = [
        ["MARK", "SIZE", "MAIN BARS", "TIES", "LOCATION"],
        ["C1", "450x450", "4-T20", "T8 @150", "6 interior columns"],
        ["C2", "400x400", "4-T16", "T8 @150", "4 corner columns"],
        ["CW", "250 wall", "T12 @200 e.f.", "T8 @200", "minaret core"],
    ]
    table(m, 2, 17, [6, 9, 12, 10, 18], rows, 0.9, 0.3)
    note_block(m, 42, 17, [
        "Main bars to be continued through beams; splice only in middle third.",
        "Confined ties at beam-column joints at 100 mm c/c.",
        "Column reinforcement to be verified for axial + biaxial bending.",
    ], h=0.3, gap=0.62)
    doc.saveas(os.path.join(OUT_S, "S-300_Column_Schedules.dxf"))
    print("S-300 done")


# ------------------------------- S-400 -----------------------------------
def s400():
    doc, m = sheet("BEAM ELEVATIONS & SCHEDULES", "NTS", "S-400")
    tx(m, 2, 42.5, "S-400  BEAM ELEVATIONS, SECTIONS & STIRRUP SCHEDULE", 0.7, "TEXT")
    tx(m, 3, 38.5, "TYPICAL B1 ELEVATION (4000 CLEAR SPAN)", 0.45, "TEXT")
    box(m, 4, 30, 34, 32, "WALL2")
    box(m, 4, 28.6, 34, 30, "WALL2")
    for y in (30.3, 30.9):
        ln(m, (4.2, y), (33.8, y), "STRUCT")
    for y in (29.1, 29.4, 29.7):
        ln(m, (4.2, y), (33.8, y), "STRUCT")
    for i in range(27):
        x = 4.4 + i*1.1
        ln(m, (x, 29.0), (x+0.3, 31.0), "STRUCT")
    dim(m, 4, 34, 27.4, "4000", 28.6)
    tx(m, 4, 25.9, "Top 2-T16 / Bottom 2-T16 / Stirrups T8 @150 (T8 @100 near supports)", 0.34, "TEXT")
    # beam section
    tx(m, 40, 38.5, "SECTION B1", 0.45, "TEXT")
    box(m, 42, 30, 45, 32, "WALL2")
    for x in (42.2, 44.8):
        ci(m, x, 30.7, 0.13, "STRUCT")
        ci(m, x, 31.3, 0.13, "STRUCT")
    pl(m, [(42.2,30.5),(44.8,30.5),(44.8,31.5),(42.2,31.5)], "STRUCT", close=True)
    dim(m, 42, 45, 28.8, "230", 30)
    dimv(m, 46, 30, 32, "450", 45)
    rows = [
        ["MARK", "SPAN", "SIZE", "TOP", "BOTTOM", "STIRRUPS"],
        ["B1", "4000", "230x450", "2-T16", "2-T16", "T8 @150"],
        ["B2", "9000", "230x500", "2-T20", "3-T20", "T8 @150"],
        ["GB1", "4000", "230x450", "2-T16", "2-T16", "T8 @150"],
    ]
    table(m, 3, 23, [7, 8, 10, 9, 9, 12], rows, 1.0, 0.3)
    note_block(m, 3, 18, [
        "Stirrup spacing 100 mm c/c for a distance of d from each support.",
        "All beams are preliminary: check flexure, shear, deflection and torsion in detailed design.",
        "Beam depths may need revision after 3D analysis; do not fabricate reinforcement from this sheet.",
    ])
    doc.saveas(os.path.join(OUT_S, "S-400_Beam_Elevations_Schedules.dxf"))
    print("S-400 done")


# ------------------------------- S-500 -----------------------------------
def s500():
    doc, m = sheet("MISCELLANEOUS & SPECIAL DETAILS", "NTS", "S-500")
    tx(m, 2, 42.5, "S-500  STAIR, WUDU TANK, PARAPET & CANOPY DETAILS", 0.7, "TEXT")
    # stair
    tx(m, 3, 39, "A. STAIR TO WOMEN'S GALLERY", 0.45, "TEXT")
    pts = [(3, 30)]
    for i in range(10):
        pts.append((3+(i+1)*0.6, 30))
        pts.append((3+(i+1)*0.6, 30+(i+1)*0.34))
    pl(m, pts, "DETAIL")
    box(m, 9, 33.4, 11, 33.6, "DETAIL")
    tx(m, 3, 28.5, "TREAD 280 / RISER 170; flight checked separately", 0.3, "TEXT")
    # wudu tank
    tx(m, 15, 39, "B. WUDU / RAINWATER TANK", 0.45, "TEXT")
    box(m, 16, 30, 26, 32, "DETAIL")
    ln(m, (16, 31.4), (26, 31.4), "WATER")
    for i in range(4):
        ci(m, 17+i*2.2, 32.5, 0.2, "WATER")
    tx(m, 16, 28.5, "10 m3 provisional; structure to be designed", 0.3, "TEXT")
    # parapet
    tx(m, 30, 39, "C. ROOF PARAPET", 0.45, "TEXT")
    box(m, 31, 30, 35, 33, "DETAIL")
    box(m, 31, 32.7, 35, 33, "WALL2")
    tx(m, 31, 28.5, "900 high, 200 thick, coping with slope", 0.3, "TEXT")
    # canopy
    tx(m, 40, 39, "D. PORTICO CANOPY", 0.45, "TEXT")
    box(m, 41, 31, 49, 32, "DETAIL")
    for x in (42, 45, 48):
        ln(m, (x, 28), (x, 31), "COLUMN")
    tx(m, 41, 27, "150 slab + 4 small domes; check cantilever", 0.3, "TEXT")
    note_block(m, 2, 24, [
        "No lift provided (single-storey prayer hall + gallery); ramp not required.",
        "Overhead tank not provided; provisional underground rainwater tank shown.",
        "All miscellaneous elements require detailed structural verification.",
    ], h=0.32, gap=0.7)
    doc.saveas(os.path.join(OUT_S, "S-500_Misc_Special_Details.dxf"))
    print("S-500 done")


for fn in (s001, s002, s100, s101, s200, s300, s400, s500):
    try:
        fn()
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("FAILED", fn.__name__, e)
print("STRUCTURAL SHEETS DONE")
