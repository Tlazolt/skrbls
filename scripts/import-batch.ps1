# Validates one shallow-pass batch file and appends it to the data tables.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/import-batch.ps1 -Path submissions/round-01/batch-01.json
# Agents never assign evidence IDs. This script does, so parallel batches cannot collide.
# A re-pass of a lead that already has a decision may list "prior_evidence": existing evidence IDs for the
# same lead that still support the new decision. The new decision row becomes the lead's status, and any
# earlier score row for the lead is replaced.
# The reviewer is recorded as <model>:batch-NN. The model identifier comes from "model" in the JSON, or from
# -Model for a file that lacks it; importing without one fails.
param(
    [Parameter(Mandatory)][string]$Path,
    [string]$Date = (Get-Date -Format 'yyyy-MM-dd'),
    [string]$Index = 'WebSearch',
    [string]$Model,
    [switch]$CheckOnly
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot
$file = (Resolve-Path -LiteralPath $Path).Path
$batch = Get-Content -Raw -Encoding UTF8 -LiteralPath $file | ConvertFrom-Json
if (-not $Model) { $Model = [string]$batch.model }
$reviewer = "${Model}:batch-$($batch.batch)"

$statuses = 'Promising','Screened','Rediscovered','Refuted','Dormant','Inconclusive'
$scored = 'Promising','Screened','Dormant'
$claimTypes = 'performance','history','interruption','cause','changed_constraint','current_activity','contrary'
$sourceTypes = 'primary','retrospective','inference'
$criteria = 'impact','change','gap','evidence','feasibility','affordability','access','transfer'

function Read-Table($name) { @(Import-Csv -Encoding UTF8 -LiteralPath (Join-Path $root "data/$name.csv")) }
function Write-Table($name, $rows, $columns) {
    $rows | Select-Object $columns | Export-Csv -NoTypeInformation -Encoding UTF8 -LiteralPath (Join-Path $root "data/$name.csv")
}
function Flat($text) { if ($null -eq $text) { '' } else { (([string]$text) -replace '\s+', ' ').Trim() } }

$leadIds = (Read-Table 'leads').id
$priorRows = Read-Table 'evidence'
$problems = @()
$seen = @{}
foreach ($l in $batch.leads) {
    $id = [string]$l.id
    if ($id -notin $leadIds) { $problems += "$id is not in the catalog" }
    if ($seen[$id]) { $problems += "$id appears twice" }
    $seen[$id] = $true
    if ($l.status -notin $statuses) { $problems += "$id has unknown status '$($l.status)'" }
    if (-not (Flat $l.reason)) { $problems += "$id has no reason" }
    if ($l.status -eq 'Refuted' -and (Flat $l.reason) -notmatch '^(never lapsed|claim contradicted):') { $problems += "$id is Refuted without a 'never lapsed:' or 'claim contradicted:' reason" }
    if ($l.status -eq 'Dormant' -and -not (Flat $l.revisit_trigger)) { $problems += "$id is Dormant without a revisit trigger" }
    if ($l.status -eq 'Promising' -and -not (Flat $l.open_question)) { $problems += "$id is Promising without an open question" }
    $mayScore = ($l.status -in $scored) -or ($l.status -eq 'Rediscovered' -and (Flat $l.open_question))
    if (-not $mayScore -and $null -ne $l.scores) { $problems += "$id is $($l.status) but carries scores" }
    foreach ($p in @($l.prior_evidence)) {
        if ($null -eq $p) { continue }
        $hit = $priorRows | Where-Object { $_.id -eq $p }
        if (-not $hit) { $problems += "$id prior_evidence $p does not exist" }
        elseif ($hit.lead -ne $id) { $problems += "$id prior_evidence $p belongs to lead $($hit.lead)" }
    }
    if (-not $l.evidence) { $problems += "$id has no evidence" }
    foreach ($e in $l.evidence) {
        if ($e.claim_type -notin $claimTypes) { $problems += "$id evidence has claim_type '$($e.claim_type)'" }
        if ($e.source_type -notin $sourceTypes) { $problems += "$id evidence has source_type '$($e.source_type)'" }
        if ($e.source_type -ne 'inference' -and (Flat $e.url) -notmatch '^https?://\S+$') { $problems += "$id evidence has no usable url" }
        if (-not (Flat $e.claim)) { $problems += "$id evidence has an empty claim" }
    }
    if ($l.scores) {
        foreach ($c in $criteria) {
            $v = $l.scores.$c
            if ($null -ne $v -and "$v" -notmatch '^[0-4]$') { $problems += "$id score $c is '$v'" }
        }
        if ($l.scores.confidence -notin 'low','medium','high') { $problems += "$id has confidence '$($l.scores.confidence)'" }
    }
}
if ($problems) { $problems | ForEach-Object { Write-Output "PROBLEM: $_" }; throw "$($problems.Count) problems in $file" }
Write-Output "$($batch.leads.Count) leads valid in batch $($batch.batch)"
$modelOk = $Model -match '^[a-z][a-z0-9.\-]*\d[a-z0-9.\-]*$'
if ($CheckOnly) {
    if (-not $modelOk) { Write-Warning "No exact model identifier. Add ""model"" to the JSON, for example ""claude-opus-5-5"", before importing." }
    return
}
if (-not $modelOk) { throw "An exact model identifier is needed, for example ""model"": ""claude-opus-5-5"" in the JSON or -Model. Got '$Model'." }

$decisions = @(Read-Table 'decisions')
# Compare the batch number, not the whole reviewer: round 1 batches were recorded as agent:batch-NN.
$prior = $decisions | Where-Object { $_.reviewer -match ":batch-$([regex]::Escape([string]$batch.batch))$" } | Select-Object -First 1
if ($prior) { throw "Batch $($batch.batch) is already imported as $($prior.reviewer)" }
$evidence = @(Read-Table 'evidence')
$searches = @(Read-Table 'searches')
$scores = @(Read-Table 'scores')
$next = 1 + [int](($evidence | ForEach-Object { [int]($_.id -replace '\D') } | Measure-Object -Maximum).Maximum)

foreach ($l in $batch.leads) {
    $id = [string]$l.id
    $ids = @($l.prior_evidence | Where-Object { $_ })
    $scores = @($scores | Where-Object { $_.lead -ne $id })
    foreach ($e in $l.evidence) {
        $eid = 'E{0:D4}' -f $next; $next++; $ids += $eid
        $evidence += [pscustomobject]@{ id=$eid; lead=$id; claim_type=$e.claim_type; claim=(Flat $e.claim); source_type=$e.source_type; url=(Flat $e.url); locator=(Flat $e.locator); reviewer=$reviewer; date=$Date; check='unchecked' }
    }
    foreach ($s in $l.searches) {
        $searches += [pscustomobject]@{ lead=$id; date=$Date; index=$Index; query=(Flat $s.query); coverage=(Flat $s.coverage); limitations=(Flat $s.limitations); reviewer=$reviewer }
    }
    $decisions += [pscustomobject]@{ lead=$id; date=$Date; reviewer=$reviewer; status=$l.status; reason=(Flat $l.reason); evidence_ids=($ids -join '|'); revisit_trigger=(Flat $l.revisit_trigger); summary=(Flat $l.summary); open_question=(Flat $l.open_question); catalog_link=(Flat $l.catalog_link) }
    if ($l.scores) {
        $row = [ordered]@{ lead=$id }
        foreach ($c in $criteria) { $row[$c] = if ($null -eq $l.scores.$c) { '' } else { [string]$l.scores.$c } }
        $row.confidence = $l.scores.confidence; $row.justification = (Flat $l.scores.justification); $row.reviewer = $reviewer
        $scores += [pscustomobject]$row
    }
}
Write-Table 'evidence' $evidence @('id','lead','claim_type','claim','source_type','url','locator','reviewer','date','check')
Write-Table 'searches' $searches @('lead','date','index','query','coverage','limitations','reviewer')
Write-Table 'decisions' $decisions @('lead','date','reviewer','status','reason','evidence_ids','revisit_trigger','summary','open_question','catalog_link')
Write-Table 'scores' $scores (@('lead') + $criteria + @('confidence','justification','reviewer'))
Write-Output "Imported batch $($batch.batch) as $reviewer"
