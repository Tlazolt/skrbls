# Retraction dependence, small pilot. For each retracted DOI: take the retraction date from the
# Retraction Watch CSV, list citing works and their citing sentences from Semantic Scholar, keep
# works dated before the retraction, and flag sentences that sound like use of the result.
# A flag is only a reason to open the citing work. It is not a finding.
# Keyless. CSV source: https://gitlab.com/crossref/retraction-watch-data
# Writes citers.csv and summary.csv to -OutDir.
param(
    [Parameter(Mandatory)][string]$RetractionCsv,
    [Parameter(Mandatory)][string]$OutDir,
    [string[]]$Doi = @('10.1126/science.1215510', '10.1126/science.1254234', '10.1126/science.aaf9671', '10.1038/nature14090'),
    [string]$UseWords = '\b(we (use|used|adopt|adopted|assume|assumed|take|took)|using the|adopt(ed|ing) the|assuming|based on the|our (model|calculation|analysis|result)s?|to explain)\b'
)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
New-Item -ItemType Directory -Force $OutDir | Out-Null

function Get-Json($Url) {
    for ($try = 0; $try -lt 8; $try++) {
        try { return Invoke-RestMethod -Uri $Url -UserAgent 'retraction-pilot' -TimeoutSec 90 }
        catch {
            $code = 0
            if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
            if ($code -notin 429, 500, 502, 503, 504) { throw "Status $code for $Url" }
            Write-Host "status $code, waiting"
            Start-Sleep -Seconds (5 * ($try + 1))
        }
    }
    throw "Gave up on $Url"
}

$notices = Import-Csv -LiteralPath $RetractionCsv
$all = New-Object System.Collections.ArrayList
$summary = foreach ($d in $Doi) {
    $n = $notices | Where-Object { $_.OriginalPaperDOI -eq $d -and $_.RetractionNature -eq 'Retraction' } | Select-Object -First 1
    if (-not $n) { Write-Warning "$d is not in the CSV as a retraction"; continue }
    $retracted = [datetime]::Parse($n.RetractionDate, [Globalization.CultureInfo]::InvariantCulture)
    $offset = 0; $total = 0; $before = 0; $flagged = 0; $undated = 0; $noContext = 0
    do {
        $r = Get-Json "https://api.semanticscholar.org/graph/v1/paper/DOI:$d/citations?fields=title,year,publicationDate,externalIds,contexts,intents,openAccessPdf&limit=500&offset=$offset"
        foreach ($c in $r.data) {
            $p = $c.citingPaper; $total++
            # A year alone counts only when it is earlier than the retraction year.
            if ($p.publicationDate) { $early = [datetime]$p.publicationDate -lt $retracted }
            elseif ($p.year) { $early = $p.year -lt $retracted.Year }
            else { $undated++; continue }
            if (-not $early) { continue }
            $before++
            if (-not $c.contexts) { $noContext++ }
            $use = @($c.contexts | Where-Object { $_ -match $UseWords })
            if ($use.Count) { $flagged++ }
            [void]$all.Add([pscustomobject]@{
                    retracted_doi = $d; citing_doi = $p.externalIds.DOI; arxiv = $p.externalIds.ArXiv
                    date = $p.publicationDate; year = $p.year; title = $p.title
                    flag = [bool]$use.Count; intents = ($c.intents -join ';'); pdf = $p.openAccessPdf.url
                    contexts = ($c.contexts -join ' || ')
                })
        }
        $offset = $r.next
        Start-Sleep -Seconds 3
    } while ($offset)
    [pscustomobject]@{
        doi = $d; retraction_date = $retracted.ToString('yyyy-MM-dd'); reason = $n.Reason
        citing_total = $total; before_retraction = $before; before_without_context = $noContext
        undated = $undated; flagged = $flagged
    }
}
$all | Export-Csv -NoTypeInformation -Encoding UTF8 (Join-Path $OutDir 'citers.csv')
$summary | Export-Csv -NoTypeInformation -Encoding UTF8 (Join-Path $OutDir 'summary.csv')
$summary | Format-List
