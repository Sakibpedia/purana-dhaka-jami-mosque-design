"""Render DXF sheets to PNG and build 3D axon previews of the mosque."""
import os, sys, math
sys.path.insert(0, r"E:\CAD_Tools\pylibs")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

import ezdxf
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, BackgroundPolicy

from mosque_lib import OUT, W, U, V, SITE_ORIGIN, SITE_W, SITE_D, COL_US, COL_VS, DOME_C, DOME_R

# --------------------------- DXF -> PNG ---------------------------------
for fname in sorted(f for f in os.listdir(OUT) if f.endswith(".dxf")):
    try:
        doc = ezdxf.readfile(os.path.join(OUT, fname))
        fig = plt.figure(figsize=(17, 11))
        ax = fig.add_axes([0, 0, 1, 1])
        ctx = RenderContext(doc)
        cfg = Configuration(background_policy=BackgroundPolicy.WHITE)
        Frontend(ctx, MatplotlibBackend(ax), config=cfg).draw_layout(doc.modelspace(), finalize=True)
        ax.set_axis_off()
        png = os.path.join(OUT, fname.replace(".dxf", ".png"))
        fig.savefig(png, dpi=140, facecolor="white", bbox_inches="tight")
        plt.close(fig)
        print("PNG:", os.path.basename(png))
    except Exception as exc:
        print("PNG FAILED", fname, repr(exc))

# --------------------------- 3D massing ----------------------------------
faces, colors = [], []


def add(poly, color):
    faces.append(poly)
    colors.append(color)


def box3(x0, y0, z0, x1, y1, z1, color):
    pts = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),
           (x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    for f in [(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
        add([pts[i] for i in f], color)


def cyl3(cx, cy, z0, z1, r, color, n=18):
    for i in range(n):
        a0, a1 = 2*math.pi*i/n, 2*math.pi*(i+1)/n
        add([(cx+r*math.cos(a0),cy+r*math.sin(a0),z0),
             (cx+r*math.cos(a1),cy+r*math.sin(a1),z0),
             (cx+r*math.cos(a1),cy+r*math.sin(a1),z1),
             (cx+r*math.cos(a0),cy+r*math.sin(a0),z1)], color)


def dome3(cx, cy, z0, r, rise, color, n=20, rings=8):
    def ring(k):
        t = math.pi/2 * k/rings
        rr, zz = r*math.cos(t), z0 + rise*math.sin(t)
        return [(cx+rr*math.cos(2*math.pi*i/n), cy+rr*math.sin(2*math.pi*i/n), zz)
                for i in range(n)]
    for k in range(rings):
        r0, r1 = ring(k), ring(k+1)
        for i in range(n):
            j = (i+1) % n
            add([r0[i], r0[j], r1[j], r1[i]], color)


WALL = "#d9c8a9"
FLOOR = "#b8b3a8"
COURT = "#cfd3c4"
DOME = "#2f7d6d"
MINAR = "#e6d7b8"
COL = "#9d9080"
ROOF = "#c8c3b5"

# site ground plane, inverse-transformed into local axes
def local(p):
    dx, dy = p[0]-SITE_ORIGIN[0], p[1]-SITE_ORIGIN[1]
    return (dx*U[0]+dy*U[1], dx*V[0]+dy*V[1])

g = [local(p) for p in [(0,0),(SITE_W,0),(SITE_W,SITE_D),(0,SITE_D)]]
add([(x,y,0) for x,y in g], "#8f9e78")

# floors
box3(-6,-8,0,8,8,0.15,COURT)
box3(8,-8,0,22,8,0.75,FLOOR)
box3(8,-8,0.6,22,8,0.75,FLOOR)
# gallery
box3(8.375,-7.625,3.45,12.5,7.625,3.6,FLOOR)
# roof slabs with dome opening
box3(8,-8,5.4,14.4,8,5.55,ROOF)
box3(14.4,-8,5.4,21.6,-3.6,5.55,ROOF)
box3(14.4,3.6,5.4,21.6,8,5.55,ROOF)
box3(21.6,-8,5.4,22,8,5.55,ROOF)
# hall walls (entrance wall split at doors)
for a,b in [(-8,-4.5),(-2.9,-0.8),(0.8,2.9),(4.5,8)]:
    box3(7.8125,a,0.75,8.1875,b,5.4,WALL)
box3(21.6,-8,0.75,22,8,5.4,WALL)
box3(8,-8,0.75,8.375,8,5.4,WALL)
box3(8,7.625,0.75,22,8,5.4,WALL)
# boundary wall
for x0,y0,x1,y1 in [(-10,-12,24,-11.75),(-10,11.75,24,12),(-10,-12,-9.75,12),(23.75,-12,24,12)]:
    box3(x0,y0,0,x1,y1,2.8,WALL)
# columns
for u in COL_US:
    for v in COL_VS:
        cyl3(u,v,0.75,5.4,0.225,COL)
for u in (8,22):
    for v in (-8,8):
        cyl3(u,v,0.75,5.4,0.2,COL)
# dome, drum, finial
cyl3(DOME_C[0],DOME_C[1],5.55,6.9,DOME_R,WALL)
dome3(DOME_C[0],DOME_C[1],6.9,DOME_R,4.3,DOME)
box3(DOME_C[0]-0.08,DOME_C[1]-0.08,11.2,DOME_C[0]+0.08,DOME_C[1]+0.08,12.9,MINAR)
# portico
for v in (-5,-1.7,1.7,5):
    cyl3(5,v,0.6,4.2,0.2,COL)
box3(5,-6,4.2,5.3,6,4.5,ROOF)
for v in (-4.5,-1.5,1.5,4.5):
    dome3(6.5,v,4.4,1.1,1.0,DOME)
# minaret
mx,my = -7.0,9.5
box3(mx-1.8,my-1.8,0,mx+1.8,my+1.8,1.2,MINAR)
cyl3(mx,my,1.2,18.0,1.45,MINAR)
box3(mx-2.0,my-2.0,18.0,mx+2.0,my+2.0,18.6,MINAR)
cyl3(mx,my,18.6,24.0,1.1,MINAR)
dome3(mx,my,24.0,1.1,2.5,DOME)
box3(mx-0.06,my-0.06,26.5,mx+0.06,my+0.06,29.0,MINAR)
# ancillary rooms
box3(-5,4.5,0,0,8,2.8,WALL)
box3(-5,-8,0,-1,-5,2.8,WALL)
box3(-10,-7,0,-7,-4.5,2.8,WALL)
box3(8,8.25,0,12,10.75,3.6,WALL)
# fountain
cyl3(1,0,0.15,0.35,1.5,"#5b9bb5")

for title, elev, azim, fname in [
    ("3D VIEW - FROM COURTYARD / ENTRANCE SIDE", 26, -118, "08_3D_View_Entrance.png"),
    ("3D VIEW - AERIAL FROM QIBLA SIDE", 38, 58, "09_3D_View_Aerial.png"),
]:
    fig = plt.figure(figsize=(17, 12), facecolor="white")
    ax = fig.add_subplot(111, projection="3d")
    pc = Poly3DCollection(faces, facecolors=colors, edgecolors="#4a4a4a", linewidths=0.22, alpha=1.0)
    ax.add_collection3d(pc)
    ax.set_xlim(-13, 27)
    ax.set_ylim(-15, 15)
    ax.set_zlim(0, 30)
    ax.set_box_aspect((40, 30, 26))
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    ax.set_title(title, fontsize=17, pad=18, weight="bold")
    fig.text(0.5, 0.035, "Purana Dhaka Jami Mosque - conceptual massing | Qibla %.2f deg | all dimensions in metres"
             % __import__("mosque_lib").QIBLA_DEG, ha="center", fontsize=10)
    fig.savefig(os.path.join(OUT, fname), dpi=130, facecolor="white", bbox_inches="tight")
    plt.close(fig)
    print("PNG:", fname)
print("RENDERING DONE")
