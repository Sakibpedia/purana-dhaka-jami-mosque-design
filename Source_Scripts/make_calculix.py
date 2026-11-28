"""Full-grid CalculiX FEA deck of the mosque frame, run it, and parse results."""
import os, subprocess, re, csv

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
ANA = os.path.join(ROOT, "Analysis")
CCX = r"E:\CAD_Tools\FreeCAD\FreeCAD_1.1.4-Windows-x86_64-py311\bin\ccx.exe"

US = (8.0, 12.5, 16.5, 20.5, 22.0)
VS = (-8.0, -4.5, 4.5, 8.0)
cols = [(u, v) for u in US for v in VS]
idx = {c: i+1 for i, c in enumerate(cols)}
nodes = [(i+1, u, v, 0.0) for i, (u, v) in enumerate(cols)] + \
        [(i+21, u, v, 5.4) for i, (u, v) in enumerate(cols)]

c1 = [(u, v) for u in (12.5, 16.5, 20.5) for v in (-4.5, 4.5)]
c2 = [c for c in cols if c not in c1]
col1 = [(i+1, idx[c], idx[c]+20) for i, c in enumerate(c1)]
col2 = [(len(col1)+i+1, idx[c], idx[c]+20) for i, c in enumerate(c2)]
beams = []
for v in VS:
    for a, b in zip(US[:-1], US[1:]):
        beams.append((len(col1)+len(col2)+len(beams)+1, idx[(a, v)]+20, idx[(b, v)]+20))
for u in US:
    for a, b in zip(VS[:-1], VS[1:]):
        beams.append((len(col1)+len(col2)+len(beams)+1, idx[(u, a)]+20, idx[(u, b)]+20))
print("Nodes:", len(nodes), "Columns:", len(col1)+len(col2), "Beams:", len(beams))

L = ["*Heading", "** Purana Dhaka Jami Mosque - full frame FEA",
     "** Designer: S M Nazmuz Sakib | PRELIMINARY - NOT FOR CONSTRUCTION",
     "** Units: N, m", "*NODE"]
for n, x, y, z in nodes:
    L.append(f"{n}, {x}, {y}, {z}")
L.append("*NSET, NSET=TOP")
top_ids = [i+21 for i in range(len(cols))]
for k in range(0, len(top_ids), 10):
    L.append(", ".join(str(x) for x in top_ids[k:k+10]))
L.append("*ELEMENT, TYPE=B31, ELSET=C1")
for m, a, b in col1:
    L.append(f"{m}, {a}, {b}")
L.append("*ELEMENT, TYPE=B31, ELSET=C2")
for m, a, b in col2:
    L.append(f"{m}, {a}, {b}")
L.append("*ELEMENT, TYPE=B31, ELSET=BEAMS")
for m, a, b in beams:
    L.append(f"{m}, {a}, {b}")
L += ["*BEAM SECTION, ELSET=C1, MATERIAL=CONC, SECTION=RECT",
      "0.45, 0.45", "1., 0., 0.",
      "*BEAM SECTION, ELSET=C2, MATERIAL=CONC, SECTION=RECT",
      "0.40, 0.40", "1., 0., 0.",
      "*BEAM SECTION, ELSET=BEAMS, MATERIAL=CONC, SECTION=RECT",
      "0.23, 0.45", "0., 0., 1.",
      "*MATERIAL, NAME=CONC", "*ELASTIC", "2.2E+10, 0.2", "*DENSITY", "2500.,",
      "*BOUNDARY"]
for i in range(len(cols)):
    L.append(f"{i+1}, 1, 6, 0")
L += ["*STEP", "*STATIC", "*CLOAD"]
for i in range(len(cols)):
    L.append(f"{i+21}, 1, 3000.")      # wind X
    L.append(f"{i+21}, 3, -15000.")    # gravity Z
L += ["*NODE PRINT, NSET=TOP", "U", "*END STEP"]
inp = os.path.join(ANA, "CalculiX_Model.inp")
with open(inp, "w") as f:
    f.write("\n".join(L) + "\n")
print("INP:", inp)

r = subprocess.run([CCX, "-i", "CalculiX_Model"], cwd=ANA,
                   capture_output=True, text=True, timeout=600)
print("ccx rc:", r.returncode)
print((r.stdout or "")[-500:])

dat = os.path.join(ANA, "CalculiX_Model.dat")
res = []
if os.path.exists(dat):
    for line in open(dat, errors="ignore"):
        nums = re.findall(r"[-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?", line)
        if len(nums) >= 4 and nums[0].isdigit():
            res.append((int(nums[0]), *[float(x) for x in nums[1:4]]))
with open(os.path.join(ANA, "CalculiX_Results.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["NODE", "U1 m", "U2 m", "U3 m"])
    w.writerows(res[:60])
print("Displacement rows:", len(res))
if res:
    print("Max |U1| mm:", round(max(abs(r[1]) for r in res)*1000, 3),
          "Max |U3| mm:", round(max(abs(r[3]) for r in res)*1000, 3))
print("DONE")
