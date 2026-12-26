# Mechanical spot check of data/evidence.csv: fetches each cited page and looks for the figures the claim quotes.
# It cannot tell whether a source supports a claim. It only finds rows where the quoted figures are absent from the page,
# which a person or agent should then read. Output: reports/evidence-check.csv
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/check-evidence.ps1 [-Leads 001,002] [-NewOnly]
# -NewOnly checks only evidence rows that the report does not hold yet and keeps the earlier results.
param([string]$Leads = '', [int]$TimeoutSec = 25, [switch]$NewOnly)
$ErrorActionPreference = 'Continue'
$root = Split-Path $PSScriptRoot
$rows = @(Import-Csv -Encoding UTF8 -LiteralPath (Join-Path $root 'data/evidence.csv'))
if ($Leads) { $want = $Leads -split ','; $rows = @($rows | Where-Object { $_.lead -in $want }) }
$kept = @()
if ($NewOnly) {
    $kept = @(Import-Csv -Encoding UTF8 -LiteralPath (Join-Path $root 'reports/evidence-check.csv'))
    $done = @{}; $kept | ForEach-Object { $done[$_.id] = $true }
    $rows = @($rows | Where-Object { -not $done[$_.id] })
}
$tmp = Join-Path ([IO.Path]::GetTempPath()) ("skrbls-check-" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $tmp | Out-Null
$cache = @{}
$out = foreach ($r in $rows) {
    $figures = @([regex]::Matches($r.claim, '\d[\d,]*(?:\.\d+)?') | ForEach-Object { $_.Value.TrimEnd(',') } | Where-Object { ($_ -replace '\D').Length -ge 2 } | Select-Object -Unique)
    $result = ''; $missing = ''
    if ($r.source_type -eq 'inference' -or $r.url -notmatch '^https?://') { $result = 'not_applicable' }
    elseif (-not $figures) { $result = 'no_figures' }
    else {
        $url = ($r.url -split '#')[0]
        if (-not $cache.ContainsKey($url)) {
            $f = Join-Path $tmp ([guid]::NewGuid().ToString('N'))
            & curl.exe -s -L -m $TimeoutSec -A 'Mozilla/5.0 (research link check)' -o $f $url 2>$null
            $text = $null
            if ((Test-Path $f) -and (Get-Item $f).Length -gt 500) {
                $head = [Text.Encoding]::ASCII.GetString([IO.File]::ReadAllBytes($f), 0, 5)
                if ($head -eq '%PDF-') { & pdftotext -q $f "$f.txt" 2>$null; if (Test-Path "$f.txt") { $text = Get-Content -Raw -Encoding UTF8 "$f.txt" } }
                else { $text = (Get-Content -Raw -Encoding UTF8 $f) -replace '<[^>]+>', ' ' }
            }
            $cache[$url] = $text
        }
        $text = $cache[$url]
        if (-not $text -or $text.Length -lt 400) { $result = 'unreachable' }
        else {
            $plain = $text -replace '&nbsp;|\u00a0|\u202f', ' '
            $miss = @($figures | Where-Object { $plain.IndexOf($_) -lt 0 -and $plain.IndexOf(($_ -replace ',', '')) -lt 0 -and $plain.IndexOf(($_ -replace ',', ' ')) -lt 0 })
            $result = if (-not $miss) { 'figures_found' } elseif ($miss.Count -lt $figures.Count) { 'some_missing' } else { 'figures_missing' }
            $missing = $miss -join ' '
        }
    }
    [pscustomobject]@{ id = $r.id; lead = $r.lead; result = $result; missing = $missing; locator = $r.locator; url = $r.url }
}
Remove-Item -Recurse -Force $tmp
if ($NewOnly) { $out = @($kept) + @($out) }
$out | Export-Csv -NoTypeInformation -Encoding UTF8 -LiteralPath (Join-Path $root 'reports/evidence-check.csv')
$out | Group-Object result | Sort-Object Count -Descending | ForEach-Object { '{0,-16} {1}' -f $_.Name, $_.Count }
