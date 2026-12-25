# NASA NTRS terminated-programme mining, channel B of methodology/inclusion.md.
# Queries the public NTRS citations API for each line in -QueryFile, fetches up to
# -MaxPerQuery results per query (all results when total <= MaxPerQuery), deduplicates
# by NTRS id, and writes hits.csv and run.json to -OutDir.
# PowerShell 5.1 compatible. No API key required.
param(
    [string]$QueryFile = 'mining/ntrs-queries.txt',
    [string]$OutDir = 'mining/runs/2026-12-24-ntrs',
    [int]$MaxPerQuery = 120,
    [int]$PageSize = 100
)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$headers = @{ 'User-Agent' = 'skrbls-ntrs-mining-script' }

function Invoke-Ntrs([string]$Url) {
    for ($try = 0; $try -lt 5; $try++) {
        try {
            return Invoke-RestMethod -Uri $Url -Headers $headers -TimeoutSec 60
        } catch {
            $code = 0
            if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
            if ($code -in 429, 500, 502, 503, 504) { Start-Sleep -Seconds ([math]::Pow(2, $try + 1)); continue }
            throw "Request failed with status $code ($($_.Exception.Message))"
        }
    }
    throw 'Request failed after 5 tries'
}

$queries = @(Get-Content -LiteralPath $QueryFile -Encoding UTF8 | ForEach-Object { $_.Trim() } | Where-Object { $_ -and $_ -notmatch '^#' })
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

$byId = [ordered]@{}
$counts = New-Object System.Collections.Generic.List[object]
$apiCalls = 0

foreach ($q in $queries) {
    $enc = [uri]::EscapeDataString($q)
    $from = 0
    $fetched = 0
    $total = $null
    $err = ''
    while ($fetched -lt $MaxPerQuery) {
        $size = [math]::Min($PageSize, $MaxPerQuery - $fetched)
        $url = "https://ntrs.nasa.gov/api/citations/search?q=$enc&page.size=$size&page.from=$from"
        try {
            $r = Invoke-Ntrs $url
            $apiCalls++
        } catch {
            $err = "$_"
            Write-Output "FAILED  $q  ($err)"
            break
        }
        if ($null -eq $total) { $total = [int]$r.stats.total }
        $batch = @($r.results)
        if ($batch.Count -eq 0) { break }
        foreach ($w in $batch) {
            $id = [string]$w.id
            if ($byId.Contains($id)) {
                $existing = $byId[$id]
                if ($existing.queries -notcontains $q) { $existing.queries += $q }
                continue
            }
            $pubDate = ''
            if ($w.publications -and $w.publications.Count -gt 0 -and $w.publications[0].publicationDate) {
                $pubDate = [string]$w.publications[0].publicationDate
            } elseif ($w.distributionDate) {
                $pubDate = [string]$w.distributionDate
            }
            $year = ''
            if ($pubDate -match '^(\d{4})') { $year = $Matches[1] }

            $ftLink = ''
            $pdfLink = ''
            if ($w.downloads) {
                foreach ($d in $w.downloads) {
                    if ($d.links.fulltext -and -not $ftLink) { $ftLink = 'https://ntrs.nasa.gov' + $d.links.fulltext }
                    if ($d.links.pdf -and -not $pdfLink) { $pdfLink = 'https://ntrs.nasa.gov' + $d.links.pdf }
                }
            }
            $authors = ''
            if ($w.authorAffiliations) {
                $authors = (@($w.authorAffiliations | ForEach-Object { $_.meta.author.name } | Where-Object { $_ }) -join '; ')
            }
            $reportNums = ''
            if ($w.otherReportNumbers) {
                $reportNums = (@($w.otherReportNumbers | Select-Object -Unique) -join '; ')
            }
            $subjects = ''
            if ($w.subjectCategories) {
                $subjects = (@($w.subjectCategories) -join '; ')
            }
            $abs = ''
            if ($w.abstract) { $abs = [regex]::Replace([string]$w.abstract, '\s+', ' ').Trim() }

            $byId[$id] = [pscustomobject]@{
                id = $id
                year = $year
                pub_date = $pubDate
                sti_type = $w.stiType
                center = $(if ($w.center) { $w.center.code } else { '' })
                title = $(if ($w.title) { [regex]::Replace([string]$w.title, '\s+', ' ').Trim() } else { '' })
                authors = $authors
                report_numbers = $reportNums
                subjects = $subjects
                ntrs_url = "https://ntrs.nasa.gov/citations/$id"
                fulltext_url = $ftLink
                pdf_url = $pdfLink
                queries = @($q)
                abstract = $abs
            }
        }
        $fetched += $batch.Count
        $from += $batch.Count
        if ($from -ge $total) { break }
        Start-Sleep -Milliseconds 250
    }
    $counts.Add([pscustomobject]@{ query = $q; total = $total; fetched = $fetched; error = $err })
    Write-Output ("{0,6}  ({1,3} fetched)  {2}" -f $total, $fetched, $q)
    Start-Sleep -Milliseconds 250
}

$rows = foreach ($v in $byId.Values) {
    [pscustomobject]@{
        id = $v.id
        year = $v.year
        sti_type = $v.sti_type
        center = $v.center
        title = $v.title
        authors = $v.authors
        report_numbers = $v.report_numbers
        subjects = $v.subjects
        queries = ($v.queries -join ' | ')
        ntrs_url = $v.ntrs_url
        fulltext_url = $v.fulltext_url
        pdf_url = $v.pdf_url
        abstract = $v.abstract
    }
}
$rows | Export-Csv -LiteralPath (Join-Path $OutDir 'hits.csv') -NoTypeInformation -Encoding UTF8
[pscustomobject]@{
    date = (Get-Date).ToUniversalTime().ToString('s') + 'Z'
    source = 'NASA NTRS public citations API (https://ntrs.nasa.gov/api/citations/search)'
    max_per_query = $MaxPerQuery
    api_calls = $apiCalls
    unique_works = $byId.Count
    with_fulltext = @($rows | Where-Object { $_.fulltext_url }).Count
    counts = $counts
} | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $OutDir 'run.json') -Encoding UTF8
Write-Output "Done: $($queries.Count) queries, $apiCalls API calls, $($byId.Count) unique works ($(@($rows | Where-Object { $_.fulltext_url }).Count) with fulltext)."
