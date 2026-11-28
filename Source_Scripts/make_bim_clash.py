"""Geometry-rich IFC2X3 via IfcOpenShell (FreeCAD BIM alternative) + clash check."""
import os, csv, itertools
import ifcopenshell
import ifcopenshell.api as api
import ifcopenshell.guid as guid

ROOT = r"F:\zzz\58\Mosque_Purana_Dhaka"
OUT = os.path.join(ROOT, "13_BIM_Geometry.ifc")
f = api.run("project.create_file", version="IFC2X3")
person = api.run("owner.add_person", f, identification="SNS", family_name="Sakib", given_name="S M Nazmuz")
org = api.run("owner.add_organisation", f, identification="Concept", name="Concept Design")
f.createIfcPersonAndOrganization(person, org, None)
app = api.run("owner.add_application", f, application_developer=org, version="1.0",
              application_full_name="IfcOpenShell + FreeCAD BIM", application_identifier="BIM")
project = api.run("root.create_entity", f, ifc_class="IfcProject", name="Purana Dhaka Jami Mosque")
api.run("unit.assign_unit", f)
ctx = api.run("context.add_context", f, context_type="Model", context_identifier="Body")
site = api.run("root.create_entity", f, ifc_class="IfcSite", name="Purana Dhaka")
building = api.run("root.create_entity", f, ifc_class="IfcBuilding", name="Jami Mosque")
storey = api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name="Ground Floor")
api.run("aggregate.assign_object", f, products=[site], relating_object=project)
api.run("aggregate.assign_object", f, products=[building], relating_object=site)
api.run("aggregate.assign_object", f, products=[storey], relating_object=building)

US = (8.0, 12.5, 16.5, 20.5, 22.0)
VS = (-8.0, -4.5, 4.5, 8.0)
c1 = [(u, v) for u in (12.5, 16.5, 20.5) for v in (-4.5, 4.5)]
items = []


def add(name, cls, x, y, z, dx, dy, dz):
    items.append((name, cls, x, y, z, dx, dy, dz))


add("Hall Floor Slab", "IfcSlab", 8, -8, 0, 14, 16, 0.15)
add("Courtyard Paving", "IfcSlab", -6, -8, 0, 14, 16, 0.15)
add("Women Gallery Slab", "IfcSlab", 8.375, -7.625, 3.45, 4.125, 15.25, 0.15)
add("Hall Roof Slab", "IfcSlab", 8, -8, 5.4, 14, 16, 0.15)
add("Qibla Wall", "IfcWall", 21.6, -8, 0.75, 0.4, 16, 4.65)
add("South Wall", "IfcWall", 8, -8, 0.75, 0.375, 16, 4.65)
add("North Wall", "IfcWall", 8, 7.625, 0.75, 0.375, 16, 4.65)
add("Entrance Wall", "IfcWall", 7.8, -8, 0.75, 0.375, 16, 4.65)
add("Dome Drum", "IfcElementProxy", 14.4, -3.6, 5.55, 7.2, 7.2, 1.35)
add("Minaret Shaft", "IfcElementProxy", -8.45, 8.05, 1.2, 2.9, 2.9, 16.8)
add("Wudu Block", "IfcBuildingElementProxy", -5, 4.5, 0, 5, 3.5, 2.8)
add("Toilet Block", "IfcBuildingElementProxy", -5, -8, 0, 4, 3, 2.8)
for u in US:
    for v in VS:
        d = 0.45 if (u, v) in c1 else 0.40
        add(f"Column {u} {v}", "IfcColumn", u-d/2, v-d/2, 0, d, d, 5.4)


def place(x, y, z):
    pt = f.createIfcCartesianPoint((float(x), float(y), float(z)))
    return f.createIfcLocalPlacement(None, f.createIfcAxis2Placement3D(pt, None, None))


def representation(dx, dy, dz):
    pts = [f.createIfcCartesianPoint(p) for p in
           [(0.,0.),(float(dx),0.),(float(dx),float(dy)),(0.,float(dy))]]
    poly = f.createIfcPolyline(pts)
    prof = f.createIfcArbitraryClosedProfileDef("AREA", None, poly)
    solid = f.createIfcExtrudedAreaSolid(prof, f.createIfcAxis2Placement3D(
        f.createIfcCartesianPoint((0.,0.,0.)), None, None),
        f.createIfcDirection((0.,0.,1.)), float(dz))
    rep = f.createIfcShapeRepresentation(ctx, "Body", "SweptSolid", [solid])
    return f.createIfcProductDefinitionShape(None, None, [rep])


bbox = []
for name, cls, x, y, z, dx, dy, dz in items:
    cls = "IfcBuildingElementProxy" if cls == "IfcElementProxy" else cls
    obj = api.run("root.create_entity", f, ifc_class=cls, name=name)
    obj.ObjectPlacement = place(x, y, z)
    obj.Representation = representation(dx, dy, dz)
    api.run("spatial.assign_container", f, products=[obj], relating_structure=storey)
    bbox.append((name, x, y, z, x+dx, y+dy, z+dz, cls))

f.write(OUT)
print("IFC with geometry:", OUT, os.path.getsize(OUT), "bytes")

# ---- clash detection (bounding-box overlaps) ----
clashes = []
for a, b in itertools.combinations(bbox, 2):
    ox = min(a[4], b[4]) - max(a[1], b[1])
    oy = min(a[5], b[5]) - max(a[2], b[2])
    oz = min(a[6], b[6]) - max(a[3], b[3])
    if ox > 0.01 and oy > 0.01 and oz > 0.01:
        intentional = ("Column" in a[0] or "Column" in b[0]) and \
                      any(k in (a[0]+b[0]) for k in ("Wall", "Slab", "Drum"))
        clashes.append((a[0], b[0], round(ox,3), round(oy,3), round(oz,3),
                        "INTENTIONAL (embedded)" if intentional else "REVIEW"))
with open(os.path.join(ROOT, "Analysis", "Clash_Report.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Element A", "Element B", "Overlap X m", "Overlap Y m", "Overlap Z m", "Class"])
    w.writerows(clashes)
hard = [c for c in clashes if c[5] == "REVIEW"]
print("Clashes total:", len(clashes), "| review:", len(hard))
rows_html = "".join("<tr>" + "".join("<td>%s</td>" % v for v in row) + "</tr>" for row in clashes)
html = ("<html><head><title>Clash Report</title><style>body{font-family:Segoe UI;margin:40px}"
        "table{border-collapse:collapse;width:100%%}td,th{border:1px solid #ccc;padding:6px}"
        "</style></head><body><h1>IFC Clash Report - Purana Dhaka Jami Mosque</h1>"
        "<p>Designer: S M Nazmuz Sakib | Preliminary</p>"
        "<p>Total overlaps: %d &nbsp; | &nbsp; Need review: %d</p>"
        "<table><tr><th>A</th><th>B</th><th>X</th><th>Y</th><th>Z</th><th>Class</th></tr>%s"
        "</table></body></html>") % (len(clashes), len(hard), rows_html)
with open(os.path.join(ROOT, "Analysis", "Clash_Report.html"), "w") as fh:
    fh.write(html)
print("DONE")
