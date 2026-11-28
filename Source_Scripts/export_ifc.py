import FreeCAD as App
import Import
import os

root = r"F:\zzz\58\Mosque_Purana_Dhaka"
fc = os.path.join(root, "10_FreeCAD_3D_Model.FCStd")
out = os.path.join(root, "12_Model.ifc")
doc = App.openDocument(fc)
objs = [o for o in doc.Objects if o.TypeId == "Part::Feature" and not o.Shape.isNull()]
print("Objects:", len(objs))
Import.export(objs, out)
doc.close()
print("Exists:", os.path.exists(out), "Size:", os.path.getsize(out) if os.path.exists(out) else 0)
