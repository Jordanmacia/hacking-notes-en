param([switch]$RequireComplete)
$ErrorActionPreference = 'Stop'
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$directory = Join-Path $root 'cheat-sheets'
$readme = [IO.File]::ReadAllText((Join-Path $directory 'README.md'))
$cards = [regex]::Matches($readme, '(?s)<tr>(?:(?!</tr>).)*<a href="(?<file>[^"/]+\.md)">(?:(?!</tr>).)*</tr>')
$failures = [Collections.Generic.List[string]]::new()
if ($cards.Count -ne 97) { $failures.Add("Expected 97 cards, found $($cards.Count)") }
$targets = @($cards | ForEach-Object { $_.Groups['file'].Value })
if (($targets | Sort-Object -Unique).Count -ne $targets.Count) { $failures.Add('Duplicate card targets') }
$summary = [IO.File]::ReadAllText((Join-Path $root 'SUMMARY.md'))
$menu = @([regex]::Matches($summary, '\(cheat-sheets/([^\)]+\.md)\)') | ForEach-Object { $_.Groups[1].Value } | Where-Object { $_ -ne 'README.md' })
if (($targets -join '|') -ne ($menu -join '|')) { $failures.Add('README and SUMMARY page order differs') }
$diskPages = @(Get-ChildItem -LiteralPath $directory -Filter '*.md' | Where-Object Name -ne 'README.md' | ForEach-Object Name)
if (Compare-Object ($targets | Sort-Object) ($diskPages | Sort-Object)) { $failures.Add('Unlinked or missing Markdown pages') }
$catalog = (Get-Content -LiteralPath (Join-Path $root '.github/cheat-sheets/catalog.json') -Raw | ConvertFrom-Json).pages
if ((@($catalog | ForEach-Object { $_.file -replace '^cheat-sheets/', '' }) -join '|') -ne ($targets -join '|')) { $failures.Add('Catalog and README page order differs') }
$descriptions = [Collections.Generic.List[string]]::new()
$palette = @('$primary', '$info', '$success', '$warning', '$danger', 'red', 'pink', 'violet', 'purple', 'blue', 'cyan', 'green', 'yellow', 'orange')
$results = foreach ($card in $cards) {
    $file = $card.Groups['file'].Value
    $path = Join-Path $directory $file
    if (-not (Test-Path -LiteralPath $path)) {
        $failures.Add("Missing linked page: $file")
        continue
    }
    $text = [IO.File]::ReadAllText($path)
    $title = [regex]::Match($text, '(?m)^title:\s*([^\r\n]+)').Groups[1].Value.Trim()
    $h1 = [regex]::Match($text, '(?m)^# ([^\r\n]+)').Groups[1].Value.Trim()
    $icon = [regex]::Match($text, '(?m)^icon:\s*([^\r\n]+)').Groups[1].Value.Trim()
    $cardIcon = [regex]::Match($card.Value, 'class="fa-([^"]+)"').Groups[1].Value
    $cardColor = [regex]::Match($card.Value, 'style="color:([^;]+);"').Groups[1].Value
    $cardTitle = [Net.WebUtility]::HtmlDecode([regex]::Match($card.Value, '<h4>(.*?)</h4>').Groups[1].Value)
    $cardShortcode = [regex]::Match($card.Value, '>:([^:]+):</i>').Groups[1].Value
    $description = ([regex]::Match($text, '(?s)description: >-\r?\n\s+(.*?)\r?\nicon:').Groups[1].Value -replace '\s+', ' ').Trim()
    $cells = [regex]::Matches($card.Value, '(?s)<td>(.*?)</td>')
    $cardDescription = if ($cells.Count -ge 3) { [Net.WebUtility]::HtmlDecode($cells[2].Groups[1].Value).Trim() } else { '' }
    $descriptions.Add($description)
    $menuLabel = [regex]::Match($summary, '\[([^\]]+)\]\(cheat-sheets/' + [regex]::Escape($file) + '\)').Groups[1].Value
    if ($title -cne $cardTitle -or $title -cne $menuLabel) { $failures.Add("Card/menu title mismatch: $file") }
    if (-not $description -or $description -cne $cardDescription) { $failures.Add("Missing or mismatched description: $file") }
    if ($icon -cne $cardShortcode) { $failures.Add("Icon shortcode mismatch: $file") }
    if (-not $title -or -not $h1 -or -not $icon) { $failures.Add("Missing title, H1 or icon: $file") }
    if ($cardColor -notin $palette) { $failures.Add("Invalid card color: $file ($cardColor)") }
    if ($title -ne $h1) { $failures.Add("Title/H1 mismatch: $file") }
    if ($icon -ne $cardIcon) { $failures.Add("Page/card icon mismatch: $file") }
    $codes = [regex]::Matches($text, '\{% code\b').Count
    if ($codes -ne [regex]::Matches($text, '\{% endcode %\}').Count) { $failures.Add("Unbalanced code blocks: $file") }
    $details = [regex]::Matches($text, '<details open>').Count
    $entry = @($catalog | Where-Object file -eq "cheat-sheets/$file")
    if ($entry.Count -ne 1 -or $entry[0].title -cne $title -or $entry[0].examples -ne $codes -or $entry[0].sections -ne $details -or $entry[0].status -ne 'populated') { $failures.Add("Catalog entry mismatch: $file") }
    $prose = [regex]::Replace($text, '(?s)```.*?```', '')
    if ([regex]::Matches($prose, '(?m)^# ').Count -ne 1) { $failures.Add("Invalid page heading count: $file") }
    $groupedCodes = 0
    foreach ($group in [regex]::Matches($text, '(?s)<details open>(.*?)</details>')) {
        $groupedCodes += [regex]::Matches($group.Value, '\{% code\b').Count
        if ($group.Value -notmatch '<summary>[^<]+</summary>') { $failures.Add("Missing group title: $file") }
    }
    if ($groupedCodes -ne $codes) { $failures.Add("Examples outside groups: $file") }
    if ($prose -match '\*\*What is .*?(Attacks|Shells|One-Liners|Dorks)\?\*\*|\*\*What is Secrets in Code\?\*\*') { $failures.Add("Plural introduction grammar: $file") }
    # Imported source deliberately includes shell templates such as <BUCKET>.
    # Do not change those when adding highlighting. Exact source fidelity is
    # enforced by import-payload-playground.py --verify in the workflow.
    if (-not $entry[0].sourcePayloadSha256) {
        foreach ($block in [regex]::Matches($text, '(?s)```bash\r?\n(.*?)\r?\n```')) {
            if ($block.Groups[1].Value -match '<[A-Za-z_][A-Za-z0-9_]*>') { $failures.Add("Shell placeholder uses redirection delimiters: $file") }
        }
    }
    if ($text -match '�' -or $prose -match '(?<!`)<probe>') { $failures.Add("Encoding or unescaped XML in prose: $file") }
    # Source payloads intentionally include templates, negative tests and partial
    # tokens. Their fidelity is checked separately; do not "repair" the source.
    if ($details -ne [regex]::Matches($text, '</details>').Count -or $text -match '<details>') { $failures.Add("Closed or unbalanced details: $file") }
    if ([regex]::Matches($text, '(?m)^```').Count % 2) { $failures.Add("Unbalanced fences: $file") }
    if ($RequireComplete -and $codes -eq 0) { $failures.Add("No examples: $file") }
    if ($RequireComplete -and $text -notmatch '\{% hint style="info" %\}') { $failures.Add("Missing introduction hint: $file") }
    if ($prose -match '(?i)content coming soon|cheat sheet covering core concepts|is a cybersecurity topic focused on|authorized testing|testing note') { $failures.Add("Generic or unwanted boilerplate: $file") }
    [pscustomobject]@{File=$file; Examples=$codes; Sections=$details; Status=$(if($codes){'populated'}else{'pending'})}
}
$results | Format-Table -AutoSize | Out-String | Write-Output
if (@($descriptions | Sort-Object -Unique).Count -ne $descriptions.Count) { $failures.Add('Duplicate page descriptions') }
"Cards: $($cards.Count); populated: $(($results | Where-Object Examples -gt 0).Count); pending: $(($results | Where-Object Examples -eq 0).Count)"
if ($failures.Count) {
    $failures | ForEach-Object { Write-Output "ERROR: $_" }
    exit 1
}
Write-Output 'Structural checks passed.'
