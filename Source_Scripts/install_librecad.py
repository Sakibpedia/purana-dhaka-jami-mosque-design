import os, subprocess, urllib.request

DL = r"E:\CAD_Tools\_downloads"
EXE = os.path.join(DL, "LibreCAD-v2.2.1.6-win64-msvc.exe")
URL = "https://github.com/LibreCAD/LibreCAD/releases/download/v2.2.1.6/LibreCAD-v2.2.1.6-win64-msvc.exe"

if not os.path.exists(EXE) or os.path.getsize(EXE) < 50_000_000:
    print("Downloading LibreCAD installer...")
    urllib.request.urlretrieve(URL, EXE)
print("Installer size:", round(os.path.getsize(EXE)/1e6, 1), "MB")

TARGET = r"E:\CAD_Tools\LibreCAD_App"
os.makedirs(TARGET, exist_ok=True)
args = [EXE, "/S", "/D=" + TARGET]
print("Running silent install to", TARGET)
r = subprocess.run(args, capture_output=True, text=True, timeout=600)
print("rc:", r.returncode)
print((r.stdout or "")[-800:])
print((r.stderr or "")[-800:])

found = []
for root, dirs, files in os.walk(TARGET):
    for f in files:
        if f.lower() == "librecad.exe":
            found.append(os.path.join(root, f))
print("EXE:", found)
if not found:
    for root, dirs, files in os.walk(r"E:\CAD_Tools"):
        for f in files:
            if f.lower() == "librecad.exe":
                print("FOUND ELSEWHERE:", os.path.join(root, f))
print("DONE")
