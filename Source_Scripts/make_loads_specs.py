"""Load calculation workbook, set-out coordinates, technical specifications DOCX."""
import os, sys, math, csv
sys.path.insert(0, r"E:\CAD_Tools\pylibs")
sys.path.insert(0, r"E:\CAD_Tools")
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from docx import Document
from docx.shared import Pt, RGBColor

from mosque_lib import W, QIBLA_DEG, COL_US, COL_VS, OUT

ANA = os.path.join(OUT, "Analysis")
HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="1B5E4A")

# ------------------------- LOAD CALC WORKBOOK -----------------------------
wb = Workbook()
ws = wb.active
ws.title = "Load Calculations"
ws["A1"] = "LOAD CALCULATIONS - PURANA DHAKA JAMI MOSQUE - S M Nazmuz Sakib"
ws["A1"].font = Font(bold=True, size=14)
ws["A2"] = "Preliminary hand calculations - full BNBC 2020 design by licensed engineer required."
ws["A2"].font = Font(italic=True, size=10)
for c, v in enumerate(["Item", "Basis", "Value", "Unit"], 1):
    x = ws.cell(4, c, v); x.font = HEAD; x.fill = FILL
rows = [
    ("Slab thickness", "assumed", 0.15, "m"),
    ("Concrete unit weight", "M20", 25.0, "kN/m3"),
    ("Slab self weight", "0.15 x 25", "=C5*C6", "kN/m2"),
    ("Finishes", "allowance", 1.0, "kN/m2"),
    ("Total dead load", "=C7+C8", "=C7+C8", "kN/m2"),
    ("Live - prayer hall", "BNBC assembly", 2.0, "kN/m2"),
    ("Live - gallery", "BNBC assembly", 3.0, "kN/m2"),
    ("Live - roof", "accessible roof", 1.5, "kN/m2"),
    ("Wind speed", "Dhaka approx", 44.0, "m/s"),
    ("Wind pressure q", "0.613*V^2/1000", "=0.613*C13^2/1000", "kN/m2"),
    ("Wind force (qibla wall 16x12)", "=C14*16*12", "=C14*192", "kN"),
    ("Seismic coefficient", "zone II approx", 0.08, "fraction"),
    ("Seismic base shear", "=C16*18000", "=C16*18000", "kN"),
]
r = 5
for item, basis, val, unit in rows:
    ws.cell(r, 1, item)
    ws.cell(r, 2, basis)
    ws.cell(r, 3, val)
    ws.cell(r, 4, unit)
    r += 1
ws.cell(r+1, 1, "LOAD COMBINATIONS").font = Font(bold=True, size=12)
r += 2
for c, v in enumerate(["Combo", "Expression", "Factored dead", "Factored live", "Total kN/m2"], 1):
    x = ws.cell(r, c, v); x.font = HEAD; x.fill = FILL
combos = [
    ("C1", "1.4D", "=1.4*C9", 0),
    ("C2", "1.2D+1.6L", "=1.2*C9", "=1.6*C10"),
    ("C3", "1.2D+1.3W", "=1.2*C9", "=1.3*C14"),
    ("C4", "0.9D+1.3W", "=0.9*C9", "=1.3*C14"),
    ("C5", "1.2D+1.0L+1.0E", "=1.2*C9", "=C10+C17"),
]
for cb, expr, d, l in combos:
    r += 1
    ws.cell(r, 1, cb); ws.cell(r, 2, expr)
    ws.cell(r, 3, d); ws.cell(r, 4, l)
    ws.cell(r, 5, f"=C{r}+D{r}")
for i, w in enumerate([22, 24, 16, 10, 16]):
    ws.column_dimensions[chr(65+i)].width = w
wb.save(os.path.join(ANA, "Load_Calculations.xlsx"))
print("Load workbook saved")

# ------------------------- SET-OUT COORDINATES ----------------------------
with open(os.path.join(ANA, "Setout_Coordinates.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Point", "Local u (m)", "Local v (m)", "Site East (m)", "Site North (m)", "Level (m)"])
    for u in COL_US:
        for v in COL_VS:
            e, n = W(u, v)
            w.writerow([f"C_{u}_{v}", u, v, round(e, 3), round(n, 3), 0.75])
    for nm, u, v, z in [("MIHRAB", 21.625, 0, 0.75), ("MINARET", -7.0, 9.5, 0.0),
                        ("MAIN_GATE", -10.0, 0.0, 0.0), ("FOUNTAIN", 1.0, 0.0, 0.15),
                        ("DOME_CENTRE", 18.0, 0.0, 11.4)]:
        e, n = W(u, v)
        w.writerow([nm, u, v, round(e, 3), round(n, 3), z])
    w.writerow([])
    w.writerow(["QIBLA bearing from true north (deg)", round(QIBLA_DEG, 2)])
print("Set-out coordinates saved")

# ------------------------- TECHNICAL SPECIFICATIONS -----------------------
d = Document()
p = d.add_paragraph(); p.alignment = 1
r = p.add_run("TECHNICAL SPECIFICATIONS\nPURANA DHAKA JAMI MOSQUE")
r.bold = True; r.font.size = Pt(18); r.font.color.rgb = RGBColor(0x1B,0x5E,0x4A)
p = d.add_paragraph(); p.alignment = 1
r = p.add_run("Designer: S M Nazmuz Sakib | PRELIMINARY - NOT FOR CONSTRUCTION")
r.bold = True; r.font.size = Pt(11); r.font.color.rgb = RGBColor(0xB0,0,0)
d.add_paragraph()
sections = [
    ("1. SCOPE & CODES", [
        "Works include reinforced concrete frame, masonry infill, plaster, paving, dome, minaret and wudu block.",
        "Reference codes: BNBC 2020; ACI 318-19 (supplementary); ASTM material standards where applicable.",
        "All work to be executed under a licensed engineer. This document is a concept specification only.",
    ]),
    ("2. CONCRETE", [
        "Grade M20 (f'c = 20 MPa). Water-cement ratio not to exceed 0.50; design mix to be approved.",
        "Machine mixing and mechanical vibration required. Slump 75-100 mm for reinforced members.",
        "Batching by weight. Cubes tested at 7 and 28 days; acceptance as per BNBC.",
        "Curing: continuous wet curing for at least 14 days for cement concrete.",
        "Cover: 50 mm footings, 40 mm columns, 30 mm beams, 20 mm slabs.",
    ]),
    ("3. REINFORCEMENT", [
        "Fe500 (fy = 500 MPa) deformed bars. Mill test certificates required.",
        "Store off ground, covered and dry. Clean rust/oil before use.",
        "Lap splices: 40d in tension, 30d in compression; stagger splices in middle third.",
        "Hooks: 90-degree bend with 12d tail; stirrup/tie hooks 135 degrees with 10d tail.",
        "Bending tolerances: +/- 5 mm in cut length, +/- 10 mm in shape dimensions.",
    ]),
    ("4. FORMWORK & TOLERANCES", [
        "Formwork to be rigid, watertight and braced; dimensions within +/- 5 mm.",
        "Removal: sides after 24-48 h; soffits after 7 days (props retained as engineered).",
        "Construction joints to be roughened, cleaned and wetted before successive pours.",
    ]),
    ("5. MASONRY & PLASTER", [
        "First-class burnt clay bricks, compressive strength as per BNBC; mortar 1:6 (cement:sand).",
        "Walls to be plumb within 10 mm per storey; cure masonry for at least 7 days.",
        "Plaster 20 mm thick in two coats; curing minimum 7 days; no plaster over wet joints.",
    ]),
    ("6. WATERPROOFING & DRAINAGE", [
        "Roof and dome to be waterproofed with approved membrane + 1:20 fall to drains.",
        "Wudu tank and underground tank to be water-tight with internal waterproof plaster.",
        "Plinth +0.60 m and courtyard sloped to drains for monsoon flood resilience.",
    ]),
    ("7. FINISHES", [
        "Floors: stone/terracotta tiles over 25 mm bedding; courtyard 40 mm thick paving.",
        "Walls: lime/cement plaster with breathable paint; internal mihrab finish as approved.",
        "Jaali screens: terracotta or RC precast units; timber/steel doors and window frames as scheduled.",
    ]),
    ("8. SERVICES (PROVISIONAL)", [
        "Electrical, lighting, plumbing, drainage and fire provisions to be designed separately.",
        "Provide lightning protection for the 27 m minaret (to be designed by specialist).",
    ]),
    ("9. QUALITY ASSURANCE", [
        "All materials to be tested and approved before use; maintain site test registers.",
        "Concrete cube testing, steel testing and dimension checks at each structural stage.",
        "Final structural drawings and calculations must be signed by a licensed engineer.",
    ]),
]
for title, items in sections:
    h = d.add_heading(title, level=1)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1B,0x5E,0x4A)
    for s in items:
        d.add_paragraph(s, style="List Bullet")
d.add_paragraph()
t = d.add_table(rows=1, cols=2); t.style = "Light Grid Accent 1"
t.rows[0].cells[0].text = "Designed by"; t.rows[0].cells[1].text = "S M Nazmuz Sakib (concept)"
t.add_row().cells[0].text = "Status"; t.add_row().cells[1].text = "Preliminary - unsigned, unsealed"
path = os.path.join(OUT, "Technical_Specifications.docx")
d.save(path)
print("Specs saved:", path)
