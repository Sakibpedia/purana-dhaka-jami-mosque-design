import json, os, urllib.request, zipfile

DL = r"E:\CAD_Tools\_downloads"
DEST = r"E:\CAD_Tools\libredwg"
os.makedirs(DEST, exist_ok=True)
url = "https://github.com/LibreDWG/libredwg/releases/download/0.14/libredwg-0.14-win64.zip"
p = os.path.join(DL, "libredwg-0.14-win64.zip")
if not os.path.exists(p):
    print("Downloading...")
    urllib.request.urlretrieve(url, p)
print("Size MB:", round(os.path.getsize(p)/1e6, 1))
with zipfile.ZipFile(p) as z:
    print("Top:", sorted({n.split('/')[0] for n in z.namelist()})[:20])
    exes = [n for n in z.namelist() if n.lower().endswith('.exe')]
    print("EXEs:", exes[:40])
    z.extractall(DEST)
print("extracted")
