# Tests the validation rules in check.ps1, import-batch.ps1 and tier-causes.ps1.
# Works on a copy of the repository's data in a temporary folder; nothing here is changed.
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts/test-scripts.ps1
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot
$temp = Join-Path ([IO.Path]::GetTempPath()) "skrbls-test-$([guid]::NewGuid().ToString('N'))"
$script:failed = 0

function Reset-Copy {
    if (Test-Path $temp) { Remove-Item -Recurse -Force -LiteralPath $temp }
    New-Item -ItemType Directory -Path $temp, "$temp/mining" | Out-Null
    Copy-Item -Recurse -LiteralPath "$root/data", "$root/scripts" -Destination $temp
    Copy-Item -LiteralPath "$root/mining/seeds.csv" -Destination "$temp/mining"
}
function Add-Row([string]$file, [hashtable]$values) {
    $path = "$temp/$file"
    $columns = (Get-Content -LiteralPath $path -TotalCount 1).Trim([char]0xFEFF) -replace '"' -split ','
    $row = [ordered]@{}
    foreach ($c in $columns) { $row[$c] = [string]$values[$c] }
    $all = @(Import-Csv -LiteralPath $path) + [pscustomobject]$row
    $all | Export-Csv -NoTypeInformation -Encoding UTF8 -LiteralPath $path
}
# Expect '' for success, otherwise a pattern the failure message must match.
function Test-Case([string]$name, [string]$expect, [string]$script, [string[]]$arguments, [scriptblock]$setup) {
    Reset-Copy
    & $setup
    $message = ''
    $ErrorActionPreference = 'Continue'
    $out = (& powershell -NoProfile -ExecutionPolicy Bypass -File "$temp/scripts/$script" @arguments 2>&1 | Out-String) -replace '\s+', ' '
    $code = $LASTEXITCODE
    $ErrorActionPreference = 'Stop'
    $ok = if ($expect) { $code -ne 0 -and $out -match $expect } else { $code -eq 0 }
    if ($ok) { Write-Output "pass  $name" }
    else { $script:failed++; Write-Output "FAIL  $name (exit $code)"; Write-Output $out }
}

$lead = @{ id = '9001'; domain = 'Test'; prompt = 'test lead'; url = 'https://example.org/test-lead' }
$intake = @{ lead = '9001'; claim = 'c'; anchor = 'a'; stop_signal = 'S2: report p. 1'; stop_cause = 'F primary_documented'; modern_lever = 'none identified'; found_via = 'B: test'; aliases = 'one; two'; grade = 'B'; second_reader = 'test' }
$held = (Import-Csv "$root/mining/seeds.csv" | Where-Object note -match '\bHOLD\b' | Select-Object -First 1).seed
$anySeed = (Import-Csv "$root/mining/seeds.csv" | Select-Object -First 1).seed
function With([hashtable]$base, [hashtable]$change) { $h = $base.Clone(); foreach ($k in $change.Keys) { $h[$k] = $change[$k] }; $h }

try {
    Test-Case 'repository data is valid' '' 'check.ps1' @() {}
    Test-Case 'a search may name a seed' '' 'check.ps1' @() { Add-Row 'data/searches.csv' @{ lead = $anySeed; query = 'q' } }
    Test-Case 'a search may not name an unknown id' "Unknown lead 'S999'" 'check.ps1' @() { Add-Row 'data/searches.csv' @{ lead = 'S999'; query = 'q' } }
    Test-Case 'evidence may not name a seed' 'Unknown lead' 'check.ps1' @() { Add-Row 'data/evidence.csv' @{ id = 'E99999'; lead = $anySeed } }
    Test-Case 'a later lead needs an intake row' 'no row in data/intake.csv' 'check.ps1' @() { Add-Row 'data/leads.csv' $lead }
    Test-Case 'a later lead with intake passes' '' 'check.ps1' @() { Add-Row 'data/leads.csv' $lead; Add-Row 'data/intake.csv' $intake }
    Test-Case 'grade C is refused' 'only A and B' 'check.ps1' @() { Add-Row 'data/leads.csv' $lead; Add-Row 'data/intake.csv' (With $intake @{ grade = 'C' }) }
    Test-Case 'the retired "stated" cause is refused' 'cause code and tier' 'check.ps1' @() { Add-Row 'data/leads.csv' $lead; Add-Row 'data/intake.csv' (With $intake @{ stop_cause = 'F stated' }) }
    Test-Case 'intake needs a second reader' 'no second_reader' 'check.ps1' @() { Add-Row 'data/leads.csv' $lead; Add-Row 'data/intake.csv' (With $intake @{ second_reader = '' }) }
    if ($held) { Test-Case 'a HOLD seed is refused' 'on HOLD' 'check.ps1' @() { Add-Row 'data/leads.csv' $lead; Add-Row 'data/intake.csv' (With $intake @{ seed = $held }) } }

    $batch = "$temp/batch.json"
    function Write-Batch([hashtable]$top) {
        $l = @{ id = '001'; status = 'Inconclusive'; reason = 'test'; evidence = @(@{ claim_type = 'history'; source_type = 'primary'; claim = 'c'; url = 'https://example.org/x'; locator = 'p. 1' }); searches = @() }
        (With @{ leads = @($l) } $top) | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 -LiteralPath $batch
    }
    Test-Case 'import without a model is refused' 'exact model identifier' 'import-batch.ps1' @('-Path', $batch) { Write-Batch @{ batch = '9001' } }
    Test-Case 'import with a model works' '' 'import-batch.ps1' @('-Path', $batch) { Write-Batch @{ batch = '9001'; model = 'claude-opus-5-5' } }
    $last = @(Import-Csv "$temp/data/decisions.csv")[-1].reviewer
    if ($last -ne 'claude-opus-5-5:batch-9001') { $script:failed++; Write-Output "FAIL  reviewer recorded as '$last'" } else { Write-Output 'pass  reviewer names the model' }
    Test-Case 'a batch number cannot be imported twice under another name' 'already imported as agent:batch-01' 'import-batch.ps1' @('-Path', $batch) { Write-Batch @{ batch = '01'; model = 'claude-opus-5-5' } }

    # second_reader_checked must describe the rows an override lists, not the derived ones.
    $cause = @(Import-Csv "$root/data/evidence.csv" | Where-Object { $_.claim_type -eq 'cause' } | Group-Object lead | Where-Object Count -ge 2)[0].Group
    $set = {
        $rows = Import-Csv "$temp/data/evidence.csv"
        foreach ($r in $rows) { if ($r.lead -eq $cause[0].lead) { $r.check = 'unchecked' }; if ($r.id -eq $cause[1].id) { $r.check = 'confirmed by test' } }
        $rows | Export-Csv -NoTypeInformation -Encoding UTF8 -LiteralPath "$temp/data/evidence.csv"
        $o = @(Import-Csv "$temp/data/cause_tier_overrides.csv" | Where-Object lead -ne $cause[0].lead)
        $o += [pscustomobject]@{ lead = $cause[0].lead; cause_tier = 'primary_documented'; cause_evidence = 'primary_examined'; basis_evidence_ids = $basis; reviewer = 'test'; date = '2026-01-01'; reason = 'test' }
        $o | Export-Csv -NoTypeInformation -Encoding UTF8 -LiteralPath "$temp/data/cause_tier_overrides.csv"
    }
    foreach ($pair in @(@($cause[0].id, 'no'), @($cause[1].id, 'yes'))) {
        $basis = $pair[0]
        Test-Case "override basis $basis tiers" '' 'tier-causes.ps1' @() $set
        $got = (Import-Csv "$temp/data/cause_tiers.csv" | Where-Object lead -eq $cause[0].lead).second_reader_checked
        if ($got -ne $pair[1]) { $script:failed++; Write-Output "FAIL  override basis $basis gave '$got', wanted '$($pair[1])'" } else { Write-Output "pass  override basis $basis gives '$got'" }
    }
} finally {
    if (Test-Path $temp) { Remove-Item -Recurse -Force -LiteralPath $temp }
}
if ($script:failed) { Write-Output "$($script:failed) failed"; exit 1 }
Write-Output 'All passed.'
