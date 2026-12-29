# Recovery benchmark, second question: would the same 21 phrases find the stop if they searched full text?
# For each revived control, takes up to -Sample NTRS records on the topic dated from one year before the stop
# to -After years after it (and before the freeze year), in a seeded random order, reads the
# plain-text full text and records every passage holding one of the channel's phrases.
param([int]$Sample = 15, [int]$After = 8, [string]$OutDir = $PSScriptRoot)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$phrases = @(Get-Content "$PSScriptRoot/../ntrs-queries.txt" | Where-Object { $_ -and $_ -notmatch '^#' } | ForEach-Object { $_.Trim().Trim('"') })
$pattern = '(?i)\b(' + (($phrases | ForEach-Object { [regex]::Escape($_) -replace '\\ ', '\s+' }) -join '|') + ')\b'
function Get-Ntrs([string]$url) {
    for ($try = 0; ; $try++) { try { return Invoke-RestMethod -TimeoutSec 60 -Uri $url } catch { if ($try -ge 5) { throw }; Start-Sleep -Seconds ([math]::Pow(2, $try + 2)) } }
}
$rows = @(); $summary = @()
foreach ($c in (Import-Csv -Encoding UTF8 "$PSScriptRoot/controls.csv" | Where-Object kind -eq 'revived')) {
    $from = [int]$c.stop_year - 1; $to = [math]::Min([int]$c.stop_year + $After + 1, [int]$c.freeze_year)
    $found = @{}
    foreach ($q in ($c.topic_query -split '\|')) {
        $r = Get-Ntrs "https://ntrs.nasa.gov/api/citations/search?q=$([uri]::EscapeDataString($q))&published.gte=$from-01-01&published.lt=$to-01-01&page.size=100"
        foreach ($w in $r.results) {
            $link = @($w.downloads | ForEach-Object { $_.links.fulltext } | Where-Object { $_ })[0]
            if ($link -and "$($w.title) $($w.abstract)" -match $c.topic_pattern) { $found[[string]$w.id] = [pscustomobject]@{ id = [string]$w.id; title = $w.title; date = [string]$w.publications[0].publicationDate; link = $link } }
        }
    }
    $pick = @($found.Values | Sort-Object id | Get-Random -Count ([math]::Max(1, [math]::Min($Sample, $found.Count))) -SetSeed 1)
    $read = 0; $with = 0
    foreach ($p in $pick) {
        try { $text = [string](Get-Ntrs "https://ntrs.nasa.gov$($p.link)") } catch { continue }
        $read++
        $text = [regex]::Replace($text, '\s+', ' ')
        $ms = [regex]::Matches($text, $pattern)
        if ($ms.Count) { $with++ }
        foreach ($m in ($ms | Select-Object -First 6)) {
            $a = [math]::Max(0, $m.Index - 220)
            $rows += [pscustomobject]@{ control = $c.control; id = $p.id; date = $p.date.Substring(0, [math]::Min(10, $p.date.Length)); title = $p.title; phrase = $m.Value; passage = $text.Substring($a, [math]::Min(460, $text.Length - $a)) }
        }
        Start-Sleep -Milliseconds 700
    }
    $summary += [pscustomobject]@{ control = $c.control; topic = $c.topic; window = "$from-$($to - 1)"; with_fulltext = $found.Count; read = $read; with_phrase = $with }
    Write-Output ('{0} {1,-36} {2}-{3} available {4,3} read {5,2} with phrase {6,2}' -f $c.control, $c.topic, $from, ($to - 1), $found.Count, $read, $with)
}
$rows | Export-Csv -NoTypeInformation -Encoding UTF8 "$OutDir/fulltext-passages.csv"
$summary | Export-Csv -NoTypeInformation -Encoding UTF8 "$OutDir/fulltext-summary.csv"
