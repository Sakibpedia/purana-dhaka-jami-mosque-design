"""Create an IFC2X3 model with the IfcOpenShell bundled inside FreeCAD (API v0.8)."""
import os
import ifcopenshell
import ifcopenshell.api as api

OUT = r"F:\zzz\58\Mosque_Purana_Dhaka\12_Model.ifc"
f = api.run("project.create_file", version="IFC2X3")
user = api.run("owner.add_person", f, identification="SNS", family_name="Sakib", given_name="S M Nazmuz")
org = api.run("owner.add_organisation", f, identification="Concept", name="Concept Design")
f.createIfcPersonAndOrganization(user, org, None)
app = api.run("owner.add_application", f, application_developer=org, version="1.0",
              application_full_name="Concept CAD", application_identifier="ConceptCAD")
project = api.run("root.create_entity", f, ifc_class="IfcProject", name="Purana Dhaka Jami Mosque")
api.run("unit.assign_unit", f)
api.run("context.add_context", f, context_type="Model", context_identifier="Body")

site = api.run("root.create_entity", f, ifc_class="IfcSite", name="Purana Dhaka Site")
building = api.run("root.create_entity", f, ifc_class="IfcBuilding", name="Jami Mosque")
storey = api.run("root.create_entity", f, ifc_class="IfcBuildingStorey", name="Ground Floor")
api.run("aggregate.assign_object", f, products=[site], relating_object=project)
api.run("aggregate.assign_object", f, products=[building], relating_object=site)
api.run("aggregate.assign_object", f, products=[storey], relating_object=building)


def place(x, y, z):
    pt = f.createIfcCartesianPoint((float(x), float(y), float(z)))
    axis = f.createIfcDirection((0.0, 0.0, 1.0))
    ref = f.createIfcDirection((1.0, 0.0, 0.0))
    a3 = f.createIfcAxis2Placement3D(pt, axis, ref)
    return f.createIfcLocalPlacement(None, a3)


elements = [
    ("Prayer Hall Floor", 8.0, -8.0, 0.0),
    ("Prayer Hall Roof", 8.0, -8.0, 5.4),
    ("Qibla Wall", 21.6, -8.0, 0.75),
    ("Entrance Wall", 7.8, -8.0, 0.75),
    ("Women's Gallery", 8.4, -7.6, 3.45),
    ("Main Dome Drum", 14.4, -3.6, 5.55),
    ("Courtyard Paving", -6.0, -8.0, 0.0),
    ("Minaret Shaft", -8.45, 8.05, 1.2),
    ("Wudu Block", -5.0, 4.5, 0.0),
    ("Toilet Block", -5.0, -8.0, 0.0),
]
for name, x, y, z in elements:
    obj = api.run("root.create_entity", f, ifc_class="IfcBuildingElementProxy", name=name)
    obj.ObjectPlacement = place(x, y, z)
    api.run("spatial.assign_container", f, products=[obj], relating_structure=storey)

f.write(OUT)
print("IFC written:", OUT, os.path.getsize(OUT), "bytes")
loaded = ifcopenshell.open(OUT)
print("Reload OK, entities:", len(loaded))
