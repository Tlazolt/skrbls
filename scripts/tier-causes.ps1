# Derives the evidence tier of each lead's stop cause from the evidence rows
# that are already in the catalog, and writes data/cause_tiers.csv.
#
# The rules are in methodology/evidence-tiers.md and the vocabulary is in
# data/evidence_tiers.csv. Nothing here judges a claim; it reports what kind
# of source the recorded cause rests on, so that a cause read in a source from
# the time is counted separately from one taken on a later account's word.
#
#   scripts/tier-causes.ps1              rewrite data/cause_tiers.csv
#   scripts/tier-causes.ps1 -CheckOnly   fail if the committed file is stale
#
# A value that cannot be derived -- inaccessible, conflicting, or any
# correction a reader makes by hand -- goes in data/cause_tier_overrides.csv
# and wins over the derived value.

[CmdletBinding()]
param([switch]$CheckOnly)

$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path $PSScriptRoot)

$vocab = @(Import-Csv data/evidence_tiers.csv)
$tiers = @($vocab | Where-Object field -eq 'cause_tier' | Select-Object -Expand value)
$states = @($vocab | Where-Object field -eq 'cause_evidence' | Select-Object -Expand value)
if (-not $tiers -or -not $states) { throw 'data/evidence_tiers.csv is missing cause_tier or cause_evidence values' }

$leads = @(Import-Csv data/leads.csv)
$evidence = @(Import-Csv data/evidence.csv)
$searches = @(Import-Csv data/searches.csv)
$decisions = @(Import-Csv data/decisions.csv)

# The latest decision row for a lead is its status, as scripts/check.ps1 reads it.
$status = @{}
foreach ($d in $decisions) { $status[$d.lead] = $d.status }

$searched = @{}
# A row reading (not run) records that no search was made.
foreach ($s in $searches) { if ($s.query -ne '(not run)') { $searched[$s.lead] = $true } }

$overrides = @{}
if (Test-Path data/cause_tier_overrides.csv) {
    foreach ($o in @(Import-Csv data/cause_tier_overrides.csv)) {
        if (-not $o.lead) { continue }
        if ($o.lead -notin $leads.id) { throw "Override for unknown lead $($o.lead)" }
        if ($o.cause_tier -notin $tiers) { throw "Override for $($o.lead) uses unknown cause_tier '$($o.cause_tier)'" }
        if ($o.cause_evidence -notin $states) { throw "Override for $($o.lead) uses unknown cause_evidence '$($o.cause_evidence)'" }
        if (-not $o.reviewer -or -not $o.reason) { throw "Override for $($o.lead) needs a reviewer and a reason" }
        $overrides[$o.lead] = $o
    }
}

# A locator that names only an abstract or a search snippet says the passage
# itself was not read, whatever kind of document it came from.
$unread = 'abstract only|snippet'

$rows = foreach ($lead in $leads) {
    $cause = @($evidence | Where-Object { $_.lead -eq $lead.id -and $_.claim_type -eq 'cause' })
    $primaryRead = @($cause | Where-Object { $_.source_type -eq 'primary' -and $_.locator -notmatch $unread })
    $primaryUnread = @($cause | Where-Object { $_.source_type -eq 'primary' -and $_.locator -match $unread })
    $retrospective = @($cause | Where-Object { $_.source_type -eq 'retrospective' })
    $inference = @($cause | Where-Object { $_.source_type -eq 'inference' })

    if ($cause.Count -eq 0) {
        $tier = 'not_established'
        $basis = @()
        if ($status[$lead.id] -eq 'Refuted') { $state = 'not_applicable' }
        elseif ($searched[$lead.id]) { $state = 'not_located' }
        else { $state = 'not_searched' }
    }
    elseif ($primaryRead.Count -gt 0) {
        $tier = 'primary_documented'
        $state = 'primary_examined'
        $basis = $primaryRead
    }
    elseif ($retrospective.Count -gt 0 -or $primaryUnread.Count -gt 0) {
        $tier = 'secondary_reported'
        $basis = @($primaryUnread) + @($retrospective)
        if ($primaryUnread.Count -gt 0) { $state = 'primary_identified_not_examined' } else { $state = 'secondary_only' }
    }
    else {
        # Only the reviewer's own reasoning. No source states the cause.
        $tier = 'inferred'
        $state = 'not_located'
        $basis = $inference
    }

    $source = 'derived'
    $note = ''
    $ids = ($basis | Select-Object -Expand id) -join '|'

    if ($overrides.ContainsKey($lead.id)) {
        $o = $overrides[$lead.id]
        foreach ($e in ($o.basis_evidence_ids -split '\|' | Where-Object { $_ })) {
            if ($e -notin $cause.id) { throw "Override for $($lead.id) cites $e, which is not a cause row of that lead" }
        }
        $tier = $o.cause_tier
        $state = $o.cause_evidence
        $ids = $o.basis_evidence_ids
        $source = "override:$($o.reviewer)"
        $note = $o.reason
    }

    # After any override, so that it describes the basis rows actually listed.
    $listed = $ids -split '\|'
    $checked = 'no'
    if (@($cause | Where-Object { $_.id -in $listed -and $_.check -match '^confirmed by ' }).Count -gt 0) { $checked = 'yes' }

    [pscustomobject]@{
        lead                 = $lead.id
        status               = $status[$lead.id]
        cause_tier           = $tier
        cause_evidence       = $state
        basis_evidence_ids   = $ids
        second_reader_checked = $checked
        source               = $source
        note                 = $note
    }
}

$rows = @($rows)
$path = 'data/cause_tiers.csv'
$new = ($rows | ConvertTo-Csv -NoTypeInformation) -join "`r`n"

if ($CheckOnly) {
    if (-not (Test-Path $path)) { throw "$path does not exist. Run scripts/tier-causes.ps1 without -CheckOnly." }
    $old = ((Get-Content -LiteralPath $path) -join "`r`n").TrimEnd()
    if ($old -ne $new.TrimEnd()) { throw "$path is stale. Run scripts/tier-causes.ps1 to rebuild it." }
    Write-Output "$path is current."
} else {
    $rows | Export-Csv -Path $path -NoTypeInformation -Encoding UTF8
    Write-Output "Wrote $path"
}

# Only primary_documented counts as verified, and only once a second reader has
# opened the source. Derivation reads the source_type and locator fields, which
# say what kind of document was read and how much of it; it cannot see whether
# the passage actually supports the cause. So the derived count is an upper
# bound and a reading list, not a finding.
$inScope = @($rows | Where-Object status -ne 'Refuted')
$candidates = @($inScope | Where-Object cause_tier -eq 'primary_documented')
$confirmed = @($candidates | Where-Object second_reader_checked -eq 'yes')
Write-Output ''
Write-Output "Leads with a stop to explain: $($inScope.Count) of $($rows.Count) in the catalog (Refuted leads have no stop)."
Write-Output "  cause documented in a source from the time, second reader still to check: $($candidates.Count - $confirmed.Count)"
Write-Output "  cause verified -- second reader opened the source and agreed:             $($confirmed.Count)"
Write-Output ''
Write-Output 'cause_tier'
$rows | Group-Object cause_tier | Sort-Object Count -Descending | ForEach-Object { '  {0,-19} {1}' -f $_.Name, $_.Count }
Write-Output 'cause_evidence'
$rows | Group-Object cause_evidence | Sort-Object Count -Descending | ForEach-Object { '  {0,-32} {1}' -f $_.Name, $_.Count }
Write-Output 'cause_tier by status'
$rows | Group-Object status | Sort-Object Name | ForEach-Object {
    $byTier = $_.Group | Group-Object cause_tier | Sort-Object Name | ForEach-Object { "$($_.Name) $($_.Count)" }
    '  {0,-13} {1}' -f $_.Name, ($byTier -join ', ')
}
