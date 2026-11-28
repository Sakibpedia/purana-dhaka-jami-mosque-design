import os, subprocess, urllib.request

ROOT = r"E:\CAD_Tools"
SEVENZ_EXE = os.path.join(ROOT, "7zip_dl.exe")
OUT7 = os.path.join(ROOT, "7zip")
ARCHIVE = os.path.join(ROOT, "_downloads", "FreeCAD_1.1.4-Windows-x86_64-py311.7z")
TARGET = os.path.join(ROOT, "FreeCAD")

print("Downloading 7-Zip installer...")
urllib.request.urlretrieve("https://www.7-zip.org/a/7z2501.exe", SEVENZ_EXE)
print("Downloaded", os.path.getsize(SEVENZ_EXE), "bytes")

# The 7-Zip installer is a self-extracting archive: -o extracts without installing.
r = subprocess.run([SEVENZ_EXE, "-y", "-o" + OUT7], capture_output=True, text=True, timeout=180)
print("SFX rc:", r.returncode)
print((r.stdout or "")[-1200:])
print((r.stderr or "")[-1200:])

sz = os.path.join(OUT7, "7z.exe")
if not os.path.exists(sz):
    raise RuntimeError("7z.exe not found after self-extraction")

print("Extracting FreeCAD with native 7-Zip (this may take a few minutes)...")
r = subprocess.run([sz, "x", ARCHIVE, "-y", "-o" + TARGET, "-bso0", "-bsp0"],
                   capture_output=True, text=True, timeout=900)
print("7z rc:", r.returncode)
print((r.stdout or "")[-1500:])
print((r.stderr or "")[-1500:])
if r.returncode not in (0, 1):
    raise RuntimeError("7z extraction failed")

for root, dirs, files in os.walk(ROOT):
    for f in files:
        if f.lower() in ("freecad.exe", "freecadcmd.exe", "librecad.exe"):
            p = os.path.join(root, f)
            print("EXE:", p, round(os.path.getsize(p)/1e6, 1), "MB")
print("DONE")
