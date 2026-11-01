param([switch]$RequireComplete)
$ErrorActionPreference = 'Stop'
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$directory = Join-Path $root 'cheat-sheets'
$readme = [IO.File]::ReadAllText((Join-Path $directory 'README.md'))
$failures = [Collections.Generic.List[string]]::new()
function Get-PageTitle([string]$markdown) {
    $value = [regex]::Match($markdown, '(?m)^title:\s*([^\r\n]+)').Groups[1].Value.Trim()
    if ($value.StartsWith('"')) { return ($value | ConvertFrom-Json) }
    return $value
}
$catalogAll = (Get-Content -LiteralPath (Join-Path $root '.github/cheat-sheets/catalog.json') -Raw | ConvertFrom-Json).pages
$catalog = @($catalogAll | Where-Object { -not $_.publishedFile })
$migratedCatalog = @($catalogAll | Where-Object publishedFile)
$expectedCount = @($catalog).Count
$palette = @('$primary', '$info', '$success', '$warning', '$danger', '$tint', 'red', 'pink', 'violet', 'purple', 'blue', 'cyan', 'green', 'yellow', 'orange')
$manifest = Get-Content -LiteralPath (Join-Path $root '.github/cheat-sheets/categories.json') -Raw | ConvertFrom-Json
$categories = @($manifest.categories)
if ($manifest.version -ne 1 -or $categories.Count -ne 10) { $failures.Add('Expected category manifest version 1 with 10 categories') }
foreach ($field in @('slug', 'title', 'icon', 'color', 'description')) {
    if (@($categories | ForEach-Object { $_.$field } | Sort-Object -Unique).Count -ne $categories.Count) { $failures.Add("Duplicate category $field") }
}
function Test-CardTable([string]$markdown, [string]$label, [int]$expectedCount) {
    if ([regex]::Matches($markdown, '<table data-view="cards" data-full-width="true" data-search="false">').Count -ne 1 -or
        [regex]::Matches($markdown, '<th data-hidden data-card-target data-type="content-ref"></th>').Count -ne 1) {
        $failures.Add("Missing or changed GitBook card table: $label")
    }
    $rows = [regex]::Matches($markdown, '(?s)<tbody>(.*?)</tbody>')
    if ($rows.Count -ne 1 -or [regex]::Matches($rows[0].Value, '<tr>').Count -ne $expectedCount -or [regex]::Matches($rows[0].Value, '<tr>').Count -ne [regex]::Matches($rows[0].Value, '<a href="[^"]+\.md">').Count) {
        $failures.Add("Invalid card rows: $label")
    }
}
Test-CardTable $readme 'Cheat Sheets' $categories.Count
$homeCards = @([regex]::Matches($readme, '(?s)<tr>(?:(?!</tr>).)*<a href="categories/(?<slug>[^"/]+)\.md">(?:(?!</tr>).)*</tr>'))
if (($homeCards | ForEach-Object { $_.Groups['slug'].Value }) -join '|' -cne ($categories.slug -join '|')) { $failures.Add('Homepage category order differs from manifest') }
$cards = @()
$expectedMenu = [Collections.Generic.List[string]]::new()
$expectedMenu.Add('* [Cheat Sheets](cheat-sheets/README.md)')
foreach ($category in $categories) {
    $slug = $category.slug
    if ($slug -cnotmatch '^[a-z0-9]+(?:-[a-z0-9]+)*$' -or $category.icon -cnotmatch '^[a-z0-9]+(?:-[a-z0-9]+)*$' -or $category.color -notin $palette -or -not $category.description -or -not $category.title -or @($category.pages).Count -eq 0) {
        $failures.Add("Invalid category metadata: $slug")
        continue
    }
    $categoryPath = Join-Path $directory "categories/$slug.md"
    $categoryDisplayTitle = if ($category.displayTitle) { $category.displayTitle } else { $category.title }
    $categorySeoTitle = if ($category.seoTitle) { $category.seoTitle } else { $category.title }
    if ($category.navigationTitle) {
        $expectedMenu.Add('  * [' + $category.navigationTitle + '](cheat-sheets/categories/' + $slug + '.md "' + $category.linkTitle + '")')
    } else { $expectedMenu.Add("  * [$($category.title)](cheat-sheets/categories/$slug.md)") }
    if (-not (Test-Path -LiteralPath $categoryPath)) { $failures.Add("Missing category page: $slug"); continue }
    $text = [IO.File]::ReadAllText($categoryPath)
    Test-CardTable $text $slug (@($category.pages).Count + @($category.linkedServices | Where-Object { $_ }).Count)
    $title = Get-PageTitle $text
    $icon = [regex]::Match($text, '(?m)^icon:\s*([^\r\n]+)').Groups[1].Value.Trim()
    $description = ([regex]::Match($text, '(?s)description: >-\r?\n\s+(.*?)\r?\nicon:').Groups[1].Value -replace '\s+', ' ').Trim()
    $h1 = [regex]::Match($text, '(?m)^# ([^\r\n]+)').Groups[1].Value.Trim()
    if ($title -cne $categorySeoTitle -or $h1 -cne $categoryDisplayTitle -or $icon -cne $category.icon -or $description -cne $category.description -or [regex]::Matches($text, '(?m)^# ').Count -ne 1) { $failures.Add("Category metadata mismatch: $slug") }
    $homeCard = @($homeCards | Where-Object { $_.Groups['slug'].Value -ceq $slug })
    if ($homeCard.Count -ne 1) { $failures.Add("Missing or duplicate homepage category card: $slug") } else {
        $row = $homeCard[0].Value
        $cells = [regex]::Matches($row, '(?s)<td>(.*?)</td>')
        if ($cells.Count -ne 4 -or [Net.WebUtility]::HtmlDecode([regex]::Match($row, '<h4>(.*?)</h4>').Groups[1].Value) -cne $categoryDisplayTitle -or
            [Net.WebUtility]::HtmlDecode($cells[2].Groups[1].Value).Trim() -cne $(if ($category.cardDescription) { $category.cardDescription } else { $description }) -or
            [regex]::Match($row, 'class="fa-([^"]+)"').Groups[1].Value -cne $icon -or
            [regex]::Match($row, '>:([^:]+):</i>').Groups[1].Value -cne $icon -or
            [regex]::Match($row, 'style="color:([^;]+);"').Groups[1].Value -cne $category.color) { $failures.Add("Homepage category card mismatch: $slug") }
    }
    $categoryCards = @([regex]::Matches($text, '(?s)<tr>(?:(?!</tr>).)*<a href="\.\./(?<file>[^"/]+\.md)">(?:(?!</tr>).)*</tr>'))
    $pageTargets = @($categoryCards | ForEach-Object { 'cheat-sheets/' + $_.Groups['file'].Value })
    if (($pageTargets -join '|') -cne ($category.pages -join '|')) { $failures.Add("Category cards/order differ from manifest: $slug") }
    foreach ($card in $categoryCards) {
        $cardColor = [regex]::Match($card.Value, 'style="color:([^;]+);"').Groups[1].Value
        if ($cardColor -cne $category.color) { $failures.Add("Card color differs from category: $slug/$($card.Groups['file'].Value)") }
    }
    foreach ($file in $category.pages) {
        if ($file -cnotmatch '^cheat-sheets/[^/]+\.md$' -or $file -eq 'cheat-sheets/README.md') { $failures.Add("Invalid category leaf path: $file"); continue }
        $leafTitle = if (Test-Path -LiteralPath (Join-Path $root $file)) { Get-PageTitle ([IO.File]::ReadAllText((Join-Path $root $file))) } else { '' }
        $leafEntry = @($catalog | Where-Object file -CEQ $file)
        if ($leafEntry.Count -ne 1 -or -not $leafEntry[0].linkTitle) { $failures.Add("Missing catalog link title: $file") }
        $expectedMenu.Add('    * [' + $leafTitle + '](' + $file + ' "' + $leafEntry[0].linkTitle + '")')
    }
    $cards += $categoryCards
}
$categoryFiles = @(Get-ChildItem -LiteralPath (Join-Path $directory 'categories') -Filter '*.md' | ForEach-Object BaseName)
if (Compare-Object ($categories.slug | Sort-Object) ($categoryFiles | Sort-Object)) { $failures.Add('Unlinked or missing category Markdown pages') }
if ($cards.Count -ne $expectedCount) { $failures.Add("Expected $expectedCount cards, found $($cards.Count)") }
$targets = @($cards | ForEach-Object { $_.Groups['file'].Value })
if (($targets | Sort-Object -Unique).Count -ne $targets.Count) { $failures.Add('Duplicate card targets') }
$summary = [IO.File]::ReadAllText((Join-Path $root 'SUMMARY.md'))
$menu = @([regex]::Matches($summary, '\(cheat-sheets/([^/"\)]+\.md)(?: "[^"]*")?\)') | ForEach-Object { $_.Groups[1].Value } | Where-Object { $_ -ne 'README.md' })
if (($targets -join '|') -cne ($menu -join '|')) { $failures.Add('Category cards and SUMMARY page order differs') }
$menuLines = @($summary -split '\r?\n' | Where-Object { $_ -match '\]\(cheat-sheets/' })
if (($menuLines -join "`n") -cne ($expectedMenu -join "`n")) { $failures.Add('SUMMARY category hierarchy, labels or ordering differ from manifest') }
$diskPages = @(Get-ChildItem -LiteralPath $directory -Filter '*.md' | Where-Object Name -ne 'README.md' | ForEach-Object Name)
if (Compare-Object ($targets | Sort-Object) ($diskPages | Sort-Object)) { $failures.Add('Unlinked or missing Markdown pages') }
$catalogTargets = @($catalog | ForEach-Object { $_.file -replace '^cheat-sheets/', '' })
if (@($catalogAll).Count -lt 97 -or ($catalogTargets | Sort-Object -Unique).Count -ne $expectedCount -or (Compare-Object ($catalogTargets | Sort-Object) ($targets | Sort-Object))) { $failures.Add('Catalog and category page coverage differs') }
# Git Sync fallback routes reference the unchanged source files. This validates
# local configuration only; public HTTP redirect behavior needs a site preview.
$configPath = Join-Path $root '.gitbook.yaml'
if (-not (Test-Path -LiteralPath $configPath)) { $failures.Add('Missing GitBook redirect configuration') } else {
    $config = [IO.File]::ReadAllText($configPath)
    if ($config -notmatch '(?m)^root: ./\r?$' -or $config -notmatch '(?m)^structure:\r?\n  readme: README\.md\r?\n  summary: SUMMARY\.md\r?$') { $failures.Add('Unexpected GitBook root or structure configuration') }
    $redirectBlock = [regex]::Match($config, '(?m)^redirects:\r?\n(?<entries>(?:[ \t]+[^\r\n]*(?:\r?\n|$)|\r?\n)*)').Groups['entries'].Value
    $redirects = @([regex]::Matches($redirectBlock, '(?m)^  (?<route>[a-zA-Z0-9_./-]+): (?<file>[a-zA-Z0-9_./-]+\.md)\r?$'))
    $expectedRoutes = @($catalogAll | Where-Object sourcePayloadSha256 | ForEach-Object { $_.file -replace '\.md$', '' })
    $routes = @($redirects | ForEach-Object { $_.Groups['route'].Value })
    if ($expectedRoutes.Count -ne 97 -or ($routes | Sort-Object -Unique).Count -ne $routes.Count -or @($expectedRoutes | Where-Object { $_ -cnotin $routes }).Count) { $failures.Add('GitBook redirects must cover all 97 previous cheat-sheet routes') }
    foreach ($redirect in $redirects) {
        $route = $redirect.Groups['route'].Value
        $file = $redirect.Groups['file'].Value
        $moved = @($migratedCatalog | Where-Object file -CEQ ($route + '.md'))
        $expectedTarget = if ($moved.Count -eq 1) { $moved[0].publishedFile } else { $route + '.md' }
        if (-not (Test-Path -LiteralPath (Join-Path $root $file)) -or $summary -cnotmatch ('\]\(' + [regex]::Escape($file) + '(?: "[^"]*")?\)') -or ($route -cin $expectedRoutes -and $file -cne $expectedTarget)) { $failures.Add("GitBook redirect target mismatch: $route") }
    }
    foreach ($page in $catalogAll) {
        if (-not $page.routeAliases -or @($page.routeAliases | Sort-Object -Unique).Count -ne @($page.routeAliases).Count) { $failures.Add("Missing or duplicate route aliases: $($page.file)") }
        foreach ($alias in $page.routeAliases) {
            $mapping = @($redirects | Where-Object { $_.Groups['route'].Value -ceq $alias })
            $destination = if ($page.publishedFile) { $page.publishedFile } else { $page.file }
            if ($mapping.Count -ne 1 -or $mapping[0].Groups['file'].Value -cne $destination) { $failures.Add("Missing title-change fallback: $alias") }
        }
    }
    $migrationPath = Join-Path $root '.github/cheat-sheets/password-attacks-migration.json'
    if (Test-Path -LiteralPath $migrationPath) {
        $migration = Get-Content -LiteralPath $migrationPath -Raw | ConvertFrom-Json
        if ($migration.version -ne 1 -or @($migration.pages).Count -ne 15 -or @($migration.pages.source | Sort-Object -Unique).Count -ne 15) { $failures.Add('Password Attacks migration must cover 15 unique old pages') }
        foreach ($page in $migration.pages) {
            $legacyRoute = $page.source -replace '(?:/README)?\.md$', ''
            $mapping = @($redirects | Where-Object { $_.Groups['route'].Value -ceq $legacyRoute })
            if ($mapping.Count -ne 1 -or $mapping[0].Groups['file'].Value -cne $page.target) { $failures.Add("Missing or mismatched Password Attacks fallback: $legacyRoute") }
            foreach ($retained in @($page.retainedIn)) {
                if (-not (Test-Path -LiteralPath (Join-Path $root $retained))) { $failures.Add("Missing retained migration example file: $retained") }
            }
        }
    }
    $postMigrationPath = Join-Path $root '.github/cheat-sheets/post-exploitation-migration.json'
    if (-not (Test-Path -LiteralPath $postMigrationPath)) { $failures.Add('Missing Post Exploitation migration manifest') } else {
        $postMigration = Get-Content -LiteralPath $postMigrationPath -Raw | ConvertFrom-Json
        $oldPostPages = @('README', 'alternate-data-streams-ads', 'boot-linux-without-password',
            'convert-putty-key-to-openssh', 'escaping-python-to-normal-bash-linux',
            'escaping-rbash-to-normal-bash-linux', 'extracting-credentials-from-firefox-profile',
            'file-transfer', 'firefox-memory-dump-credential-recovery', 'keepass-memory-dump-.mdp',
            'linux-persistence', 'linux-upgrading-non-interactive-shells',
            'pivoting-port-forwarding-5985-winrm', 'pivoting-windows-powershell',
            'port-forwarding-techniques', 'view-history-on-powershell') | ForEach-Object { "post-exploitation/$_.md" }
        if ($postMigration.version -ne 1 -or @($postMigration.pages).Count -ne 16 -or
            @($postMigration.pages.source | Sort-Object -Unique).Count -ne 16 -or
            (Compare-Object ($oldPostPages | Sort-Object) ($postMigration.pages.source | Sort-Object))) { $failures.Add('Post Exploitation migration must cover all 16 old pages exactly once') }
        foreach ($page in $postMigration.pages) {
            $legacyRoute = $page.source -replace '(?:/README)?\.md$', ''
            $mapping = @($redirects | Where-Object { $_.Groups['route'].Value -ceq $legacyRoute })
            if ($mapping.Count -ne 1 -or $mapping[0].Groups['file'].Value -cne $page.target) { $failures.Add("Missing or mismatched Post Exploitation fallback: $legacyRoute") }
            if (Test-Path -LiteralPath (Join-Path $root $page.source)) { $failures.Add("Retired Post Exploitation source still exists: $($page.source)") }
            foreach ($retained in @($page.target) + @($page.retainedIn)) {
                if (-not $retained -or -not (Test-Path -LiteralPath (Join-Path $root $retained)) -or
                    $summary -cnotmatch ('\]\(' + [regex]::Escape($retained) + '(?: "[^"]*")?\)')) { $failures.Add("Migration destination must exist in SUMMARY: $retained") }
            }
            if (@($page.coverage).Count -eq 0) { $failures.Add("Missing migrated topic coverage: $($page.source)") }
            foreach ($coverage in @($page.coverage)) {
                if (-not $coverage.topic -or -not $coverage.target -or
                    -not (Test-Path -LiteralPath (Join-Path $root $coverage.target)) -or
                    $summary -cnotmatch ('\]\(' + [regex]::Escape($coverage.target) + '(?: "[^"]*")?\)')) {
                    $failures.Add("Invalid topic coverage target: $($page.source)")
                    continue
                }
                $destination = [IO.File]::ReadAllText((Join-Path $root $coverage.target))
                if ($coverage.evidence) {
                    if (-not $destination.Contains([string]$coverage.evidence)) { $failures.Add("Missing migrated topic evidence: $($coverage.topic)") }
                } elseif ($coverage.anchor) {
                    $anchor = ([string]$coverage.anchor).TrimStart('#')
                    $headingText = [regex]::Replace($destination, '(?s)```.*?```', '')
                    $headings = @([regex]::Matches($headingText, '(?m)^#{1,6} ([^\r\n]+)') | ForEach-Object {
                        $heading = [Net.WebUtility]::HtmlDecode($_.Groups[1].Value)
                        $heading = [regex]::Replace($heading, '\[([^\]]+)\]\([^\)]+\)', '$1')
                        $heading = [regex]::Replace($heading, '<[^>]+>|\s*\{#[^}]+\}', '')
                        ([regex]::Replace(($heading.ToLowerInvariant() -replace '[^\p{L}\p{N}_\s-]', ''), '\s+', '-')).Trim('-')
                    })
                    if ($anchor -cnotin $headings -and $destination -cnotmatch ('\{#' + [regex]::Escape($anchor) + '\}')) { $failures.Add("Missing migrated topic anchor: $($coverage.target)#$anchor") }
                } else { $failures.Add("Topic coverage requires evidence or an anchor: $($coverage.topic)") }
            }
        }
        if ($summary -match '\]\(post-exploitation/') { $failures.Add('Retired Post Exploitation links remain in SUMMARY') }
    }
}
$descriptions = [Collections.Generic.List[string]]::new()
$pageTitles = [Collections.Generic.List[string]]::new()
$linkTitles = [Collections.Generic.List[string]]::new()
$results = foreach ($card in $cards) {
    $file = $card.Groups['file'].Value
    $path = Join-Path $directory $file
    if (-not (Test-Path -LiteralPath $path)) {
        $failures.Add("Missing linked page: $file")
        continue
    }
    $text = [IO.File]::ReadAllText($path)
    $title = Get-PageTitle $text
    $displayEntry = @($catalog | Where-Object file -eq "cheat-sheets/$file")
    $displayTitle = if ($displayEntry.Count -eq 1 -and $displayEntry[0].displayTitle) { $displayEntry[0].displayTitle } else { $title }
    $pageTitles.Add($title)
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
    $menuEntry = [regex]::Match($summary, '\[([^\]]+)\]\(cheat-sheets/' + [regex]::Escape($file) + ' "([^"]+)"\)')
    $menuTitle = $menuEntry.Groups[1].Value
    $menuLabel = $menuEntry.Groups[2].Value
    $linkTitles.Add($menuLabel)
    if ($title -cne $menuTitle -or -not $menuLabel -or $cardTitle -cne $menuLabel) { $failures.Add("Page/link/card title mismatch: $file") }
    if (-not $description -or $description -cne $cardDescription) { $failures.Add("Missing or mismatched description: $file") }
    if ($icon -cne $cardShortcode) { $failures.Add("Icon shortcode mismatch: $file") }
    if (-not $title -or -not $h1 -or -not $icon) { $failures.Add("Missing title, H1 or icon: $file") }
    if ($cardColor -notin $palette) { $failures.Add("Invalid card color: $file ($cardColor)") }
    if ($displayTitle -cne $h1 -or $displayTitle -cne $menuLabel) { $failures.Add("Display/H1/link title mismatch: $file") }
    if ($displayEntry[0].displayTitle -and $text -cnotmatch '(?m)^  title:\r?\n    visible: true\r?$') { $failures.Add("GitBook page title must be visible: $file") }
    if ($icon -ne $cardIcon) { $failures.Add("Page/card icon mismatch: $file") }
    $codes = [regex]::Matches($text, '\{% code\b').Count
    if ($codes -ne [regex]::Matches($text, '\{% endcode %\}').Count) { $failures.Add("Unbalanced code blocks: $file") }
    $details = [regex]::Matches($text, '<details open>').Count
    $entry = @($catalog | Where-Object file -eq "cheat-sheets/$file")
    if ($entry.Count -ne 1 -or $entry[0].title -cne $title -or $entry[0].linkTitle -cne $menuLabel -or $entry[0].examples -ne $codes -or $entry[0].sections -ne $details -or $entry[0].status -ne 'populated') { $failures.Add("Catalog entry mismatch: $file") }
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
if (@($pageTitles | Sort-Object -Unique).Count -ne $pageTitles.Count) { $failures.Add('Duplicate page titles') }
if (@($linkTitles | Sort-Object -Unique).Count -ne $linkTitles.Count) { $failures.Add('Duplicate page link titles') }
"Cards: $($cards.Count); populated: $(($results | Where-Object Examples -gt 0).Count); pending: $(($results | Where-Object Examples -eq 0).Count)"
if ($failures.Count) {
    $failures | ForEach-Object { Write-Output "ERROR: $_" }
    exit 1
}
Write-Output 'Structural checks passed.'
