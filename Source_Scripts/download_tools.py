import json, os, hashlib, urllib.request
from concurrent.futures import ThreadPoolExecutor

OUT = r"E:\CAD_Tools\_downloads"
os.makedirs(OUT, exist_ok=True)

TARGETS = [
    ("LibreCAD/LibreCAD", "LibreCAD-v2.2.1.6.zip", None),
    ("FreeCAD/FreeCAD", "FreeCAD_1.1.4-Windows-x86_64-py311.7z",
     "FreeCAD_1.1.4-Windows-x86_64-py311.7z-SHA256.txt"),
]


def fetch(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
        total = int(r.headers.get("Content-Length", 0))
        done = 0
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
            done += len(chunk)
            if total:
                print(f"{os.path.basename(path)}: {done/1e6:.1f}/{total/1e6:.1f} MB", flush=True)
    return path


def get_release(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/releases/latest",
                                 headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def work(item):
    repo, name, sha_name = item
    rel = get_release(repo)
    assets = {a["name"]: a["browser_download_url"] for a in rel["assets"]}
    p = fetch(assets[name], os.path.join(OUT, name))
    if sha_name:
        txt = urllib.request.urlopen(assets[sha_name], timeout=30).read().decode()
        expected = txt.strip().split()[0].lower()
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        ok = h.hexdigest() == expected
        print(f"SHA256 check {name}: {'PASS' if ok else 'FAIL'}", flush=True)
        if not ok:
            raise RuntimeError("Checksum failed: " + name)
    print(f"DONE {p}", flush=True)
    return p


with ThreadPoolExecutor(max_workers=2) as ex:
    list(ex.map(work, TARGETS))
print("ALL DOWNLOADS FINISHED", flush=True)
