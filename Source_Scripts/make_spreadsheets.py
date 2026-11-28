"""BBS, structural BOQ and component check spreadsheets (openpyxl)."""
import os, sys
sys.path.insert(0, r"E:\CAD_Tools\pylibs")
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
STRUCT = os.path.join(ROOT, "Structural")
os.makedirs(STRUCT, exist_ok=True)

HDR = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="1B5E4A")
TITLE = Font(bold=True, size=14, color="1B5E4A")
BOLD = Font(bold=True)
THIN = Border(*[Side(style="thin", color="BBBBBB")]*4)


def head(ws, row, values):
    for c, v in enumerate(values, 1):
        cell = ws.cell(row, c, v)
        cell.font = HDR
        cell.fill = FILL
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN


def finish(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[chr(64+i)].width = w
    ws.freeze_panes = "A4"


# ------------------------------- BBS -------------------------------------
wb = Workbook()
ws = wb.active
ws.title = "BBS"
ws["A1"] = "BAR BENDING SCHEDULE - PURANA DHAKA JAMI MOSQUE"
ws["A1"].font = TITLE
ws["A2"] = "Designer: S M Nazmuz Sakib | PRELIMINARY - verify after detailed design | all lengths in mm"
ws["A2"].font = Font(italic=True, size=10)
head(ws, 3, ["Mark", "Element", "Bar dia (mm)", "Shape", "Cut length (mm)",
             "Nos", "Total length (m)", "Unit wt (kg/m)", "Total wt (kg)"])
bbs = [
    ("F1-B", "Footing F1 bottom T12@150 e.w.", 12, "Straight + hooks", 1940, 26),
    ("F1-T", "Footing F1 top T10@200 e.w.", 10, "Straight + hooks", 1940, 20),
    ("F2-B", "Footing F2 bottom T12@175 e.w.", 12, "Straight + hooks", 1640, 20),
    ("F3-T&B", "Minaret raft F3 T16@150 e.w. T&B", 16, "Straight + hooks", 5220, 136),
    ("C1-M", "Column C1 main bars", 20, "Straight", 4800, 24),
    ("C1-T", "Column C1 ties T8@150", 8, "Rectangular tie", 1500, 186),
    ("C2-M", "Column C2 main bars", 16, "Straight", 4800, 16),
    ("C2-T", "Column C2 ties T8@150", 8, "Rectangular tie", 1400, 124),
    ("B1-M", "Beam B1 main bars (top+bottom)", 16, "Straight", 4200, 32),
    ("B1-S", "Beam B1 stirrups T8@150", 8, "Rectangular stirrup", 1120, 224),
    ("S1-B", "Slab S1 bottom T10@150 e.w.", 10, "Straight", 14500, 201),
    ("S1-T", "Slab S1 top T10@200 supports", 10, "Straight", 14500, 150),
    ("DR-1", "Dome ring beam T12", 12, "Straight", 6000, 16),
    ("MW-1", "Minaret core wall T12@200", 12, "Straight", 6000, 100),
]
r = 4
for mark, elem, dia, shape, cut, nos in bbs:
    ws.cell(r, 1, mark)
    ws.cell(r, 2, elem)
    ws.cell(r, 3, dia)
    ws.cell(r, 4, shape)
    ws.cell(r, 5, cut)
    ws.cell(r, 6, nos)
    ws.cell(r, 7, f"=ROUND(E{r}*F{r}/1000,2)")
    ws.cell(r, 8, f"=ROUND(C{r}*C{r}/162,3)")
    ws.cell(r, 9, f"=ROUND(G{r}*H{r},1)")
    for c in range(1, 10):
        ws.cell(r, c).border = THIN
    r += 1
ws.cell(r, 2, "TOTAL STEEL (kg)").font = BOLD
ws.cell(r, 9, f"=SUM(I4:I{r-1})").font = BOLD
ws.cell(r+1, 2, "TOTAL STEEL (tonnes)").font = BOLD
ws.cell(r+1, 9, f"=ROUND(I{r}/1000,2)").font = BOLD
finish(ws, [10, 38, 12, 18, 14, 8, 14, 14, 13])
wb.save(os.path.join(STRUCT, "BBS_Bar_Bending_Schedule.xlsx"))
print("BBS saved")

# ------------------------------- BOQ -------------------------------------
wb = Workbook()
ws = wb.active
ws.title = "Structural BOQ"
ws["A1"] = "STRUCTURAL BILL OF QUANTITIES - PURANA DHAKA JAMI MOSQUE"
ws["A1"].font = TITLE
ws["A2"] = "Designer: S M Nazmuz Sakib | INDICATIVE QUANTITIES ONLY - not a priced BOQ"
ws["A2"].font = Font(italic=True, size=10)
head(ws, 3, ["Item", "Description", "Quantity", "Unit", "Remarks"])
boq = [
    ("1", "Site fill / earthwork", 800, "m3", "Allowance"),
    ("2", "Lean concrete 75 mm", 90, "m3", "Below footings/raft"),
    ("3", "Concrete M20 - foundations", 42, "m3", "F1/F2/F3"),
    ("4", "Concrete M20 - columns", 11, "m3", "C1/C2"),
    ("5", "Concrete M20 - beams", 25, "m3", "B1/GB1"),
    ("6", "Concrete M20 - slabs (hall, gallery, roof)", 77, "m3", "150 mm thick"),
    ("7", "Concrete M20 - dome shell + drum", 12, "m3", "150 mm shell"),
    ("8", "Reinforcement steel Fe500", 5.2, "tonne", "From BBS"),
    ("9", "Formwork to concrete", 850, "m2", "Indicative"),
    ("10", "Brick masonry 250 mm", 170, "m3", "External/internal walls"),
    ("11", "Plaster (internal + external)", 2500, "m2", "20 mm"),
    ("12", "Floor and courtyard paving", 600, "m2", "Stone/terracotta"),
    ("13", "Doors / windows / jaali", 13, "nos", "3 doors, 6 windows, 4 jaali"),
    ("14", "Dome cladding + finials", 5, "nos", "1 main + 4 portico"),
    ("15", "Plumbing / wudu / drainage", 1, "LS", "Provisional"),
    ("16", "Electrical / lighting", 1, "LS", "Provisional"),
]
r = 4
for item, desc, qty, unit, rem in boq:
    for c, v in enumerate((item, desc, qty, unit, rem), 1):
        ws.cell(r, c, v).border = THIN
    r += 1
ws.cell(r, 2, "TOTAL CONCRETE (m3)").font = BOLD
ws.cell(r, 3, "=SUM(C6:C10)").font = BOLD
finish(ws, [8, 46, 12, 10, 28])
wb.save(os.path.join(STRUCT, "Structural_BOQ.xlsx"))
print("BOQ saved")

# --------------------------- COMPONENT CHECKS ----------------------------
wb = Workbook()
ws = wb.active
ws.title = "Hand Checks"
ws["A1"] = "PRELIMINARY COMPONENT CHECKS - DESIGNER: S M NAZMUZ SAKIB"
ws["A1"].font = TITLE
ws["A2"] = "Illustrative hand checks only. Full BNBC 2020 design by a licensed engineer is required."
ws["A2"].font = Font(italic=True, size=10)
head(ws, 3, ["Check", "Input / Formula", "Value", "Limit", "Status"])
checks = [
    ("Slab dead load (kN/m2)", "0.15 m x 25 kN/m3", 3.75, "-", "-"),
    ("Slab factored load (kN/m2)", "1.2(3.75+1.0)+1.6(1.5)", 8.10, "-", "-"),
    ("Slab moment 4 m span (kNm/m)", "w L2 / 10 = 8.1x16/10", 12.96, "-", "-"),
    ("Slab capacity T10@150 (kNm/m)", "0.87 fy As d approx", 24.0, 12.96, "=IF(C7>=D7,\"OK\",\"REVIEW\")"),
    ("C1 axial load (kN)", "36 m2 x 6.25 + self wt", 250, "-", "-"),
    ("C1 gross capacity (kN)", "0.4 fc Ag approx", 1620, 250, "=IF(C10>=D10,\"OK\",\"REVIEW\")"),
    ("F1 bearing stress (kN/m2)", "250 / (1.8x1.8)", 77.2, 150, "=IF(C12<=D12,\"OK\",\"REVIEW\")"),
    ("F3 minaret bearing (kN/m2)", "1800 / (5x5)", 72.0, 150, "=IF(C13<=D13,\"OK\",\"REVIEW\")"),
    ("Stair slope (deg)", "atan(170/280)", 31.3, 45, "=IF(C14<=D14,\"OK\",\"REVIEW\")"),
    ("Qibla bearing (deg)", "Dhaka -> Makkah", 277.66, "-", "-"),
]
r = 4
for name, formula, value, limit, status in checks:
    ws.cell(r, 1, name).border = THIN
    ws.cell(r, 2, formula).border = THIN
    ws.cell(r, 3, value).border = THIN
    ws.cell(r, 4, limit).border = THIN
    ws.cell(r, 5, status if status else "-").border = THIN
    r += 1
ws.cell(r+1, 1, "All checks are approximate and must be replaced by a full 3D analysis.").font = BOLD
finish(ws, [34, 34, 12, 12, 12])
wb.save(os.path.join(STRUCT, "Component_Checks.xlsx"))
print("Component checks saved")
print("SPREADSHEETS DONE")
