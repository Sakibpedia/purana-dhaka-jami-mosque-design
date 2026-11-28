"""Door/window, finishes and MEP schedules as Excel workbooks."""
import os, sys
sys.path.insert(0, r"E:\CAD_Tools\pylibs")
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
HEAD = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="1B5E4A")


def build(name, title, headers, rows, widths):
    wb = Workbook()
    ws = wb.active
    ws.title = title[:28]
    ws["A1"] = title
    ws["A1"].font = Font(bold=True, size=13)
    ws["A2"] = "Designer: S M Nazmuz Sakib | Preliminary design, sizes to be verified"
    ws["A2"].font = Font(italic=True, size=10)
    for c, v in enumerate(headers, 1):
        cell = ws.cell(4, c, v)
        cell.font = HEAD
        cell.fill = FILL
    for r, row in enumerate(rows, 5):
        for c, v in enumerate(row, 1):
            ws.cell(r, c, v)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    wb.save(os.path.join(ROOT, name))
    print(name)


build("Door_Window_Schedule.xlsx",
      "DOOR AND WINDOW SCHEDULE - PURANA DHAKA JAMI MOSQUE",
      ["Mark", "Location", "Size mm", "Type", "Material", "Remarks"],
      [
          ("D1", "Main entrance", "1600 x 2600", "Arched double door", "Teak", "3 nos, courtyard side"),
          ("D2", "Women's entry", "1200 x 2400", "Flush door", "Teak", "1 no, north side"),
          ("D3", "Toilet", "900 x 2100", "Flush door", "Teak", "3 nos"),
          ("D4", "Wudu store", "900 x 2100", "Flush door", "Teak", "1 no"),
          ("W1", "Prayer hall sides", "2200 x 2600", "Arched with jaali", "MS and terracotta", "6 nos"),
          ("W2", "Gallery", "1500 x 1800", "Rectangular with jaali", "MS and terracotta", "2 nos"),
          ("J1", "Courtyard screen", "1200 x 2400", "Jaali panel", "Terracotta", "4 nos"),
      ], [8, 20, 16, 22, 20, 28])

build("Finishes_Schedule.xlsx",
      "FINISHES SCHEDULE - PURANA DHAKA JAMI MOSQUE",
      ["Element", "Internal finish", "External finish", "Material", "Remarks"],
      [
          ("Prayer hall floor", "Stone tile 40 mm", "Not applicable", "Local stone", "Over 25 mm bedding"),
          ("Courtyard", "Stone or terracotta paving", "Not applicable", "Local stone", "Slope to drains"),
          ("Main walls", "Lime plaster and paint", "Lime plaster and wash", "Brick 375 mm", "Breathable finish"),
          ("Mihrab wall", "Calligraphic tile panel", "Lime plaster", "Ceramic tile", "Artist to design panel"),
          ("Dome", "Painted plaster", "Green tile or paint", "RC shell", "Waterproof membrane"),
          ("Minaret", "Plaster and paint", "Plaster and paint", "RC core", "Finial in metal"),
          ("Doors", "Polished timber", "Polished timber", "Teak", "Ironmongery rust resistant"),
          ("Windows", "MS frame and jaali", "MS frame and jaali", "Terracotta and glass", "2 coats anti rust"),
          ("Roof", "Waterproof plaster", "Waterproof tiles", "RC slab", "1 in 20 fall"),
      ], [18, 24, 24, 22, 30])

build("MEP_BOQ.xlsx",
      "MEP AND SERVICES BOQ - PURANA DHAKA JAMI MOSQUE",
      ["Item", "Description", "Quantity", "Unit", "Remarks"],
      [
          ("1", "Underground water tank 10 m3", 1, "no", "Wudu block"),
          ("2", "Rainwater tank", 1, "no", "East side"),
          ("3", "GI water pipe 20 mm", 60, "m", "Wudu supply"),
          ("4", "PVC drain pipe 100 mm", 70, "m", "Floor drains"),
          ("5", "PVC rainwater pipe 110 mm", 30, "m", "Roof and dome"),
          ("6", "Inspection chambers", 12, "no", "450 mm diameter"),
          ("7", "Distribution board", 1, "no", "Main entrance niche"),
          ("8", "Lighting points", 32, "no", "Hall, gallery, courtyard"),
          ("9", "Power points", 10, "no", "Service areas"),
          ("10", "Conduit and cabling", 400, "m", "Concealed surface"),
          ("11", "ABC fire extinguishers", 6, "no", "Marked FE on F-001"),
          ("12", "Emergency light fittings", 8, "no", "Exit routes"),
          ("13", "Lightning protection", 1, "ls", "Minaret, by specialist"),
          ("14", "Shade trees", 6, "no", "Compound edge"),
          ("15", "Courtyard paving", 224, "m2", "Stone or terracotta"),
      ], [8, 34, 12, 10, 30])
