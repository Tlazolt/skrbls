# Regenerates DASHBOARD.md from the CSVs. Run from anywhere:
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts/make-dashboard.ps1
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path $PSScriptRoot)

$leads     = @(Import-Csv data/leads.csv)
$decisions = @(Import-Csv data/decisions.csv)
$evidence  = @(Import-Csv data/evidence.csv)
$searches  = @(Import-Csv data/searches.csv)
$seeds     = @(Import-Csv mining/seeds.csv)

# The latest decision row for a lead is its status.
$current = @{}
foreach ($d in $decisions) { $current[$d.lead] = $d }
$statusCounts = $current.Values | Group-Object status | Sort-Object Count -Descending
$openQuestions = @($current.Values | Where-Object { $_.open_question }).Count

# Scores, same weights as check.ps1.
$weights = [ordered]@{impact=20;change=20;gap=15;evidence=15;feasibility=10;affordability=10;access=5;transfer=5}
$ranked = foreach ($r in (Import-Csv data/scores.csv)) {
    $sum = 0; $complete = $true
    foreach ($key in $weights.Keys) {
        if (!$r.$key) { $complete = $false; continue }
        $sum += [int]$r.$key * $weights[$key]
    }
    if ($complete) { [pscustomobject]@{Lead=$r.lead;Score=$sum/4;Confidence=$r.confidence} }
}
$ranked = @($ranked | Sort-Object @{e='Score';Descending=$true}, Lead)
# Five rows, plus any lead tied with the fifth.
$cut = if ($ranked.Count -gt 5) { $ranked[4].Score } else { 0 }
$top = @($ranked | Where-Object Score -ge $cut)
$partial = @(Import-Csv data/scores.csv).Count - $ranked.Count
$notRun = @($searches | Where-Object query -eq '(not run)').Count

$checked = @($evidence | Where-Object { $_.check -and $_.check -ne 'unchecked' }).Count
$runs = Get-ChildItem mining/runs -Directory | Sort-Object Name | ForEach-Object { $_.Name }

# Cause tiers, derived by scripts/tier-causes.ps1. Only primary_documented that
# a second reader has checked counts as verified; see methodology/evidence-tiers.md.
$tiers = @()
if (Test-Path data/cause_tiers.csv) { $tiers = @(Import-Csv data/cause_tiers.csv) }
$tierScope = @($tiers | Where-Object status -ne 'Refuted')
$tierCandidates = @($tierScope | Where-Object cause_tier -eq 'primary_documented')
$tierVerified = @($tierCandidates | Where-Object second_reader_checked -eq 'yes')

$sb = New-Object System.Text.StringBuilder
[void]$sb.AppendLine('# Dashboard')
[void]$sb.AppendLine()
[void]$sb.AppendLine("Generated $(Get-Date -Format yyyy-MM-dd) by ``scripts/make-dashboard.ps1``. Do not edit by hand; rerun the script after changing the CSVs.")
[void]$sb.AppendLine()
[void]$sb.AppendLine("Priorities and open work: [ROADMAP.md](ROADMAP.md) and the [issues](https://github.com/Tlazolt/skrbls/issues).")
[void]$sb.AppendLine()
[void]$sb.AppendLine('## Catalog')
[void]$sb.AppendLine()
[void]$sb.AppendLine("$($leads.Count) leads in [data/leads.csv](data/leads.csv); $($current.Count) have a status. $openQuestions carry an open question.")
[void]$sb.AppendLine()
[void]$sb.AppendLine('| Status | Leads |')
[void]$sb.AppendLine('|---|---:|')
foreach ($g in $statusCounts) { [void]$sb.AppendLine("| $($g.Name) | $($g.Count) |") }
[void]$sb.AppendLine()
[void]$sb.AppendLine('## Top scored leads')
[void]$sb.AppendLine()
[void]$sb.AppendLine("$(@($ranked).Count) leads scored in full, $partial more in part. Highest first (0-100), ties included:")
[void]$sb.AppendLine()
[void]$sb.AppendLine('| Lead | Score | Confidence |')
[void]$sb.AppendLine('|---|---:|---|')
foreach ($t in $top) { [void]$sb.AppendLine("| $($t.Lead) | $($t.Score) | $($t.Confidence) |") }
[void]$sb.AppendLine()
[void]$sb.AppendLine('## Seeds waiting at the gate')
[void]$sb.AppendLine()
[void]$sb.AppendLine("$($seeds.Count) candidates in [mining/seeds.csv](mining/seeds.csv). A seed moves to the catalog only at grade A or B, after a second reader has opened its anchor. HOLD seeds are not developed.")
[void]$sb.AppendLine()
[void]$sb.AppendLine('| Seed | Grade | Found via | Hold or closed |')
[void]$sb.AppendLine('|---|---|---|---|')
foreach ($s in $seeds) {
    $hold = if ($s.note -match '\bHOLD\b') { 'HOLD' } elseif ($s.note -cmatch '\bCLOSED\b') { 'closed' } else { '' }
    [void]$sb.AppendLine("| $($s.seed) | $($s.grade) | $($s.found_via) | $hold |")
}
[void]$sb.AppendLine()
[void]$sb.AppendLine('## Evidence and searches')
[void]$sb.AppendLine()
[void]$sb.AppendLine("- $($evidence.Count) evidence rows; $checked checked by a second reader, $($evidence.Count - $checked) unchecked.")
[void]$sb.AppendLine("- $($searches.Count - $notRun) searches logged in [data/searches.csv](data/searches.csv), plus $notRun rows recording that no search was run.")
[void]$sb.AppendLine()
if ($tiers.Count) {
    [void]$sb.AppendLine('## Why the work stopped')
    [void]$sb.AppendLine()
    [void]$sb.AppendLine("Tiers derived by ``scripts/tier-causes.ps1`` into [data/cause_tiers.csv](data/cause_tiers.csv); rubric in [evidence-tiers.md](methodology/evidence-tiers.md). $($tierScope.Count) leads have a stop to explain. **$($tierVerified.Count) causes are verified** -- documented in a source from the time and checked by a second reader. $($tierCandidates.Count - $tierVerified.Count) more are documented and waiting on that check. The table counts all leads, Refuted ones included.")
    [void]$sb.AppendLine()
    [void]$sb.AppendLine('| Tier | Leads |')
    [void]$sb.AppendLine('|---|---:|')
    foreach ($g in ($tiers | Group-Object cause_tier | Sort-Object Count -Descending)) { [void]$sb.AppendLine("| $($g.Name) | $($g.Count) |") }
    [void]$sb.AppendLine()
}
[void]$sb.AppendLine('## Mining runs')
[void]$sb.AppendLine()
foreach ($r in $runs) { [void]$sb.AppendLine("- mining/runs/$r") }
[void]$sb.AppendLine()
[void]$sb.AppendLine('## Reports')
[void]$sb.AppendLine()
[void]$sb.AppendLine('- [Round 1](reports/round-01.md) and its [audit](reports/round-01-audit.md): 100 leads, none Promising.')
[void]$sb.AppendLine('- [Phrase mining pilot 1](reports/phrase-mining-pilot-01.md): 3 grade C seeds.')
[void]$sb.AppendLine('- [NTRS terminated-programme pilot 1](reports/ntrs-terminated-pilot-01.md): 3 grade B seeds.')
[void]$sb.AppendLine('- [Recovery benchmark 1](reports/recovery-benchmark-01.md): stop wording found 2 of 15 revived programmes; a fall in publications flagged 9 of 15.')

Set-Content -LiteralPath DASHBOARD.md -Value $sb.ToString() -Encoding utf8
Write-Output 'Wrote DASHBOARD.md'
