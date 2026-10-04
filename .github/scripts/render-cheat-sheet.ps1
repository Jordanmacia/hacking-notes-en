param(
    [Parameter(Mandatory)][string]$InputFile,
    [Parameter(Mandatory)][string]$PageFile,
    [switch]$Write
)
$ErrorActionPreference = 'Stop'
$data = Get-Content -LiteralPath $InputFile -Raw | ConvertFrom-Json
$existing = [IO.File]::ReadAllText((Resolve-Path -LiteralPath $PageFile).Path)
$header = [regex]::Match($existing, '(?s)\A---\r?\n.*?\r?\n---')
if (-not $header.Success) { throw 'Page has no YAML frontmatter.' }
$title = [regex]::Match($header.Value, '(?m)^title:\s*([^\r\n]+)').Groups[1].Value.Trim()
if ($data.title -ne $title) { throw "Input title differs from page title: $title" }
if (-not $data.introduction -or -not $data.sections.Count) { throw 'Introduction and sections are required.' }
$body = [Collections.Generic.List[string]]::new()
$body.Add($header.Value)
$body.Add("`n# $title`n")
$body.Add("## $title — Cheat Sheet`n")
$body.Add('{% hint style="info" %}')
$question = if ($title -match '(Attacks|Shells|One-Liners|Dorks)$|^Secrets in Code$') { 'What are' } else { 'What is' }
$body.Add("**$question ${title}?**`n")
$body.Add($data.introduction)
$body.Add("{% endhint %}`n")
foreach ($section in $data.sections) {
    if (-not $section.title -or -not $section.entries.Count) { throw 'Sections need a title and entries.' }
    $body.Add("<details open>`n")
    $body.Add('<summary>' + [Net.WebUtility]::HtmlEncode($section.title) + "</summary>`n")
    foreach ($entry in $section.entries) {
        if (-not $entry.title -or -not $entry.code -or $entry.title -match '["\r\n]') { throw 'Entries need code and a single-line title without double quotes.' }
        if ($entry.code -match '(?m)^```' -or $entry.code -match '\{% (endcode|endhint)') { throw 'Code contains a reserved Markdown/GitBook delimiter.' }
        $language = if ($entry.language) { $entry.language } else { 'text' }
        if ($language -notmatch '^[a-zA-Z0-9_+-]+$') { throw 'Invalid code language.' }
        if ($entry.context) { $body.Add($entry.context + "`n") }
        $body.Add('{% code title="' + $entry.title + '" overflow="wrap" %}')
        $body.Add('```' + $language)
        $body.Add($entry.code)
        $body.Add('```')
        $body.Add("{% endcode %}`n")
    }
    $body.Add("</details>`n")
}
$rendered = ($body -join "`n") + "`n"
if ($Write) {
    [IO.File]::WriteAllText((Resolve-Path -LiteralPath $PageFile).Path, $rendered, [Text.UTF8Encoding]::new($false))
    "Rendered $PageFile"
} else {
    $rendered
}
