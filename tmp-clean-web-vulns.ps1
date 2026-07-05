$ErrorActionPreference = 'Stop'

function Convert-Title([string]$slug) {
  $s = $slug -replace '\.md$','' -replace '^vulnerability-','' -replace '-pentesting-web$','' -replace '-attack$',' attack' -replace '-',' ' -replace '\+','and' -replace '\s+',' '
  $lower = $s.Trim().ToLowerInvariant()
  $map = @{
    'cross origin resource sharing cors attack' = 'Cross-Origin Resource Sharing (CORS) Attack'
    'cors origin' = 'CORS Origin Misconfiguration'
    'xxs source code theft' = 'XSS Source Code Theft'
    'xss session cookie stealing' = 'XSS Session Cookie Stealing'
    'csrf manipulation information utilisateur' = 'CSRF User Information Manipulation'
    'authentification api' = 'API Authentication'
    'abus dapi' = 'API Abuse'
    'abus dapi rce' = 'API Abuse RCE'
    'abus api hackthebox' = 'HackTheBox API Abuse'
    'open redirect aucune protection' = 'Open Redirect Without Protection'
    'dig outil axfr' = 'Dig AXFR Zone Transfer'
    'des yaml base64 url' = 'YAML Deserialization Base64 URL'
    'des pickle rce' = 'Pickle Deserialization RCE'
  }
  if ($map.ContainsKey($lower)) { return $map[$lower] }
  $title = (Get-Culture).TextInfo.ToTitleCase($lower)
  $title = $title -replace '\bSqli\b','SQLi' -replace '\bSql\b','SQL' -replace '\bXss\b','XSS' -replace '\bXxs\b','XSS'
  $title = $title -replace '\bXxe\b','XXE' -replace '\bLfi\b','LFI' -replace '\bRfi\b','RFI' -replace '\bSsrf\b','SSRF'
  $title = $title -replace '\bSsti\b','SSTI' -replace '\bCsti\b','CSTI' -replace '\bCsrf\b','CSRF' -replace '\bJwt\b','JWT'
  $title = $title -replace '\bIdor\b','IDOR' -replace '\bRce\b','RCE' -replace '\bApi\b','API' -replace '\bCssi\b','CSSI'
  $title = $title -replace '\bAxfr\b','AXFR' -replace '\bPhp\b','PHP' -replace '\bJson\b','JSON' -replace '\bDns\b','DNS'
  $title = $title -replace '\bXml\b','XML' -replace '\bUrl\b','URL' -replace '\bNtlmv2\b','NTLMv2' -replace '\bIis\b','IIS'
  $title = $title -replace '\bSmb\b','SMB' -replace '\bLdap\b','LDAP'
  return $title
}

function Get-Category([string]$path) {
  if ($path -match 'sql-injection|sqli') { return 'SQL injection' }
  if ($path -match 'xss|xxs|cross-site-scripting') { return 'cross-site scripting' }
  if ($path -match 'xxe|xml-external') { return 'XML external entity injection' }
  if ($path -match 'lfi|local-file-inclusion') { return 'local file inclusion' }
  if ($path -match 'rfi|remote-file-inclusion') { return 'remote file inclusion' }
  if ($path -match 'ssrf') { return 'server-side request forgery' }
  if ($path -match 'ssti|template-injection') { return 'server-side template injection' }
  if ($path -match 'csti') { return 'client-side template injection' }
  if ($path -match 'csrf') { return 'cross-site request forgery' }
  if ($path -match 'upload') { return 'file upload exploitation' }
  if ($path -match 'deserialization|pickle|yaml') { return 'unsafe deserialization' }
  if ($path -match 'graphql') { return 'GraphQL testing' }
  if ($path -match 'api') { return 'API abuse' }
  if ($path -match 'jwt') { return 'JWT abuse' }
  if ($path -match 'idor') { return 'IDOR testing' }
  if ($path -match 'race-condition') { return 'race condition exploitation' }
  if ($path -match 'open-redirect|redirect') { return 'open redirect testing' }
  if ($path -match 'webdav') { return 'WebDAV testing' }
  if ($path -match 'shellshock') { return 'ShellShock exploitation' }
  if ($path -match 'ldap') { return 'LDAP injection' }
  if ($path -match 'xpath') { return 'XPath injection' }
  if ($path -match 'latex') { return 'LaTeX injection' }
  if ($path -match 'cors') { return 'CORS misconfiguration testing' }
  return 'web vulnerability testing'
}

function Get-Artifacts([string]$text) {
  $artifacts = [System.Collections.Generic.List[string]]::new()
  foreach ($m in [regex]::Matches($text, '(?ms)```.*?```')) {
    $block = $m.Value.Trim()
    if ($block.Length -gt 6 -and -not $artifacts.Contains($block)) { $artifacts.Add($block) }
  }
  $candidates = [System.Collections.Generic.List[string]]::new()
  foreach ($line in ($text -split "`r?`n")) {
    $l = $line.Trim()
    if (-not $l) { continue }
    if ($l -match '^---$|^description:|^icon:|^hidden:|^noIndex:|^noRobotsIndex:|^#') { continue }
    if ($l -match '^!\[|<figure|</figure>|<img|\.gitbook/assets') {
      if (-not $artifacts.Contains($l)) { $artifacts.Add($l) }
      continue
    }
    if ($l -match '(curl|wfuzz|ffuf|sqlmap|python3?|nc |netcat|bash|php |ruby|node|npm|wget|chmod|nmap|davtest|cadaver|whatweb|padbuster|jwt\.io|http://|https://|/etc/passwd|/proc/|\.php|\.aspx|\.sh|\.py|\.txt|\.html|\.js|SELECT|UNION|union select|group_concat|information_schema|substring|sleep\(|<script|fetch\(|document\.cookie|\{\{|\}\}|base64|reverse shell|User-Agent|X-Forwarded-For|Content-Type|Authorization|Bearer|Cookie:|PUT |MOVE |GET |POST |DELETE |OPTIONS |admin|password|username)') {
      $candidates.Add($l)
    }
  }
  if ($candidates.Count -gt 0) {
    $dedup = $candidates | Select-Object -Unique | Select-Object -First 80
    $artifacts.Add("```text`r`n" + ($dedup -join "`r`n") + "`r`n```")
  }
  return $artifacts
}

$files = Get-ChildItem -LiteralPath 'web-vulnerabilities' -Recurse -File -Filter '*.md' | Where-Object { $_.Name -ne 'README.md' }
foreach ($file in $files) {
  $raw = Get-Content -Raw -LiteralPath $file.FullName
  $title = Convert-Title $file.Name
  $rel = (Resolve-Path -LiteralPath $file.FullName -Relative) -replace '\\','/'
  $category = Get-Category $rel
  $artifacts = Get-Artifacts $raw
  $description = "Legacy lab note for $category. It is kept hidden and noindexed until the legacy web section is fully reviewed."
  $out = "---`r`ndescription: $description`r`nicon: shield-halved`r`nhidden: true`r`nnoIndex: true`r`nnoRobotsIndex: true`r`n---`r`n`r`n"
  $out += "# $title`r`n`r`n"
  $out += "## Overview`r`n`r`n"
  $out += "This legacy note captures a lab workflow for $category. The migrated prose was consolidated to remove duplicated explanations and non-English filler while keeping the technical artifacts that are useful during a controlled assessment.`r`n`r`n"
  $out += "## Review Checklist`r`n`r`n"
  $out += "- Confirm the affected endpoint, parameter, file upload field, token, or parser behavior before testing.`r`n"
  $out += "- Reproduce the issue with the smallest payload that proves impact.`r`n"
  $out += "- Keep requests, payloads, and screenshots tied to the lab context so the technique is easy to verify later.`r`n"
  $out += "- Do not publish this page until the technique has been manually reviewed against the newer Web Security section.`r`n"
  if ($artifacts.Count -gt 0) {
    $out += "`r`n## Lab Artifacts`r`n`r`n"
    $out += ($artifacts -join "`r`n`r`n") + "`r`n"
  }
  Set-Content -LiteralPath $file.FullName -Value $out -NoNewline
}

"Rebuilt technique pages: $($files.Count)"
