"""Convert every DXF sheet in the project to a plot-ready single-page PDF."""
import os, sys
sys.path.insert(0, r"E:\CAD_Tools\pylibs")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import ezdxf
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, BackgroundPolicy

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
folders = [ROOT, os.path.join(ROOT, "Structural")]

count = 0
for folder in folders:
    for fname in sorted(f for f in os.listdir(folder) if f.lower().endswith(".dxf")):
        try:
            path = os.path.join(folder, fname)
            doc = ezdxf.readfile(path)
            fig = plt.figure(figsize=(23.4, 16.5), facecolor="white")  # A2 landscape
            ax = fig.add_axes([0, 0, 1, 1])
            Frontend(RenderContext(doc), MatplotlibBackend(ax),
                     config=Configuration(background_policy=BackgroundPolicy.WHITE)
                     ).draw_layout(doc.modelspace(), finalize=True)
            ax.set_axis_off()
            pdf = path[:-4] + ".pdf"
            fig.savefig(pdf, format="pdf", facecolor="white", bbox_inches="tight",
                        pad_inches=0.15)
            plt.close(fig)
            count += 1
            print("PDF:", os.path.relpath(pdf, ROOT))
        except Exception as exc:
            print("PDF FAILED:", fname, repr(exc))
print("TOTAL PDFs:", count)
