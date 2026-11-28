WORKING SCRIPTS USED TO BUILD THIS DESIGN PACKAGE

These are the scripts that were used while preparing the drawings, models, reports and spreadsheets. They are supplied so that the work can be inspected or regenerated.

DOWNLOAD AND INSTALL

download_tools.py downloads the LibreCAD archive and the FreeCAD archive from GitHub and checks the FreeCAD checksum.
extract_tools.py extracts the LibreCAD archive and tries to extract FreeCAD.
get_7zip_and_extract.py downloads 7-Zip, installs it on drive E and extracts FreeCAD with it.
get_libredwg.py downloads the LibreDWG Windows tools used for DWG conversion.
install_librecad.py downloads and silently installs LibreCAD on drive E.
install_py312.py downloads and silently installs Python 3.12 for OpenSees on drive E.
launch_apps.ps1 opens LibreCAD and FreeCAD with the design files.

DRAWING GENERATION

mosque_lib.py holds the shared parameters, the Qibla calculation, the coordinate transform and the drawing helpers.
make_plans.py generates sheets 01, 02, 03, 06 and 07.
make_elev_sections.py generates sheets 04 and 05.
make_structural.py generates sheets S-001, S-002, S-100, S-101, S-200, S-300, S-400 and S-500.
render_all.py renders every DXF sheet to PNG and draws the two axon views.
render_pdfs.py renders every DXF sheet to a plot ready PDF.
dxf_to_dwg.py converts all DXF sheets to DWG with LibreDWG and verifies the entity counts.

MODELS AND ANALYSIS

build_freecad.py builds the editable FreeCAD model and exports STEP and IFC.
export_ifc.py is a separate IFC export attempt.
make_ifc.py creates a valid simplified IFC2X3 file.
make_bim_clash.py creates the geometry rich IFC and the clash report.
make_analysis.py builds the neutral model and a two dimensional frame check.
make_analysis_decks.py writes the STAAD, SAP2000, ETABS and SAFE text decks.
make_analysis_3d.py runs the independent three dimensional stiffness and modal check.
make_calculix.py writes and runs the CalculiX finite element deck.
make_opensees.py writes the OpenSees model. The generated file in the Analysis folder is run with Python 3.12.
test_opensees_element.py was used to check the OpenSees element syntax.

REPORTS AND SPREADSHEETS

make_report.py copies the plain text report template into the project folder.
make_report_html.py builds the HTML view from the plain text report.
make_docx.py builds the structural calculation report in Word format.
make_loads_specs.py builds the load workbook, the set out coordinates and the technical specifications.
make_spreadsheets.py builds the bar bending schedule, the bill of quantities and the component checks.
make_mep.py builds the plumbing, electrical, fire safety, landscape and joinery sheets.
make_schedules.py builds the door and window, finishes and MEP schedules.
make_full_doc.py builds the HTML view of the full building design document.
make_book.py compiles the full building design PDF book.

The final plain text report template is report_text.txt. Running make_report.py then make_report_html.py restores Design_Report.md and Design_Report.html.
