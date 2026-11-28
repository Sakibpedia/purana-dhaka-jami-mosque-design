"""Compile all reports, sheets and previews into one PDF design book."""
import os, sys, csv
sys.path.insert(0, r"E:\CAD_Tools\pylibs")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from pypdf import PdfWriter, PdfReader

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
TMP = r"E:\CAD_Tools\_book_tmp"
os.makedirs(TMP, exist_ok=True)
writer = PdfWriter()

order = [
    "Design_Report.pdf",
    "Structural_Design_Calculation_Report.pdf",
    "Technical_Specifications.pdf",
    "01_Site_Plan.pdf", "02_Ground_Floor_Plan.pdf", "03_Gallery_Roof_Plan.pdf",
    "04_Elevations.pdf", "05_Sections.pdf", "06_Structural_Plan.pdf", "07_Details.pdf",
    "08_3D_View_Entrance.png", "09_3D_View_Aerial.png",
    "Structural\\S-001_General_Notes_Legends.pdf",
    "Structural\\S-002_Typical_Standard_Details.pdf",
    "Structural\\S-100_Foundation_Plan.pdf",
    "Structural\\S-101_Foundation_Schedules_Sections.pdf",
    "Structural\\S-200_Floor_Framing_Slab_Plan.pdf",
    "Structural\\S-300_Column_Schedules.pdf",
    "Structural\\S-400_Beam_Elevations_Schedules.pdf",
    "Structural\\S-500_Misc_Special_Details.pdf",
]

# analysis summary page as PDF
ana_pdf = os.path.join(TMP, "Analysis_Summary.pdf")
fig = plt.figure(figsize=(12, 16), facecolor="white")
fig.text(0.06, 0.95, "3D ANALYSIS SUMMARY - S M Nazmuz Sakib", fontsize=20,
         weight="bold", color="#1B5E4A")
fig.text(0.06, 0.925, "Preliminary 3D stiffness + modal analysis - kN, m, s units", fontsize=11)
with open(os.path.join(ROOT, "Analysis", "Analysis_3D_Results.csv")) as f:
    rows = list(csv.reader(f))
text = "\n".join(" | ".join(r) for r in rows[:60])
fig.text(0.06, 0.90, text, fontsize=7.5, va="top", family="monospace")
fig.text(0.06, 0.03, "NOT a signed design. Validate with licensed engineer and full BNBC 2020 analysis.",
         fontsize=9, color="#B00000")
fig.savefig(ana_pdf, format="pdf")
plt.close(fig)

ANA_DIR = os.path.join(ROOT, "Analysis")

open_pdf = os.path.join(TMP, "Open_Solver_Summary.pdf")
fig = plt.figure(figsize=(12, 16), facecolor="white")
fig.text(0.06, 0.95, "OPEN-SOURCE SOLVER RESULTS - S M Nazmuz Sakib",
         fontsize=18, weight="bold", color="#1B5E4A")
y = 0.90
for title, fn in [("CalculiX 2.22", "CalculiX_Results.csv"),
                  ("OpenSeesPy 3.8", "OpenSees_Results.csv")]:
    p = os.path.join(ANA_DIR, fn)
    fig.text(0.06, y, title, fontsize=13, weight="bold")
    y -= 0.025
    if os.path.exists(p):
        with open(p) as f:
            txt = "\n".join(" | ".join(r) for r in list(csv.reader(f))[:28])
        fig.text(0.06, y, txt, fontsize=7.2, va="top", family="monospace")
    y -= 0.42
fig.text(0.06, 0.03, "Free alternatives to ETABS / SAP2000 / STAAD / SAFE / Revit / Navisworks.",
         fontsize=9, color="#1B5E4A")
fig.savefig(open_pdf, format="pdf")
plt.close(fig)

for name in ["Analysis_Summary.pdf", "Open_Solver_Summary.pdf", "Analysis\\Clash_Report.pdf"] + \
            [n for n in order if not n.endswith(".html")]:
    path = open_pdf if name == "Open_Solver_Summary.pdf" else (
        ana_pdf if name == "Analysis_Summary.pdf" else os.path.join(ROOT, name))
    if not os.path.exists(path):
        print("MISSING:", name)
        continue
    if path.lower().endswith(".png"):
        im = Image.open(path).convert("RGB")
        pdfp = os.path.join(TMP, os.path.basename(path) + ".pdf")
        im.save(pdfp, "PDF", resolution=120)
        path = pdfp
    try:
        reader = PdfReader(path)
        for pg in reader.pages:
            writer.add_page(pg)
        print("Added:", name, len(reader.pages), "page(s)")
    except Exception as e:
        print("FAILED:", name, repr(e))

out = os.path.join(ROOT, "Mosque_Complete_Design_Book.pdf")
with open(out, "wb") as f:
    writer.write(f)
print("BOOK PAGES:", len(writer.pages), "->", out)
