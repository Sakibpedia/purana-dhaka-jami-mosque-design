"""Neutral analysis model + illustrative 2D frame stiffness analysis."""
import os, sys, json, math
sys.path.insert(0, r"E:\CAD_Tools\pylibs")
import numpy as np
import csv

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
ANA = os.path.join(ROOT, "Analysis")
os.makedirs(ANA, exist_ok=True)

# ---- Neutral model: nodes, elements, loads (importable into ETABS/STAAD via API/manual) ----
nodes = []
elements = []
loads = []
vs = [-8.0, -4.5, 4.5, 8.0]
z_top = 5.4
for i, v in enumerate(vs):
    nodes.append({"id": f"N{i+1}", "x": 16.5, "y": v, "z": 0.0, "fix": "fixed", "bay": "transverse frame at u=16.5"})
    nodes.append({"id": f"N{i+5}", "x": 16.5, "y": v, "z": z_top, "fix": "free", "bay": "transverse frame at u=16.5"})
for i in range(len(vs)):
    b = i
    t = i + 4
    elements.append({"id": f"C{i+1}", "type": "column", "n1": f"N{i+1}", "n2": f"N{t+1}",
                     "section": "450x450", "E_kN_m2": 22e6, "A_m2": 0.2025, "I_m4": 0.003417})
for i in range(len(vs)-1):
    a = i + 5
    b = i + 6
    elements.append({"id": f"B{i+1}", "type": "beam", "n1": f"N{a}", "n2": f"N{b}",
                     "section": "230x450", "E_kN_m2": 22e6, "A_m2": 0.1035, "I_m4": 0.001746,
                     "udl_kN_m": 16.2})
for i in range(4):
    loads.append({"node": f"N{i+5}", "direction": "global X (wind)", "value_kN": 5.0})
loads.append({"case": "D", "description": "self weight + 1.0 kN/m2 finishes"})
loads.append({"case": "L", "description": "prayer hall 2.0 / gallery 3.0 / roof 1.5 kN/m2"})
loads.append({"case": "W", "description": "basic wind approx 44 m/s - verify BNBC 2020"})
loads.append({"case": "E", "description": "seismic zone II (moderate) - full analysis required"})

with open(os.path.join(ANA, "Neutral_Analysis_Model.json"), "w") as f:
    json.dump({"note": "Neutral geometry/load model for import into ETABS/STAAD/SAP2000. NOT a native file.",
               "designer": "S M Nazmuz Sakib", "units": "m, kN",
               "nodes": nodes, "elements": elements, "loads": loads}, f, indent=2)
with open(os.path.join(ANA, "Neutral_Analysis_Model.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Type", "ID", "Node1/Node", "Node2", "Section", "E", "A", "I", "UDL/Load"])
    for e in elements:
        w.writerow([e["type"], e["id"], e["n1"], e["n2"], e["section"], e["E_kN_m2"],
                    e["A_m2"], e["I_m4"], e.get("udl_kN_m", "")])
    for l in loads[:4]:
        w.writerow(["load", "", l["node"], "", l["direction"], l["value_kN"]])

# ---- Illustrative 2D frame stiffness solver ----
nd = len(nodes)
ndof = nd * 3
K = np.zeros((ndof, ndof))
F = np.zeros(ndof)
idx = {n["id"]: i for i, n in enumerate(nodes)}


def frame_k(E, A, I, L, c, s):
    k = np.zeros((6, 6))
    EA_L, EI = E*A/L, E*I
    a = EA_L
    b = 12*EI/L**3
    d = 6*EI/L**2
    e = 4*EI/L
    f = 2*EI/L
    kl = [[a,0,0,-a,0,0],
          [0,b,d,0,-b,d],
          [0,d,e,0,-d,f],
          [-a,0,0,a,0,0],
          [0,-b,-d,0,b,-d],
          [0,d,f,0,-d,e]]
    T = np.array([[c,s,0,0,0,0],[-s,c,0,0,0,0],[0,0,1,0,0,0],
                  [0,0,0,c,s,0],[0,0,0,-s,c,0],[0,0,0,0,0,1]])
    return T.T @ np.array(kl) @ T, T, np.array(kl)


fixed = set()
for i, n in enumerate(nodes):
    if n["fix"] == "fixed":
        fixed.update([3*i, 3*i+1, 3*i+2])
    else:
        F[3*i+1] -= n.get("load_y", 0)

# wind point loads at top nodes
for l in loads[:4]:
    F[3*idx[l["node"]]] += l["value_kN"]

mem_data = []
for e in elements:
    n1, n2 = idx[e["n1"]], idx[e["n2"]]
    p1 = np.array([nodes[n1]["y"], nodes[n1]["z"]])
    p2 = np.array([nodes[n2]["y"], nodes[n2]["z"]])
    dx, dy = p2 - p1
    L = math.hypot(dx, dy)
    c, s = dx/L, dy/L
    kg, T, kl = frame_k(e["E_kN_m2"], e["A_m2"], e["I_m4"], L, c, s)
    dofs = [3*n1, 3*n1+1, 3*n1+2, 3*n2, 3*n2+1, 3*n2+2]
    for a in range(6):
        for b in range(6):
            K[dofs[a], dofs[b]] += kg[a][b]
    # equivalent nodal loads for UDL in local y
    fl = np.zeros(6)
    if e.get("udl_kN_m"):
        w = e["udl_kN_m"]
        fl = np.array([0, -w*L/2, -w*L**2/12, 0, -w*L/2, w*L**2/12])
    F[dofs] += T.T @ fl
    mem_data.append((e, dofs, L, c, s, T, kl, fl))

free = np.array([i for i in range(ndof) if i not in fixed])
Kff = K[np.ix_(free, free)]
Ff = F[free]
u = np.zeros(ndof)
u[free] = np.linalg.solve(Kff, Ff)
R = K @ u - F

with open(os.path.join(ANA, "Frame_Analysis_Results.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["NODE", "Ux (mm)", "Uz (mm)", "Rotation (rad)"])
    for i, n in enumerate(nodes):
        w.writerow([n["id"], round(u[3*i]*1000, 2), round(u[3*i+1]*1000, 2), round(u[3*i+2], 5)])
    w.writerow([])
    w.writerow(["MEMBER", "END", "Axial kN", "Shear kN", "Moment kNm"])
    for e, dofs, L, c, s, T, kl, fl in mem_data:
        ul = T @ u[dofs]
        end = kl @ ul - fl
        w.writerow([e["id"], "start", round(end[0],1), round(end[1],1), round(end[2],1)])
        w.writerow([e["id"], "end", round(end[3],1), round(end[4],1), round(end[5],1)])
    w.writerow([])
    w.writerow(["REACTION NODE", "Rx kN", "Rz kN", "Moment kNm"])
    for i, n in enumerate(nodes):
        if n["fix"] == "fixed":
            w.writerow([n["id"], round(R[3*i],1), round(R[3*i+1],1), round(R[3*i+2],1)])

max_disp = max(abs(u[3*i+1]) for i in range(nd))*1000
print("Frame analysis done. Max vertical displacement mm:", round(max_disp, 2))
print("Max horizontal displacement mm:", round(max(abs(u[3*i]) for i in range(nd))*1000, 2))
print("TOTAL VERTICAL REACTION kN:", round(sum(R[3*i+1] for i,n in enumerate(nodes) if n['fix']=='fixed'),1))
print("ANALYSIS FILES DONE")
