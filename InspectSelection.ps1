# Read-only AutoCAD selection inspector. Windows PowerShell 5.1.
$ErrorActionPreference = 'Stop'
$cad = [Runtime.InteropServices.Marshal]::GetActiveObject('AutoCAD.Application')
$doc = $cad.ActiveDocument
$selection = $doc.PickfirstSelectionSet
$result = @()
foreach ($entity in $selection) {
    $item = [ordered]@{type=$entity.ObjectName; handle=$entity.Handle; layer=$entity.Layer}
    foreach ($property in @('StartPoint','EndPoint','Coordinates','Center','Radius','Length','Area','Elevation','Closed','InsertionPoint')) {
        try { $value = $entity.$property; if ($null -ne $value) { $item[$property] = $value } } catch {}
    }
    $result += [pscustomobject]$item
}
[pscustomobject]@{drawing=$doc.Name; units=$doc.GetVariable('INSUNITS'); count=$result.Count; objects=$result} | ConvertTo-Json -Depth 8
