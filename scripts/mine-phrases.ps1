# Phrase mining, channel A of methodology/inclusion.md.
# For each phrase in mining/phrases.txt: count works whose full text contains it, take a seeded
# random sample of them, then fetch the parsed full text of some and cut out the passage around
# the phrase. Writes hits.csv, contexts.csv and run.json to -OutDir.
# The key is read from OPENALEX_API_KEY and sent only as a header. It is never printed.
param(
    [string]$PhraseFile = 'mining/phrases.txt',
    [string]$OutDir = 'mining/out',
    [string]$Years = '1950-1999',
    [int]$SamplePerPhrase = 20,
    [int]$MaxFullTexts = 60,
    [int]$MaxPhrases = 0,
    [int]$Seed = 20261223,
    # OpenAlex domains: 1 life, 2 social, 3 physical, 4 health sciences. Empty means all.
    [string]$Domains = '1|3|4',
    [string]$Types = 'article|report|dissertation'
)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$key = $env:OPENALEX_API_KEY
$headers = @{ 'User-Agent' = 'phrase-mining-script' }
if ($key) { $headers['Authorization'] = "Bearer $key" }

function Invoke-Api([string]$Url, [switch]$Raw) {
    for ($try = 0; $try -lt 5; $try++) {
        try {
            if ($Raw) { return (Invoke-WebRequest -Uri $Url -Headers $headers -UseBasicParsing -TimeoutSec 90).Content }
            return Invoke-RestMethod -Uri $Url -Headers $headers -TimeoutSec 90
        } catch {
            $code = 0
            if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
            if ($code -in 429, 500, 502, 503, 504) { Start-Sleep -Seconds ([math]::Pow(2, $try + 1)); continue }
            throw "Request failed with status $code"
        }
    }
    throw 'Request failed after 5 tries'
}

$phrases = @(Get-Content -LiteralPath $PhraseFile -Encoding UTF8 | ForEach-Object { $_.Trim() } | Where-Object { $_ -and $_ -notmatch '^#' })
if ($MaxPhrases -gt 0) { $phrases = @($phrases | Select-Object -First $MaxPhrases) }
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$select = 'id,doi,title,publication_year,type,language,cited_by_count,primary_topic,open_access'
$hits = New-Object System.Collections.Generic.List[object]
$counts = New-Object System.Collections.Generic.List[object]
$searchCalls = 0

foreach ($p in $phrases) {
    $term = [uri]::EscapeDataString('"' + $p + '"')
    $scope = "has_fulltext:true,language:en,publication_year:$Years"
    if ($Domains) { $scope += ",primary_topic.domain.id:$Domains" }
    if ($Types) { $scope += ",type:$Types" }
    $filter = "$scope,fulltext.search.exact:$term"
    $url = "https://api.openalex.org/works?filter=$filter&sample=$SamplePerPhrase&seed=$Seed&per-page=$SamplePerPhrase&select=$select"
    try { $r = Invoke-Api $url } catch { Write-Output "FAILED  $p  ($_)"; $counts.Add([pscustomobject]@{phrase=$p;count='';sampled=0;error="$_"}); continue }
    $searchCalls++
    $n = @($r.results).Count
    # A sampled request reports the sample size, so the total needs its own request.
    Start-Sleep -Milliseconds 1300
    $total = ''
    try { $total = (Invoke-Api "https://api.openalex.org/works?filter=$filter&per-page=1&select=id").meta.count; $searchCalls++ } catch { }
    $counts.Add([pscustomobject]@{phrase=$p;count=$total;sampled=$n;error=''})
    Write-Output ("{0,6}  {1}" -f $total, $p)
    foreach ($w in $r.results) {
        $hits.Add([pscustomobject]@{
            phrase = $p
            work = ($w.id -replace '^.*/', '')
            year = $w.publication_year
            type = $w.type
            title = $w.title
            doi = $w.doi
            cited_by = $w.cited_by_count
            field = $w.primary_topic.field.display_name
            subfield = $w.primary_topic.subfield.display_name
            topic = $w.primary_topic.display_name
            oa_status = $w.open_access.oa_status
        })
    }
    Start-Sleep -Milliseconds 1300
}
$hits | Export-Csv -LiteralPath (Join-Path $OutDir 'hits.csv') -NoTypeInformation -Encoding UTF8

# Full text: go round the phrases taking one unseen work at a time, so no phrase dominates.
$contexts = New-Object System.Collections.Generic.List[object]
$seen = @{}
$fetched = 0
$failed = 0
$byPhrase = $hits | Group-Object phrase
$depth = 0
while ($fetched -lt $MaxFullTexts -and $key) {
    $progress = $false
    foreach ($g in $byPhrase) {
        if ($fetched -ge $MaxFullTexts) { break }
        if ($depth -ge $g.Count) { continue }
        $progress = $true
        $h = $g.Group[$depth]
        if ($seen[$h.work]) { continue }
        $seen[$h.work] = $true
        try { $xml = Invoke-Api "https://content.openalex.org/works/$($h.work).grobid-xml" -Raw } catch { $failed++; continue }
        $fetched++
        if ($xml -is [byte[]]) { $xml = [Text.Encoding]::UTF8.GetString($xml) }
        $text = [regex]::Replace(($xml -replace '<[^>]+>', ' '), '\s+', ' ')
        $pattern = [regex]::Escape($h.phrase) -replace '\\ ', '[\s-]+'
        $m = [regex]::Match($text, $pattern, 'IgnoreCase')
        $passage = ''
        if ($m.Success) {
            $start = [math]::Max(0, $m.Index - 450)
            $len = [math]::Min($text.Length - $start, 900 + $m.Length)
            $passage = $text.Substring($start, $len)
        }
        $contexts.Add([pscustomobject]@{
            work = $h.work; year = $h.year; phrase = $h.phrase; title = $h.title; doi = $h.doi
            field = $h.field; position = $(if ($m.Success) { [math]::Round($m.Index / [math]::Max(1, $text.Length), 2) } else { '' })
            passage = $passage
        })
        Start-Sleep -Milliseconds 300
    }
    if (-not $progress) { break }
    $depth++
}
$contexts | Export-Csv -LiteralPath (Join-Path $OutDir 'contexts.csv') -NoTypeInformation -Encoding UTF8
[pscustomobject]@{
    date = (Get-Date).ToUniversalTime().ToString('s') + 'Z'
    years = $Years; domains = $Domains; types = $Types; seed = $Seed; sample_per_phrase = $SamplePerPhrase
    keyed = [bool]$key; search_calls = $searchCalls; full_texts_fetched = $fetched; full_texts_failed = $failed
    counts = $counts
} | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $OutDir 'run.json') -Encoding UTF8
Write-Output "$($phrases.Count) phrases, $($hits.Count) sampled works, $fetched full texts read, $failed full texts failed."
