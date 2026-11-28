"""Design Basis / Calculation Report as DOCX (converted to PDF with LibreOffice)."""
import os, sys, csv
sys.path.insert(0, r"E:\CAD_Tools\pylibs")
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
ANA = os.path.join(ROOT, "Analysis")
doc = Document()

for style in doc.styles:
    if style.name == "Normal":
        style.font.name = "Calibri"
        style.font.size = Pt(10.5)


def h(text, level=1):
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        run.font.color.rgb = RGBColor(0x1B, 0x5E, 0x4A)
    return p


def para(text, bold=False, italic=False):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    return p


def table(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Light Grid Accent 1"
    for i, x in enumerate(headers):
        t.rows[0].cells[i].text = str(x)
    for row in rows:
        c = t.add_row().cells
        for i, x in enumerate(row):
            c[i].text = str(x)
    return t


# Title page
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("PURANA DHAKA JAMI MOSQUE")
r.bold = True
r.font.size = Pt(24)
r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x4A)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("STRUCTURAL DESIGN CALCULATION REPORT")
r.bold = True
r.font.size = Pt(17)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("PRELIMINARY / CONCEPT STAGE - NOT STAMPED - NOT FOR CONSTRUCTION")
r.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(0xB0, 0x00, 0x00)
doc.add_paragraph()
table(["Field", "Value"], [
    ("Project", "Neighbourhood Jami Mosque, Purana Dhaka, Bangladesh"),
    ("Designer", "S M Nazmuz Sakib"),
    ("Date", "28 November 2026"),
    ("Design stage", "Concept / preliminary study"),
    ("Status", "NOT signed, NOT sealed, NOT permit-ready"),
    ("Code basis", "BNBC 2020 (supplementary reference ACI 318-19)"),
])
doc.add_page_break()

h("1. DESIGN BASIS REPORT (DBR)", 1)
para("This report summarises the preliminary structural basis for the mosque design. "
     "It is a CAD-assisted concept study and must be replaced by a full code-compliant design "
     "and analysis carried out and signed by a licensed structural engineer in Bangladesh.")
h("1.1 Building geometry", 2)
table(["Item", "Value"], [
    ("Assumed plot", "44.00 m x 34.00 m = 1,496 m2 (no survey supplied)"),
    ("Prayer hall", "14.00 m x 16.00 m, clear height 4.65 m"),
    ("Qibla bearing", "277.66 deg from true north (Dhaka -> Makkah)"),
    ("Gallery", "4.125 m x 15.25 m at +3.60 m"),
    ("Dome", "7.20 m diameter, springing +6.90 m, crown +11.20 m"),
    ("Minaret", "27.00 m shaft + 2.00 m finial (total +29.00 m)"),
    ("Courtyard", "14.00 m x 16.00 m at +0.15 m"),
])
h("1.2 Materials and assumptions", 2)
table(["Item", "Assumption"], [
    ("Concrete", "M20, f'c = 20 MPa"),
    ("Reinforcement", "Fe500, fy = 500 MPa"),
    ("Cover", "50 footing / 40 column / 30 beam / 20 slab (mm)"),
    ("Soil bearing", "150 kN/m2 ASSUMED - geotechnical test required"),
    ("Concrete unit weight", "25 kN/m3"),
    ("Wind", "approx 44 m/s basic gust (verify BNBC 2020 wind map)"),
    ("Seismic", "Dhaka zone II (moderate) - site class to be confirmed"),
])
h("1.3 Loads and combinations", 2)
table(["Load", "Value"], [
    ("Dead - slab self weight", "0.15 x 25 = 3.75 kN/m2"),
    ("Dead - finishes", "1.00 kN/m2"),
    ("Live - prayer hall", "2.00 kN/m2"),
    ("Live - gallery", "3.00 kN/m2"),
    ("Live - roof", "1.50 kN/m2"),
    ("Live - stair", "2.00 kN/m2"),
    ("Combination 1", "1.4D"),
    ("Combination 2", "1.2D + 1.6L"),
    ("Combination 3", "1.2D + 1.3W"),
    ("Combination 4", "0.9D + 1.3W"),
    ("Combination 5", "1.2D + 1.0L + 1.0E"),
])

doc.add_page_break()
h("2. GLOBAL ANALYSIS", 1)
para("No ETABS / STAAD.Pro / SAP2000 native model is supplied because those applications are not "
     "available in this environment. A neutral geometry/load model (JSON + CSV) is supplied in the "
     "Analysis folder for import, together with an illustrative 2D stiffness-method frame analysis "
     "of the transverse frame at grid u = 16.5 m. The 2D check does NOT replace a 3D lateral analysis "
     "(drift, torsion, P-delta, base shear scaling), which remains mandatory.")
para("Illustrative 2D frame results (service + factored gravity and 5 kN wind per roof node):")
try:
    with open(os.path.join(ANA, "Frame_Analysis_Results.csv")) as f:
        rows = list(csv.reader(f))
    disp = [r for r in rows if r and r[0].startswith("N")][:8]
    table(["Node", "Horizontal (mm)", "Vertical (mm)", "Rotation (rad)"],
          [(r[0], r[1], r[2], r[3]) for r in disp])
except Exception as e:
    para("Results unavailable: " + str(e))
para("Maximum horizontal roof displacement: ~1.31 mm; maximum vertical displacement: ~0.15 mm. "
     "Total computed vertical reaction: ~259 kN. These values are indicative only.")

h("3. MEMBER DESIGN SUMMARIES (ILLUSTRATIVE)", 1)
h("3.1 Slab S1 (150 mm)", 2)
table(["Check", "Value"], [
    ("Factored load", "1.2(3.75+1.00)+1.6(1.50) = 8.10 kN/m2"),
    ("Moment (4 m simple span)", "wL2/10 = 12.96 kNm/m"),
    ("Steel T10 @150 c/c", "As = 523 mm2/m"),
    ("Approx. capacity", "~24 kNm/m > 12.96 kNm/m - OK at concept stage"),
    ("Outstanding", "deflection, punching shear at columns, top steel at supports"),
])
h("3.2 Column C1 (450 x 450)", 2)
table(["Check", "Value"], [
    ("Tributary area", "4.0 m x 9.0 m = 36 m2"),
    ("Axial load", "~250 kN including self weight"),
    ("Gross capacity (0.4 f'c Ag)", "~1,620 kN > 250 kN - OK at concept stage"),
    ("Proposed reinforcement", "4-T20 with T8 ties @150 mm"),
    ("Outstanding", "biaxial bending, slenderness, joint confinement, lap splices"),
])
h("3.3 Beam B1 (230 x 450)", 2)
table(["Check", "Value"], [
    ("Span", "4.00 m"),
    ("Proposed steel", "2-T16 top, 2-T16 bottom, T8 stirrups @150"),
    ("Outstanding", "flexure, shear, deflection and torsion to be checked in 3D"),
])
h("3.4 Minaret", 2)
table(["Check", "Value"], [
    ("Height", "27 m + finial"),
    ("Estimated weight", "~1,800 kN"),
    ("Raft F3", "5.0 x 5.0 x 0.9 m"),
    ("Bearing", "1,800 / 25 = ~72 kN/m2 < 150 kN/m2 assumed"),
    ("Outstanding", "wind overturning, vortex shedding, crack control, anchorage to footing"),
])

h("4. FOUNDATION CHECKS", 1)
table(["Foundation", "Size", "Load", "Bearing", "Status (concept)"], [
    ("F1 interior", "1800x1800x600", "~250 kN", "~77 kN/m2", "OK vs assumed 150"),
    ("F2 corner", "1500x1500x600", "~110 kN", "~49 kN/m2", "OK vs assumed 150"),
    ("F3 minaret", "5000x5000x900", "~1800 kN", "~72 kN/m2", "OK vs assumed 150"),
])
para("All bearing values depend entirely on the assumed soil capacity. A geotechnical report is "
     "required; settlement and uplift must also be checked.")

h("5. DRAWING & FILE INDEX", 1)
table(["File", "Description"], [
    ("S-001", "General notes, materials, cover, laps, soil capacity, load combinations"),
    ("S-002", "Typical rebar hooks, joints, slab openings, construction joints"),
    ("S-100", "Foundation / grade beam plan"),
    ("S-101", "Foundation schedule and sections"),
    ("S-200", "Floor framing and slab reinforcement plan"),
    ("S-300", "Column layout, schedule and typical reinforcement"),
    ("S-400", "Beam elevations, sections and stirrup schedule"),
    ("S-500", "Stair, tank, parapet, canopy details"),
    (".dwg files", "All 15 drawing sheets also supplied as verified DWG"),
    ("BBS / BOQ / Component Checks", "Excel spreadsheets"),
    ("Analysis/STAAD_Model.std", "STAAD.Pro command-file deck"),
    ("Analysis/SAP2000_Model.s2k / ETABS_Model.e2k / SAFE_Model.f2k", "CSI text exchange templates"),
    ("Analysis/Neutral_Analysis_Model.*", "Importable geometry/loads + 2D frame results"),
    ("10_FreeCAD_3D_Model.FCStd / 11_Model.step / 12_Model.ifc", "3D model exchange files"),
])

h("6. LIMITATIONS AND REQUIRED ACTIONS", 1)
for s in [
    "This document is NOT a stamped design and cannot be submitted to RAJUK or any authority.",
    "No geotechnical investigation, topographic survey or flood-level study was available.",
    "Full 3D analysis (ETABS/STAAD/SAP2000) with wind and seismic lateral loads is required.",
    "Foundation design must be reworked after soil test; wind uplift of minaret must be checked.",
    "Reinforcement details must be completed and checked against BNBC 2020 before construction.",
    "A licensed structural engineer must review, sign and seal all drawings and calculations.",
]:
    doc.add_paragraph(s, style="List Bullet")

doc.add_paragraph()
table(["Role", "Name / Status"], [
    ("Designed by", "S M Nazmuz Sakib (CAD-assisted concept)"),
    ("Checked by", "________________ (licensed structural engineer)"),
    ("Sealed / stamped", "NO - preliminary concept only"),
])

path = os.path.join(ROOT, "Structural_Design_Calculation_Report.docx")
doc.save(path)
print("DOCX SAVED:", path)
