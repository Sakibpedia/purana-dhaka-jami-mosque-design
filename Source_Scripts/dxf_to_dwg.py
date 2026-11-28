"""Convert all DXF sheets to real DWG using LibreDWG dxf2dwg, then verify."""
import os, subprocess, json

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
DXF2DWG = r"E:\CAD_Tools\libredwg\dxf2dwg.exe"
DWGREAD = r"E:\CAD_Tools\libredwg\dwgread.exe"
VERIFY = r"E:\CAD_Tools\_verify.json"

for folder in [ROOT, os.path.join(ROOT, "Structural")]:
    for fname in sorted(f for f in os.listdir(folder) if f.lower().endswith(".dxf")):
        src = os.path.join(folder, fname)
        dwg = os.path.join(folder, fname[:-4] + ".dwg")
        if os.path.exists(dwg):
            os.remove(dwg)
        r = subprocess.run([DXF2DWG, "-y", "-o", dwg, src],
                           capture_output=True, text=True, timeout=180)
        if not (os.path.exists(dwg) and os.path.getsize(dwg) > 1000):
            print("FAIL", fname, (r.stderr or "")[-300:])
            continue
        # verify by reading DWG into JSON
        if os.path.exists(VERIFY):
            os.remove(VERIFY)
        subprocess.run([DWGREAD, "-O", "JSON", "-o", VERIFY, dwg],
                       capture_output=True, text=True, timeout=120)
        n = -1
        if os.path.exists(VERIFY):
            try:
                with open(VERIFY, encoding="utf-8", errors="ignore") as f:
                    data = json.load(f)
                n = len(data.get("OBJECTS", []))
            except Exception:
                n = -1
        print("DWG OK:", os.path.relpath(dwg, ROOT),
              os.path.getsize(dwg), "bytes, objects:", n)
print("DONE")
