import os, subprocess, urllib.request

DL = r"E:\CAD_Tools\_downloads"
EXE = os.path.join(DL, "python-3.12.10-amd64.exe")
URL = "https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe"
if not os.path.exists(EXE):
    print("Downloading Python 3.12...")
    urllib.request.urlretrieve(URL, EXE)
print("Size MB:", round(os.path.getsize(EXE)/1e6,1))
TARGET = r"E:\CAD_Tools\Python312"
r = subprocess.run([EXE, "/quiet", "InstallAllUsers=0", "TargetDir=" + TARGET,
                    "Include_pip=1", "AssociateFiles=0", "PrependPath=0"],
                   capture_output=True, text=True, timeout=600)
print("rc:", r.returncode)
print((r.stdout or "")[-400:])
print((r.stderr or "")[-400:])
py = os.path.join(TARGET, "python.exe")
print("python exists:", os.path.exists(py))
print("DONE")
