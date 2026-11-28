"""Generate and run an OpenSeesPy model (open-source ETABS/SAP2000 alternative)."""
import os, sys, csv
sys.path.insert(0, r"E:\CAD_Tools\pylibs")

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
ANA = os.path.join(ROOT, "Analysis")
US = (8.0, 12.5, 16.5, 20.5, 22.0)
VS = (-8.0, -4.5, 4.5, 8.0)
cols = [(u, v) for u in US for v in VS]
idx = {c: i+1 for i, c in enumerate(cols)}
top = {c: i+21 for i, c in enumerate(cols)}
c1 = [(u, v) for u in (12.5, 16.5, 20.5) for v in (-4.5, 4.5)]

script = []
script.append('# OpenSees model - Purana Dhaka Jami Mosque')
script.append('# Designer: S M Nazmuz Sakib | PRELIMINARY - NOT FOR CONSTRUCTION')
script.append('# Units: N, m, s. Free/open-source alternative to ETABS / SAP2000 / STAAD.')
script.append('from openseespy.opensees import *')
script.append('import csv, os')
script.append('wipe()')
script.append("model('basic', '-ndm', 3, '-ndf', 6)")
for i, (u, v) in enumerate(cols):
    script.append(f'node({i+1}, {u}, {v}, 0.0)')
    script.append(f'node({i+21}, {u}, {v}, 5.4)')
for i in range(len(cols)):
    script.append(f'fix({i+1}, 1, 1, 1, 1, 1, 1, 1)')

script.append("geomTransf('Linear', 1, 0.0, 1.0, 0.0)")   # for vertical columns
script.append("geomTransf('Linear', 2, 0.0, 0.0, 1.0)")   # for horizontal beams
E = 2.2e10
nu = 0.2
G = E/(2*(1+nu))
etag = 1
for c in cols:
    d = 0.45 if c in c1 else 0.40
    A = d*d
    I = d**4/12
    J = 2*d**4/12
    script.append(f"element('elasticBeamColumn', {etag}, {idx[c]}, {top[c]}, {A:.6g}, {E:.6g}, {G:.6g}, {J:.6g}, {I:.6g}, {I:.6g}, 1)")
    etag += 1
A, Iy, Iz, J = 0.23*0.45, 0.23*0.45**3/12, 0.45*0.23**3/12, 0.23*0.45*(0.23**2+0.45**2)/12
for v in VS:
    for a, b in zip(US[:-1], US[1:]):
        script.append(f"element('elasticBeamColumn', {etag}, {top[(a,v)]}, {top[(b,v)]}, {A:.6g}, {E:.6g}, {G:.6g}, {J:.6g}, {Iy:.6g}, {Iz:.6g}, 2)")
        etag += 1
for u in US:
    for a, b in zip(VS[:-1], VS[1:]):
        script.append(f"element('elasticBeamColumn', {etag}, {top[(u,a)]}, {top[(u,b)]}, {A:.6g}, {E:.6g}, {G:.6g}, {J:.6g}, {Iy:.6g}, {Iz:.6g}, 2)")
        etag += 1

script += [
    "timeSeries('Linear', 1)",
    "pattern('Plain', 1, 1)",
]
for i in range(len(cols)):
    script.append(f'load({i+21}, 3000.0, 0.0, 0.0, 0.0, 0.0, -15000.0)')
script += [
    "constraints('Plain')",
    "numberer('Plain')",
    "system('BandGeneral')",
    "test('NormDispIncr', 1.0e-6, 100)",
    "algorithm('Newton')",
    "analysis('Static')",
    "analyze(1)",
    "print('STATIC ANALYSIS COMPLETE')",
    "wipeAnalysis()",
    "out = os.path.join(r'%s', 'OpenSees_Results.csv')" % ANA.replace('\\', '\\\\'),
    "with open(out, 'w', newline='') as f:",
    "    wr = csv.writer(f)",
    "    wr.writerow(['NODE', 'Ux m', 'Uy m', 'Uz m'])",
    "    for i in range(%d):" % len(cols),
    "        d = nodeDisp(i+21)",
    "        wr.writerow([i+21] + [round(float(x), 8) for x in d[:3]])",
    "    wr.writerow([])",
    "    wr.writerow(['Modes are in Analysis_3D_Results.csv'])",
    "print('RESULTS:', out)",
]
path = os.path.join(ANA, "OpenSees_Model.py")
with open(path, "w") as f:
    f.write("\n".join(script) + "\n")
print("Model script:", path)

import runpy
try:
    runpy.run_path(path)
except Exception as e:
    print("OpenSees run error:", repr(e))
    import traceback
    traceback.print_exc()
print("DONE")
