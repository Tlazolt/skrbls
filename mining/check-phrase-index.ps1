# Checks OpenAlex full-text phrase search against sets of works where the phrase is expected in
# (nearly) every member, such as a journal's own name or a required closing statement.
# Keyless. A search call costs 0.001 USD and a filter call 0.0001 USD of the 0.10 USD a day that
# everyone on one IP address shares. A run costs about 0.017 USD. Writes counts.csv and sample-*.csv to -OutDir.
param([Parameter(Mandatory)][string]$OutDir)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
New-Item -ItemType Directory -Force $OutDir | Out-Null

$nbs = 'primary_location.source.id:S2764585816|S4210205825|S4210183181|S2765038693|S2764765607|S4210194501'
$energies = 'primary_location.source.id:S198098182,publication_year:2019-2021'
$jpcs = 'primary_location.source.id:S4210187594,publication_year:2016-2018'
$rows = New-Object System.Collections.ArrayList

function Get-Count($Set, $Label, $Filter) {
    $url = 'https://api.openalex.org/works?per_page=1&select=id&filter=' + [uri]::EscapeDataString($Filter)
    $r = Invoke-WebRequest -Uri $url -UserAgent 'phrase-index-check' -UseBasicParsing -TimeoutSec 90
    $j = $r.Content | ConvertFrom-Json
    [void]$rows.Add([pscustomobject]@{ set = $Set; query = $Label; count = $j.meta.count; filter = $Filter; date = (Get-Date -Format s) })
    Write-Host ("{0,-10} {1,-45} {2,10}  left={3}" -f $Set, $Label, $j.meta.count, $r.Headers['X-RateLimit-Remaining'])
    $rows | Export-Csv -NoTypeInformation -Encoding UTF8 (Join-Path $OutDir 'counts.csv')
}

foreach ($s in @(@('nbs', $nbs), @('energies', $energies), @('jpcs', $jpcs))) {
    Get-Count $s[0] 'all works' $s[1]
    Get-Count $s[0] 'has full text' "$($s[1]),has_fulltext:true"
}
$ft = 'has_fulltext:true'
Get-Count 'nbs' 'exact: National Bureau of Standards' "$nbs,$ft,fulltext.search.exact:`"National Bureau of Standards`""
Get-Count 'energies' 'exact: conflict(s) of interest' "$energies,$ft,fulltext.search.exact:(`"conflict of interest`" OR `"conflicts of interest`")"
Get-Count 'energies' 'exact: Creative Commons Attribution' "$energies,$ft,fulltext.search.exact:`"Creative Commons Attribution`""
Get-Count 'jpcs' 'exact: Creative Commons Attribution' "$jpcs,$ft,fulltext.search.exact:`"Creative Commons Attribution`""
Get-Count 'jpcs' 'exact: Published under licence by IOP' "$jpcs,$ft,fulltext.search.exact:`"Published under licence by IOP`""
Get-Count 'all' 'has full text' $ft
foreach ($p in 'work was discontinued', 'funding was withdrawn', 'was abandoned owing to', 'could not be pursued further') {
    Get-Count 'all' "exact: $p" "$ft,fulltext.search.exact:`"$p`""
}
Get-Count 'all' 'stemmed, no full-text filter: funding was withdrawn' 'fulltext.search:"funding was withdrawn"'

# A seeded sample of 50 works from each set, and which of them the phrase fails to match. Open the
# PDFs of the misses to see whether the phrase is really there.
foreach ($s in @(@('nbs', $nbs, '"National Bureau of Standards"'), @('energies', $energies, '("conflict of interest" OR "conflicts of interest")'), @('jpcs', $jpcs, '"Published under licence by IOP"'))) {
    $url = 'https://api.openalex.org/works?sample=50&seed=20261228&per_page=50&select=id,doi,publication_year,best_oa_location&filter=' + [uri]::EscapeDataString("$($s[1]),$ft")
    $sample = (Invoke-RestMethod -Uri $url -UserAgent 'phrase-index-check' -TimeoutSec 90).results
    $ids = ($sample | ForEach-Object { $_.id -replace '.*/', '' }) -join '|'
    $url = 'https://api.openalex.org/works?per_page=50&select=id&filter=' + [uri]::EscapeDataString("ids.openalex:$ids,fulltext.search.exact:$($s[2])")
    $hit = @((Invoke-RestMethod -Uri $url -UserAgent 'phrase-index-check' -TimeoutSec 90).results | ForEach-Object { $_.id })
    $table = $sample | ForEach-Object { [pscustomobject]@{ set = $s[0]; id = ($_.id -replace '.*/', ''); year = $_.publication_year; hit = ($hit -contains $_.id); doi = $_.doi; pdf = $_.best_oa_location.pdf_url } }
    $table | Export-Csv -NoTypeInformation -Encoding UTF8 (Join-Path $OutDir "sample-$($s[0]).csv")
    Write-Host "$($s[0]): $(@($table | Where-Object { $_.hit }).Count) of $(@($table).Count) sampled works match"
}
