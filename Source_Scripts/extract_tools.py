import os, sys, zipfile
sys.path.insert(0, r"E:\CAD_Tools\pylibs")
import py7zr

DL = r"E:\CAD_Tools\_downloads"
ROOT = r"E:\CAD_Tools"

with zipfile.ZipFile(os.path.join(DL, "LibreCAD-v2.2.1.6.zip")) as z:
    names = z.namelist()
    print("LibreCAD top-level:", sorted({n.split('/')[0] for n in names})[:20])
    z.extractall(os.path.join(ROOT, "LibreCAD"))
print("LibreCAD extracted")

with py7zr.SevenZipFile(os.path.join(DL, "FreeCAD_1.1.4-Windows-x86_64-py311.7z")) as z:
    names = z.getnames()
    print("FreeCAD top-level:", sorted({n.split('/')[0] for n in names})[:20])
    z.extractall(os.path.join(ROOT, "FreeCAD"))
print("FreeCAD extracted")

for root, dirs, files in os.walk(ROOT):
    for f in files:
        if f.lower() in ("librecad.exe", "freecad.exe", "freecadcmd.exe"):
            print("EXE:", os.path.join(root, f))
