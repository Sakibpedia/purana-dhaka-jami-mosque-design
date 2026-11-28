# Launch installed CAD tools with the mosque design files.
$project = 'F:\zzz\58\Mosque_Purana_Dhaka'
$libre = 'E:\CAD_Tools\LibreCAD_App\LibreCAD.exe'
$freecad = 'E:\CAD_Tools\FreeCAD\FreeCAD_1.1.4-Windows-x86_64-py311\FreeCAD.exe'

if (Test-Path $libre) {
    Write-Host "Starting LibreCAD with ground floor plan"
    Start-Process -FilePath $libre -ArgumentList "`"$project\02_Ground_Floor_Plan.dxf`""
} else { Write-Host 'LibreCAD.exe not found' }

if (Test-Path $freecad) {
    Write-Host "Starting FreeCAD with 3D model"
    Start-Process -FilePath $freecad -ArgumentList "`"$project\10_FreeCAD_3D_Model.FCStd`""
} else { Write-Host 'FreeCAD.exe not found' }
