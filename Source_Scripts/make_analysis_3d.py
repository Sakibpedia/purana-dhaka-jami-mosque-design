"""Full 3D frame stiffness + modal analysis of the mosque (numpy, kN-m-s units)."""
import os, sys, math, csv
sys.path.insert(0, r"E:\CAD_Tools\pylibs")
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
ANA = os.path.join(ROOT, "Analysis")

cols = [(u, v) for u in (12.5, 16.5, 20.5) for v in (-4.5, 4.5)] + \
       [(u, v) for u in (8, 22) for v in (-8, 8)]
nodes = [(i+1, u, v, 0.0) for i, (u, v) in enumerate(cols)] + \
        [(i+11, u, v, 5.4) for i, (u, v) in enumerate(cols)]
members = [(i+1, i+1, i+11, "C1" if i < 6 else "C2", 0.45, 0.45) for i in range(10)]
for v in (-4.5, 4.5):
    for a, b in [(cols.index((12.5, v)), cols.index((16.5, v))),
                 (cols.index((16.5, v)), cols.index((20.5, v)))]:
        members.append((len(members)+1, a+11, b+11, "B1", 0.23, 0.45))
for u in (12.5, 16.5, 20.5):
    members.append((len(members)+1, cols.index((u, -4.5))+11,
                    cols.index((u, 4.5))+11, "B1", 0.23, 0.45))

nd = len(nodes)
ndof = nd * 6
K = np.zeros((ndof, ndof))
F = np.zeros(ndof)
idx = {n[0]: i for i, n in enumerate(nodes)}
E = 22e6          # kN/m2
nu = 0.2
G = E / (2*(1+nu))


def axes(p1, p2):
    ex = (p2 - p1) / np.linalg.norm(p2 - p1)
    if abs(ex[2]) > 0.9:
        ref = np.array([0.0, 1.0, 0.0])
    else:
        ref = np.array([0.0, 0.0, 1.0])
    ey = np.cross(ref, ex)
    ey /= np.linalg.norm(ey)
    ez = np.cross(ex, ey)
    return np.array([ex, ey, ez])


def klocal(dim1, dim2, L):
    # local x along member, dim1 = depth along local y, dim2 = depth along local z
    b, h = dim1, dim2
    A = b*h
    Iy = b*h**3/12
    Iz = h*b**3/12
    J = b*h*(b*b+h*h)/12
    k = np.zeros((12, 12))
    a, t = E*A/L, G*J/L
    k[0,0]=k[6,6]=a; k[0,6]=k[6,0]=-a
    k[3,3]=k[9,9]=t; k[3,9]=k[9,3]=-t
    v = 12*E*Iz/L**3; w = 6*E*Iz/L**2; p = 4*E*Iz/L; q = 2*E*Iz/L
    for i,j,val in [(1,1,v),(7,7,v),(1,7,-v),(7,1,-v),(1,5,w),(5,1,w),
                    (1,11,w),(11,1,w),(5,7,-w),(7,5,-w),(7,11,-w),(11,7,-w),
                    (5,5,p),(11,11,p),(5,11,q),(11,5,q)]:
        k[i,j] += val
    v = 12*E*Iy/L**3; w = 6*E*Iy/L**2; p = 4*E*Iy/L; q = 2*E*Iy/L
    for i,j,val in [(2,2,v),(8,8,v),(2,8,-v),(8,2,-v),(2,4,-w),(4,2,-w),
                    (2,10,-w),(10,2,-w),(4,8,w),(8,4,w),(8,10,w),(10,8,w),
                    (4,4,p),(10,10,p),(4,10,q),(10,4,q)]:
        k[i,j] += val
    return k


mem_info = []
for mid, a, b, sec, d1, d2 in members:
    p1 = np.array(nodes[idx[a]][1:4], dtype=float)
    p2 = np.array(nodes[idx[b]][1:4], dtype=float)
    L = np.linalg.norm(p2-p1)
    R = axes(p1, p2)
    T = np.zeros((12, 12))
    for blk in range(4):
        T[3*blk:3*blk+3, 3*blk:3*blk+3] = R
    kl = klocal(d1, d2, L)
    kg = T.T @ kl @ T
    dofs = []
    for n in (a, b):
        i = idx[n]
        dofs += list(range(6*i, 6*i+6))
    for i in range(12):
        for j in range(12):
            K[dofs[i], dofs[j]] += kg[i,j]
    mem_info.append((mid, a, b, sec, dofs, L, T, kl))

# loads: service gravity at roof nodes + wind in global X
top_ids = [i+11 for i in range(10)]
for n in top_ids:
    F[6*idx[n]+2] -= 20.0
    F[6*idx[n]+0] += 5.0

fixed = set()
for i, n in enumerate(nodes):
    if n[3] == 0.0:
        fixed.update(range(6*i, 6*i+6))
free = np.array([i for i in range(ndof) if i not in fixed])
u = np.zeros(ndof)
u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])
Rreact = K @ u - F

# modal: condense rotational DOFs at top nodes
top_trans = [6*idx[i+11] + k for i in range(10) for k in (0,1,2)]
top_rot = [6*idx[i+11] + k for i in range(10) for k in (3,4,5)]
Ktt = K[np.ix_(top_trans, top_trans)]
Ktr = K[np.ix_(top_trans, top_rot)]
Krr = K[np.ix_(top_rot, top_rot)]
Kc = Ktt - Ktr @ np.linalg.solve(Krr, Ktr.T)
M = np.eye(len(top_trans)) * (20.0/9.81)   # kN-s2/m
A = np.linalg.solve(M, Kc)
vals, vecs = np.linalg.eigh(A)
vals = np.clip(vals, 1e-9, None)
periods = 2*np.pi/np.sqrt(vals[:3])

with open(os.path.join(ANA, "Analysis_3D_Results.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["NODE", "Ux mm", "Uy mm", "Uz mm", "Rx rad", "Ry rad", "Rz rad"])
    for n, _, _, _ in nodes:
        i = idx[n]
        w.writerow([n] + [round(u[6*i+k]*1000, 3) if k < 3 else round(u[6*i+k], 6)
                          for k in range(6)])
    w.writerow([])
    w.writerow(["MEMBER", "SEC", "END", "N kN", "Vy kN", "Vz kN", "Mx kNm", "My kNm", "Mz kNm"])
    for mid, a, b, sec, dofs, L, T, kl in mem_info:
        ul = T @ u[dofs]
        ef = kl @ ul
        w.writerow([mid, sec, "start"] + [round(x, 2) for x in ef[:6]])
        w.writerow([mid, sec, "end"] + [round(x, 2) for x in ef[6:]])
    w.writerow([])
    w.writerow(["REACTION NODE", "Rx kN", "Ry kN", "Rz kN"])
    for n, _, _, _ in nodes:
        if idx[n] < 10:
            i = idx[n]
            w.writerow([n] + [round(Rreact[6*i+k], 2) for k in range(3)])
    w.writerow([])
    w.writerow(["MODE", "Period s", "Frequency Hz"])
    for i, Tp in enumerate(periods):
        w.writerow([i+1, round(Tp, 4), round(1/Tp, 3)])

wb = Workbook()
ws = wb.active
ws.title = "3D Analysis Summary"
ws["A1"] = "3D FRAME ANALYSIS SUMMARY - S M Nazmuz Sakib"
ws["A1"].font = Font(bold=True, size=14)
ws.append([])
ws.append(["Item", "Value"])
for row in [
    ("Nodes", nd), ("Members", len(members)), ("Restrained DOF", len(fixed)),
    ("Free DOF", len(free)), ("Max horizontal displacement mm",
     round(max(abs(u[6*i]) for i in range(nd))*1000, 3)),
    ("Max vertical displacement mm",
     round(max(abs(u[6*i+2]) for i in range(nd))*1000, 3)),
    ("Total vertical reaction kN", round(sum(Rreact[6*i+2] for i in range(10)), 1)),
    ("Mode 1 period s", round(periods[0], 4)),
    ("Mode 2 period s", round(periods[1], 4)),
    ("Mode 3 period s", round(periods[2], 4)),
]:
    ws.append(row)
ws.cell(3, 1).font = Font(bold=True)
ws.cell(3, 2).font = Font(bold=True)
wb.save(os.path.join(ANA, "Analysis_3D_Summary.xlsx"))
print("3D analysis saved. Max drift mm:", round(max(abs(u[6*i]) for i in range(nd))*1000,3))
print("Periods s:", [round(p,4) for p in periods])
print("DONE")
