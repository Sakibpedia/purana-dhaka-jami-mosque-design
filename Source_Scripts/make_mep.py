"""Additional building design sheets: services, landscape and joinery details."""
from mosque_lib import *
import math

OUT_M = OUT
os.makedirs(OUT_M, exist_ok=True)


def frame(title, sheet_no, scale):
    doc, m = newdoc()
    box(m, 0, 0, 70, 48, "TITLE")
    tx(m, 1, 46.3, "PRELIMINARY DESIGN - NOT FOR CONSTRUCTION - NOT STAMPED", 0.5, "TITLE")
    tx(m, 1, 44.9, "PURANA DHAKA JAMI MOSQUE - DESIGNER: S M NAZMUZ SAKIB", 0.42, "TITLE")
    titleblock(m, 54, 1, title, scale, sheet_no)
    return doc, m


def note(m, x, y, lines, h=0.32, gap=0.62):
    for i, s in enumerate(lines):
        tx(m, x, y - i*gap, s, h, "TEXT")


# M-001 Plumbing and drainage
doc, m = frame("PLUMBING AND DRAINAGE PLAN", "M-001", "1:100")
tx(m, 2, 42, "M-001  WUDU, WATER SUPPLY, DRAINAGE AND RAINWATER", 0.65, "TEXT")
box(m, 8, -8, 22, 8, "WALL2")
box(m, -6, -8, 8, 8, "FURN")
box(m, -5, 4.5, 0, 8, "WALL2")
ci(m, -3.5, 6.5, 0.9, "WATER")
tx(m, -4.9, 7.7, "UNDERGROUND TANK 10 m3", 0.3, "TEXT")
for u in (-4.3, -3.2, -2.1, -1.0):
    ci(m, u, 5.0, 0.12, "WATER")
    pl(m, [(u, 5.2), (u, 6.2), (-2.5, 6.2)], "WATER")
pl(m, [(-2.5, 6.2), (-2.5, 9.0), (2, 9.0)], "WATER")
tx(m, -2.4, 9.4, "20 mm GI PIPE TO TAPS", 0.3, "TEXT")
for v in (-6, -2, 2, 6):
    ci(m, 10 + v*0.2, -6, 0.16, "WATER")
pl(m, [(8.5, -6), (12, -6), (16, -6), (20, -6)], "WATER")
tx(m, 9, -7.0, "FLOOR DRAIN 100 mm, SLOPE 1 IN 80", 0.3, "TEXT")
for u in (2, 6, 10, 14):
    ci(m, u, -4, 0.35, "WATER")
    tx(m, u-0.5, -3.3, "MH", 0.25, "TEXT")
pl(m, [(2, -4), (14, -4), (18, -4)], "WATER")
box(m, 18, -6, 22, -2, "WATER")
tx(m, 18.3, -2.6, "RAINWATER TANK", 0.3, "TEXT")
note(m, 2, 13, [
    "Wudu block: 8 taps, 10 cubic metre underground storage, hand pump or electric pump.",
    "Waste water to 100 mm floor drains and inspection chambers, then to existing drain.",
    "Roof and dome rainwater collected by 110 mm downpipes to the rainwater tank.",
    "All pipe sizes and falls to be confirmed by a plumbing engineer.",
])
north_arrow(m, 61, 40)
qibla_arrow(m, 48, 40, 4)
doc.saveas(os.path.join(OUT_M, "M-001_Plumbing_Drainage.dxf"))
print("M-001 done")

# E-001 Electrical and lighting
doc, m = frame("ELECTRICAL AND LIGHTING PLAN", "E-001", "1:100")
tx(m, 2, 42, "E-001  LIGHTING, POWER AND CONDUIT LAYOUT", 0.65, "TEXT")
box(m, 8, -8, 22, 8, "WALL2")
box(m, -6, -8, 8, 8, "FURN")
box(m, 14, -4, 16, -2, "STRUCT")
tx(m, 14.2, -1.5, "DB", 0.35, "TEXT")
for u in (10, 13, 16, 19, 21):
    for v in (-6, -2, 2, 6):
        ci(m, u, v, 0.18, "WATER")
        ln(m, (u-0.13, v-0.13), (u+0.13, v+0.13), "WATER")
        ln(m, (u-0.13, v+0.13), (u+0.13, v-0.13), "WATER")
for u in (0, 3, 6):
    for v in (-4, 0, 4):
        ci(m, u, v, 0.16, "WATER")
ci(m, -7, 9.5, 0.2, "WATER")
pl(m, [(15, -3), (15, 4), (19, 4)], "WATER")
pl(m, [(15, -3), (10, -3), (4, -3)], "WATER")
note(m, 2, 13, [
    "Main distribution board in a locked niche near the entrance, 230/400 V supply.",
    "Prayer hall lighting from high bay fittings, courtyard lighting from wall mounted fittings.",
    "Separate circuits for hall, gallery, courtyard, wudu block, minaret and outdoor lighting.",
    "Provide lightning protection for the 27 metre minaret, design by a specialist.",
    "Cable sizes, breaker ratings and earthing to be finalised by an electrical engineer.",
])
north_arrow(m, 61, 40)
qibla_arrow(m, 48, 40, 4)
doc.saveas(os.path.join(OUT_M, "E-001_Electrical_Lighting.dxf"))
print("E-001 done")

# F-001 Fire safety
doc, m = frame("FIRE SAFETY AND EGRESS PLAN", "F-001", "1:100")
tx(m, 2, 42, "F-001  FIRE EXTINGUISHERS, EGRESS AND EMERGENCY LIGHTING", 0.6, "TEXT")
box(m, 8, -8, 22, 8, "WALL2")
box(m, -6, -8, 8, 8, "FURN")
for u, v in [(9, -6), (21, -6), (9, 6), (21, 6), (2, 6), (2, -6)]:
    ci(m, u, v, 0.3, "STRUCT")
    tx(m, u-0.3, v-0.9, "FE", 0.28, "TEXT")
pl(m, [(15, 0), (8, 0), (0, 0), (-8, 0)], "CENTER", "DASHED")
tx(m, 1, 1.2, "ESCAPE ROUTE TO MAIN GATE", 0.32, "TEXT")
for u, v in [(10, -7), (20, -7), (10, 7), (20, 7)]:
    ci(m, u, v, 0.18, "WATER")
note(m, 2, 13, [
    "Provide 6 portable ABC fire extinguishers at the locations marked FE.",
    "Two exit doors from the prayer hall lead to the courtyard and then to the main gate.",
    "Emergency lighting at exit doors and along the escape route.",
    "No internal fire hydrant is proposed for this small single storey building.",
    "Final fire strategy to be approved by the fire service authority.",
])
north_arrow(m, 61, 40)
doc.saveas(os.path.join(OUT_M, "F-001_Fire_Safety.dxf"))
print("F-001 done")

# L-001 Landscape and site development
doc, m = frame("LANDSCAPE AND SITE DEVELOPMENT", "L-001", "1:200")
tx(m, 2, 42, "L-001  SITE DEVELOPMENT, PAVING AND PLANTING", 0.65, "TEXT")
box(m, 0, 0, 44, 34, "SITE")
pl(m, [W(-10,-12), W(24,-12), W(24,12), W(-10,12)], "SITE", close=True)
box(m, 8, -8, 22, 8, "WALL2")
box(m, -6, -8, 8, 8, "FURN")
for u, v in [(-2,-10), (4,-10), (10,-10), (-2,10), (16,10), (22,6)]:
    ci(m, u, v, 0.9, "SITE")
    ci(m, u, v, 0.35, "SITE")
for u in (-8, -4, 0, 4):
    ln(m, (u, -11), (u+2, -11), "FURN")
pl(m, [(0, -11), (0, 11)], "WATER", linetype="DASHED")
note(m, 2, 13, [
    "Paved courtyard with central fountain and shaded seating along the north wall.",
    "Local shade trees at the compound edges, away from the building foundation.",
    "Surface water falls towards the north east drain and the rainwater tank.",
    "Main gate from the east road, separate women's entry from the north lane.",
    "Planting and paving to be coordinated with the civil and drainage drawings.",
])
north_arrow(m, 61, 40)
qibla_arrow(m, 48, 40, 4)
doc.saveas(os.path.join(OUT_M, "L-001_Landscape_Site.dxf"))
print("L-001 done")

# A-008 Joinery and details
doc, m = frame("DOOR WINDOW AND JOINERY DETAILS", "A-008", "1:20 / NTS")
tx(m, 2, 42, "A-008  TYPICAL DOOR, WINDOW AND JAALI DETAILS", 0.65, "TEXT")
tx(m, 3, 39, "MAIN DOOR 1600 x 2600", 0.42, "DETAIL")
box(m, 3, 31, 6.6, 35.6, "DETAIL")
ar(m, 4.8, 35.6, 1.8, 0, 180, "DETAIL")
ln(m, (3.2, 31), (3.2, 35.6), "DETAIL")
ln(m, (6.4, 31), (6.4, 35.6), "DETAIL")
for i in range(4):
    ln(m, (3.2+i*0.8, 31), (3.2+i*0.8, 35.4), "FURN")
tx(m, 3, 29.8, "Teak or approved timber, arched head, ironmongery", 0.3, "TEXT")
tx(m, 12, 39, "WINDOW 1200 x 2600 WITH JAALI", 0.42, "DETAIL")
box(m, 12, 31, 14.4, 35.6, "DETAIL")
ar(m, 13.2, 35.6, 1.2, 0, 180, "DETAIL")
for i in range(1, 7):
    ln(m, (12.1, 31+i*0.65), (14.3, 31+i*0.65), "FURN")
for i in range(1, 4):
    ln(m, (12.1+i*0.55, 31), (12.1+i*0.55, 35.5), "FURN")
tx(m, 12, 29.8, "Terracotta jaali infill, MS frame, clear glass shutter", 0.3, "TEXT")
tx(m, 22, 39, "MIHRAB TILE PANEL", 0.42, "DETAIL")
box(m, 22, 31, 27, 36, "DETAIL")
for i in range(1, 8):
    ln(m, (22+i*0.6, 31), (22+i*0.6, 36), "FURN")
for i in range(1, 8):
    ln(m, (22, 31+i*0.6), (27, 31+i*0.6), "FURN")
tx(m, 22, 29.8, "Calligraphic tile panel to be designed by artist", 0.3, "TEXT")
note(m, 2, 26, [
    "All dimensions in millimetres unless noted.",
    "Timber to be seasoned and treated. Ironmongery to be rust resistant.",
    "Finishes and colours to be approved by the client before ordering.",
    "Joinery details are preliminary and must be developed by the architect.",
])
doc.saveas(os.path.join(OUT_M, "A-008_Door_Window_Details.dxf"))
print("A-008 done")
print("MEP SHEETS DONE")
