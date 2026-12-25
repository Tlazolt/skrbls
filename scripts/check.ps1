$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path $PSScriptRoot)
$leads = @(Import-Csv data/leads.csv)
foreach ($field in 'id','prompt','url') {
    if ($leads | Group-Object $field | Where-Object Count -gt 1) { throw "Duplicate $field" }
}
foreach ($row in $leads) {
    if ($row.id -notmatch '^\d{3,}$' -or !$row.domain -or !$row.prompt -or !$row.query -or !$row.result_label -or $row.url -notmatch '^https?://\S+$') { throw "Invalid lead $($row.id)" }
}
$first = @($leads | Where-Object { [int]$_.id -in 1..100 })
if ($first.Count -ne 100 -or @($first | Group-Object domain).Count -ne 20 -or ($first | Group-Object domain | Where-Object Count -ne 5)) { throw 'Round 1 coverage changed' }
foreach ($file in 'decisions','scores','evidence','searches') {
    foreach ($row in (Import-Csv "data/$file.csv")) {
        if ($row.lead -notin $leads.id) { throw "Unknown lead in $file" }
    }
}
$evidenceIds = @(Import-Csv data/evidence.csv).id
if ($evidenceIds | Group-Object | Where-Object Count -gt 1) { throw 'Duplicate evidence id' }
$decisions = @(Import-Csv data/decisions.csv)
foreach ($d in $decisions) {
    if ($d.status -notin 'Screened','Promising','Investigating','Rediscovered','Dormant','Refuted','Inconclusive','Validated') { throw "Unknown status for $($d.lead)" }
    foreach ($e in ($d.evidence_ids -split '\|' | Where-Object { $_ })) { if ($e -notin $evidenceIds) { throw "Decision for $($d.lead) cites missing evidence $e" } }
    if ($d.status -eq 'Dormant' -and -not $d.revisit_trigger) { throw "Dormant $($d.lead) has no revisit trigger" }
}
# The latest decision row for a lead is its status.
$current = @{}
foreach ($d in $decisions) { $current[$d.lead] = $d.status }
Write-Output "Status of $($current.Count) decided leads:"
$current.Values | Group-Object | Sort-Object Count -Descending | ForEach-Object { '  {0,-13} {1}' -f $_.Name, $_.Count }
$weights = [ordered]@{impact=20;change=20;gap=15;evidence=15;feasibility=10;affordability=10;access=5;transfer=5}
$ranked = foreach ($r in (Import-Csv data/scores.csv)) {
    $sum = 0
    $complete = $true
    foreach ($key in $weights.Keys) {
        if (!$r.$key) { $complete = $false; continue }
        if ($r.$key -notmatch '^[0-4]$') { throw "Invalid $key for $($r.lead)" }
        $sum += [int]$r.$key * $weights[$key]
    }
    if ($complete -and $r.confidence -in 'low','medium','high' -and $r.justification) {
        [pscustomobject]@{Lead=$r.lead;Score=$sum/4;Confidence=$r.confidence}
    }
}
Write-Output "$($leads.Count) leads checked. Round 1 covers 20 fields."
$ranked | Sort-Object Score -Descending
