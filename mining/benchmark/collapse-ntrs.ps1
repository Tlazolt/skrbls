# Recovery benchmark, third question: does stop signal S6 (output on a topic collapses) separate topics that
# were dropped from topics that never were, using only records dated before the freeze year?
#
# Rule, fixed before the first run: count records in five-year bins ending the year before the freeze, as a
# share of all NTRS records in the same bin. A topic is flagged when the last bin's share is below a quarter
# of the highest earlier bin's share, and that highest bin holds at least 10 records.
param([string]$OutDir = $PSScriptRoot, [int]$FirstYear = 1955, [double]$Ratio = 0.25, [int]$MinPeak = 10)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
function Get-Total([string]$query, [int]$from, [int]$to) {
    $q = if ($query) { "q=$([uri]::EscapeDataString($query))&" } else { '' }
    $url = "https://ntrs.nasa.gov/api/citations/search?${q}published.gte=$from-01-01&published.lt=$to-01-01&page.size=1"
    for ($try = 0; ; $try++) { try { $r = Invoke-RestMethod -TimeoutSec 60 -Uri $url; Start-Sleep -Milliseconds 400; return [int]$r.stats.total } catch { if ($try -ge 5) { throw }; Start-Sleep -Seconds ([math]::Pow(2, $try + 2)) } }
}
$all = @{}; $bins = @(); $summary = @()
foreach ($c in (Import-Csv -Encoding UTF8 "$PSScriptRoot/controls.csv")) {
    $mine = @()
    for ($to = [int]$c.freeze_year; $to - 5 -ge $FirstYear; $to -= 5) {
        $from = $to - 5; $key = "$from-$to"
        if (-not $all.ContainsKey($key)) { $all[$key] = Get-Total '' $from $to }
        $n = 0; foreach ($q in ($c.topic_query -split '\|')) { $n += Get-Total $q $from $to }
        $mine += [pscustomobject]@{ control = $c.control; from = $from; to = $to - 1; records = $n; all_records = $all[$key]; per_10000 = [math]::Round(10000 * $n / [math]::Max(1, $all[$key]), 2) }
    }
    $bins += $mine
    $last = $mine[0]; $peak = $mine | Select-Object -Skip 1 | Sort-Object per_10000 -Descending | Select-Object -First 1
    $x = if ($peak.per_10000) { [math]::Round($last.per_10000 / $peak.per_10000, 2) } else { $null }
    $flag = $peak.records -ge $MinPeak -and $null -ne $x -and $x -lt $Ratio
    $summary += [pscustomobject]@{ control = $c.control; kind = $c.kind; topic = $c.topic; peak_bin = "$($peak.from)-$($peak.to)"; peak_records = $peak.records; last_bin = "$($last.from)-$($last.to)"; last_records = $last.records; share_ratio = $x; flagged = $flag }
    Write-Output ('{0} {1,-38} peak {2}-{3} n={4,4}  last n={5,4}  ratio {6,5}  flagged {7}' -f $c.control, $c.topic, $peak.from, $peak.to, $peak.records, $last.records, $x, $flag)
}
$bins | Export-Csv -NoTypeInformation -Encoding UTF8 "$OutDir/collapse-bins.csv"
$summary | Export-Csv -NoTypeInformation -Encoding UTF8 "$OutDir/collapse-summary.csv"
