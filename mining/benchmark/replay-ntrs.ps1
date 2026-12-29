# Recovery benchmark for channel B. For each control in controls.csv it asks:
#   pool   which records returned by the channel's own queries, dated before the freeze year, are about the topic?
#   field  how many NTRS records on the topic exist before the freeze year, and how many of those abstracts
#          carry any wording of a stop at all? This is what a better query list could have reached.
# The pool is a complete run of mine-ntrs.ps1 (every match of every query fetched), so filtering it by year
# gives what the same queries would have returned on that date, apart from records added to NTRS later.
# No key needed. PowerShell 5.1.
param(
    [string]$PoolFile = "$PSScriptRoot/../runs/2026-12-24-ntrs/hits.csv",
    [string]$Controls = "$PSScriptRoot/controls.csv",
    [string]$OutDir = $PSScriptRoot,
    [int]$MaxPerTopic = 1000
)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$stopWords = '\b(terminat|cancel|discontinu|abandon|curtail|shelved|phased out|halted|budget cut|lack of fund|funding cut|not pursued|not continued|ended in|was ended|suspended)'
$poolRows = @(Import-Csv -Encoding UTF8 -LiteralPath $PoolFile)
if ($poolRows.Count -lt 100) { throw "Pool file has only $($poolRows.Count) records" }
$hits = @(); $wide = @(); $summary = @()
foreach ($c in (Import-Csv -Encoding UTF8 -LiteralPath $Controls)) {
    $freeze = [int]$c.freeze_year
    $mine = @($poolRows | Where-Object { $_.year -and [int]$_.year -lt $freeze -and "$($_.title) $($_.abstract)" -match $c.topic_pattern })
    foreach ($m in $mine) { $hits += [pscustomobject]@{ control = $c.control; id = $m.id; year = $m.year; title = $m.title; queries = $m.queries } }
    $field = @{}; $total = 0
    foreach ($q in ($c.topic_query -split '\|')) {
        $from = 0
        do {
            $url = "https://ntrs.nasa.gov/api/citations/search?q=$([uri]::EscapeDataString($q))&published.lt=$freeze-01-01&page.size=100&page.from=$from"
            for ($try = 0; ; $try++) { try { $r = Invoke-RestMethod -Uri $url -TimeoutSec 60; break } catch { if ($try -ge 4) { throw }; Start-Sleep -Seconds ([math]::Pow(2, $try + 1)) } }
            if ($from -eq 0) { $total += [int]$r.stats.total }
            foreach ($w in $r.results) { $field[[string]$w.id] = $w }
            $from += 100
            Start-Sleep -Milliseconds 250
        } while ($from -lt [math]::Min([int]$r.stats.total, $MaxPerTopic) -and @($r.results).Count)
    }
    $withStop = @($field.Values | Where-Object { "$($_.title) $($_.abstract)" -match $c.topic_pattern -and "$($_.title) $($_.abstract)" -match $stopWords })
    foreach ($w in $withStop) {
        $text = [regex]::Replace("$($w.title) || $($w.abstract)", '\s+', ' ')
        $m = [regex]::Match($text, "(?i).{0,140}($stopWords).{0,140}")
        $date = [string]$w.publications[0].publicationDate
        $wide += [pscustomobject]@{ control = $c.control; id = $w.id; year = $(if ($date.Length -ge 4) { $date.Substring(0, 4) }); title = $w.title; passage = $m.Value; in_pool = ([string]$w.id -in $mine.id) }
    }
    $summary += [pscustomobject]@{ control = $c.control; kind = $c.kind; topic = $c.topic; freeze_year = $freeze; pool_hits = $mine.Count; field_records = $field.Count; field_total = $total; field_with_stop_wording = $withStop.Count }
    Write-Output ('{0} {1,-40} pool {2,3}  field {3,5}  stop wording {4,3}' -f $c.control, $c.topic, $mine.Count, $field.Count, $withStop.Count)
}
$hits | Export-Csv -NoTypeInformation -Encoding UTF8 -LiteralPath "$OutDir/pool-hits.csv"
$wide | Export-Csv -NoTypeInformation -Encoding UTF8 -LiteralPath "$OutDir/field-stop-wording.csv"
$summary | Export-Csv -NoTypeInformation -Encoding UTF8 -LiteralPath "$OutDir/summary.csv"
