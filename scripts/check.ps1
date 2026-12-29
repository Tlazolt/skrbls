$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path $PSScriptRoot)
$leads = @(Import-Csv data/leads.csv)
foreach ($field in 'id','prompt','url') {
    if ($leads | Group-Object $field | Where-Object Count -gt 1) { throw "Duplicate $field" }
}
foreach ($row in $leads) {
    if ($row.id -notmatch '^\d{3,}$' -or !$row.domain -or !$row.prompt -or $row.url -notmatch '^https?://\S+$') { throw "Invalid lead $($row.id)" }
    # query and result_label describe how round 1 found its leads. Later leads carry an intake row instead.
    if ([int]$row.id -le 100 -and (!$row.query -or !$row.result_label)) { throw "Invalid lead $($row.id)" }
}
$first = @($leads | Where-Object { [int]$_.id -in 1..100 })
if ($first.Count -ne 100 -or @($first | Group-Object domain).Count -ne 20 -or ($first | Group-Object domain | Where-Object Count -ne 5)) { throw 'Round 1 coverage changed' }
$seeds = @(Import-Csv mining/seeds.csv)
if ($seeds | Group-Object seed | Where-Object Count -gt 1) { throw 'Duplicate seed' }
foreach ($file in 'decisions','scores','evidence','searches') {
    # Continuity checks run while a candidate is still a seed, so searches may name one.
    $known = if ($file -eq 'searches') { @($leads.id) + @($seeds.seed) } else { @($leads.id) }
    foreach ($row in (Import-Csv "data/$file.csv")) {
        if ($row.lead -notin $known) { throw "Unknown lead '$($row.lead)' in $file" }
    }
}
# From round 2 every lead has the record defined in methodology/inclusion.md, in data/intake.csv.
$intake = @(Import-Csv data/intake.csv)
if ($intake | Group-Object lead | Where-Object Count -gt 1) { throw 'Duplicate lead in intake' }
foreach ($row in $leads) {
    if ([int]$row.id -gt 100 -and $row.id -notin $intake.lead) { throw "Lead $($row.id) has no row in data/intake.csv" }
}
$causeTiers = @(Import-Csv data/evidence_tiers.csv | Where-Object field -eq 'cause_tier').value -join '|'
foreach ($i in $intake) {
    if ($i.lead -notin $leads.id) { throw "Unknown lead '$($i.lead)' in intake" }
    foreach ($field in 'claim','anchor','stop_signal','stop_cause','modern_lever','found_via','aliases','second_reader') {
        if (!$i.$field) { throw "Intake for $($i.lead) has no $field (write 'unknown' or 'none identified' where the rubric allows it)" }
    }
    if ($i.grade -cnotin 'A','B') { throw "Intake for $($i.lead) is grade '$($i.grade)'; only A and B enter the catalog" }
    if ($i.stop_signal -cnotmatch '^S[1-6]\b') { throw "Intake for $($i.lead) has no stop signal code" }
    if ($i.stop_cause -cnotmatch "^[TEFPICNRXU] ($causeTiers)\b") { throw "Intake for $($i.lead) needs a cause code and tier, such as 'F primary_documented'" }
    if ($i.seed) {
        $seed = $seeds | Where-Object seed -eq $i.seed
        if (!$seed) { throw "Intake for $($i.lead) names unknown seed $($i.seed)" }
        if ($seed.note -match '\bHOLD\b') { throw "Seed $($i.seed) is on HOLD and cannot be lead $($i.lead)" }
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
