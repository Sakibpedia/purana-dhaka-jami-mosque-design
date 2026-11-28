"""Generate native-format analysis input decks: STAAD .std and CSI .s2k/.e2k/.f2k text decks."""
import os

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
ANA = os.path.join(ROOT, "Analysis")
os.makedirs(ANA, exist_ok=True)

# 10 columns: 6 interior + 4 corners
cols = [(u, v) for u in (12.5, 16.5, 20.5) for v in (-4.5, 4.5)] + \
       [(u, v) for u in (8, 22) for v in (-8, 8)]
base = [(i+1, u, v, 0.0) for i, (u, v) in enumerate(cols)]
top = [(i+11, u, v, 5.4) for i, (u, v) in enumerate(cols)]
nodes = base + top
cols_mem = [(i+1, i+1, i+11) for i in range(10)]
beams = []
for v in (-4.5, 4.5):
    for a, b in [(cols.index((12.5, v)), cols.index((16.5, v))),
                 (cols.index((16.5, v)), cols.index((20.5, v)))]:
        beams.append((len(cols_mem)+len(beams)+1, a+11, b+11))
for u in (12.5, 16.5, 20.5):
    beams.append((len(cols_mem)+len(beams)+1,
                  cols.index((u, -4.5))+11, cols.index((u, 4.5))+11))
members = cols_mem + beams
beam_ids = [m[0] for m in beams]

# ----------------------------- STAAD .std --------------------------------
L = []
L.append("STAAD.Pro V8i (SELECTseries 6)")
L.append("*")
L.append("* Generated concept model - Designer: S M Nazmuz Sakib")
L.append("* NOT a signed design. Validate before analysis.")
L.append("*")
L.append("UNIT METER KN")
L.append("JOINT COORDINATES")
for n, u, v, z in nodes:
    L.append(f"{n} {u} {v} {z}")
L.append("*")
L.append("MEMBER INCIDENCES")
for m, a, b in members:
    L.append(f"{m} {a} {b}")
L.append("*")
L.append("MEMBER PROPERTY")
L.append("1 TO 10 PRIS YD 0.45 ZD 0.45")
L.append("11 TO 17 PRIS YD 0.23 ZD 0.45")
L.append("*")
L.append("DEFINE MATERIAL START")
L.append("ISOTROPIC CONCRETE")
L.append("E 2.2E+007")
L.append("POISSON 0.2")
L.append("DENSITY 25")
L.append("ALPHA 1.0E-005")
L.append("END DEFINE MATERIAL")
L.append("*")
L.append("CONSTANTS")
L.append("MATERIAL CONCRETE ALL")
L.append("*")
L.append("SUPPORTS")
L.append("1 TO 10 FIXED")
L.append("*")
L.append("LOAD 1 LOADTYPE Dead TITLE SELF WEIGHT")
L.append("SELFWEIGHT Y -1")
L.append("*")
L.append("LOAD 2 LOADTYPE Dead TITLE FLOOR FINISHES")
L.append("MEMBER LOAD")
L.append(f"{' '.join(str(x) for x in beam_ids)} UNI GY -5.75")
L.append("*")
L.append("LOAD 3 LOADTYPE Live TITLE FLOOR LIVE")
L.append("MEMBER LOAD")
L.append(f"{' '.join(str(x) for x in beam_ids)} UNI GY -4.50")
L.append("*")
L.append("LOAD 4 LOADTYPE Wind TITLE WIND X")
L.append("JOINT LOAD")
L.append(f"{' '.join(str(n) for n,_,_,_ in top)} FX 5.0")
L.append("*")
L.append("LOAD COMBINATION 5")
L.append("1 1.4")
L.append("LOAD COMBINATION 6")
L.append("1 1.2 2 1.2 3 1.6")
L.append("LOAD COMBINATION 7")
L.append("1 1.2 4 1.3")
L.append("*")
L.append("PERFORM ANALYSIS")
L.append("PRINT FORCES")
L.append("PRINT REACTIONS")
L.append("FINISH")
with open(os.path.join(ANA, "STAAD_Model.std"), "w") as f:
    f.write("\n".join(L) + "\n")
print("STAAD deck written")

# ----------------------- CSI text decks (templates) -----------------------
header = [
    "SYSTEM(2k)",
    "* Generated concept model - Designer: S M Nazmuz Sakib",
    "* Text exchange template: validate against your CSI software version before import.",
    "* Units: kN, m, deg C.",
    "*",
]

# SAP2000 / ETABS share similar joint-line syntax
for filename, sysline in [("SAP2000_Model.s2k", "SYSTEM(2k)"),
                          ("ETABS_Model.e2k", "SYSTEM(2k)")]:
    L = [sysline] + header[1:]
    L += ["* JOINTS", "JOINT"]
    for n, u, v, z in nodes:
        L.append(f"  {n}  {u}  {v}  {z}")
    L += ["* FRAME ELEMENTS (LINE = connectivity)", "LINE"]
    for m, a, b in members:
        L.append(f"  {m}  {a}  {b}  {1 if m <= 10 else 2}")
    L += ["* RESTRAINTS (base joints fixed)", "RESTRAINT"]
    for n, _, _, _ in base:
        L.append(f"  {n}  1  1  1  1  1  1")
    L += ["* LOAD PATTERNS", "LOADCASE  1  DEAD  DEAD  0  0",
          "LOADCASE  2  LIVE  LIVE  0  0",
          "LOADCASE  3  WIND  WIND  0  0",
          "* MEMBER UNIFORM LOADS (pattern 1 = floor dead)", "MEMBERLOAD"]
    for m in beam_ids:
        L.append(f"  1  {m}  GY  -5.75")
    L += ["* LOAD PATTERN 2", "MEMBERLOAD"]
    for m in beam_ids:
        L.append(f"  2  {m}  GY  -4.5")
    L += ["* LOAD PATTERN 3 - wind at roof joints", "POINTLOAD"]
    for n, _, _, _ in top:
        L.append(f"  3  {n}  X  5.0")
    L += ["* LOAD COMBINATIONS", "COMBO  1  D  1.4DEAD",
          "COMBO  2  D+L  1.2DEAD + 1.6LIVE",
          "COMBO  3  D+W  1.2DEAD + 1.3WIND", "* END"]
    with open(os.path.join(ANA, filename), "w") as f:
        f.write("\n".join(L) + "\n")
    print(filename, "written")

# SAFE text deck (footing / slab model template)
L = ["SYSTEM(2k)"] + header[1:]
L += ["* SLAB / FOOTING MODEL - SIMPLIFIED", "MATERIAL  1  CONC  20  25  2.2E+007",
      "SLAB  1  150  1", "* FOOTING SUPPORTS", "POINT"]
for n, u, v, z in base:
    L.append(f"  {n}  {u}  {v}  {z}")
L += ["* FOUNDATION SPRINGS (kips/ft equivalent placeholder)", "SPRING"]
for n, _, _, _ in base:
    L.append(f"  {n}  Z  150000")
L += ["* LOAD CASES", "LOADCASE  1  DEAD  DEAD  0  0",
      "LOADCASE  2  LIVE  LIVE  0  0", "* END"]
with open(os.path.join(ANA, "SAFE_Model.f2k"), "w") as f:
    f.write("\n".join(L) + "\n")
print("SAFE deck written")
print("ANALYSIS DECKS DONE")
