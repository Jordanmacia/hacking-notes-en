---
description: >-
  Linux and Windows commands to locate files, filter text, search recursively,
  and extract or transform command output using Bash, CMD and PowerShell.
icon: magnifying-glass
---

# File Searching and Text Filtering Cheat Sheet: Linux and Windows

## File Searching & Text Filtering — Cheat Sheet

{% hint style="info" %}
Use these commands to locate files by metadata, search their contents, and narrow command output. Replace example paths and patterns as needed. Linux examples use GNU utilities; Windows examples identify the required shell.
{% endhint %}

<details open>

<summary>Linux — File Searching (find, locate)</summary>

Use quotes around glob patterns so the shell does not expand them before `find` runs. `2>/dev/null` hides errors, including denied paths; omit it when diagnosing incomplete results.

{% code title="List files recursively" overflow="wrap" %}
```bash
find . -type f
```
{% endcode %}

{% code title="List directories recursively" overflow="wrap" %}
```bash
find . -type d
```
{% endcode %}

{% code title="Find symbolic links" overflow="wrap" %}
```bash
find . -type l
```
{% endcode %}

{% code title="Find by exact name, ignoring case" overflow="wrap" %}
```bash
find / -type f -iname 'example.conf' 2>/dev/null
```
{% endcode %}

{% code title="Find files by extension" overflow="wrap" %}
```bash
find . -type f -name '*.conf'
```
{% endcode %}

{% code title="Match multiple extensions" overflow="wrap" %}
```bash
find . -type f \( -name '*.conf' -o -name '*.txt' \)
```
{% endcode %}

{% code title="Find hidden files" overflow="wrap" %}
```bash
find . -type f -name '.*'
```
{% endcode %}

{% code title="Limit search depth" overflow="wrap" %}
```bash
find . -maxdepth 2 -type f
```
{% endcode %}

{% code title="Exclude a directory" overflow="wrap" %}
```bash
find . -type d -name '.git' -prune -o -type f -print
```
{% endcode %}

{% code title="Find files larger than 100 MiB" overflow="wrap" %}
```bash
find . -type f -size +100M
```
{% endcode %}

{% code title="Find empty files" overflow="wrap" %}
```bash
find . -type f -empty
```
{% endcode %}

{% code title="Find files modified in the last hour" overflow="wrap" %}
```bash
find . -type f -mmin -60
```
{% endcode %}

{% code title="Find files modified in the last seven days" overflow="wrap" %}
```bash
find . -type f -mtime -7
```
{% endcode %}

{% code title="Find files modified after a date" overflow="wrap" %}
```bash
find . -type f -newermt '2026-01-01'
```
{% endcode %}

{% code title="Find files by owner or group" overflow="wrap" %}
```bash
find . -type f -user alice
find . -type f -group developers
```
{% endcode %}

{% code title="Find files writable by the current user" overflow="wrap" %}
```bash
find . -type f -writable
```
{% endcode %}

{% code title="Find world-writable files" overflow="wrap" %}
```bash
find . -type f -perm -0002
```
{% endcode %}

{% code title="Print size, owner and path" overflow="wrap" %}
```bash
find . -type f -printf '%s %u %p\n'
```
{% endcode %}

{% code title="Search file contents using find and grep" overflow="wrap" %}
```bash
find . -type f -name '*.conf' -exec grep -nH -- 'keyword' {} +
```
{% endcode %}

{% code title="Find indexed paths (requires locate and an up-to-date database)" overflow="wrap" %}
```bash
locate -i example.conf
```
{% endcode %}

</details>

<details open>

<summary>Linux — Text Filtering (grep)</summary>

`grep` is case-sensitive by default. Use `-E` for extended regular expressions and `-F` for literal strings. For security-specific patterns, see [Security Regex](../regex-security.md).

{% code title="Search for a literal string" overflow="wrap" %}
```bash
grep -F -- 'keyword' file.txt
```
{% endcode %}

{% code title="Case-insensitive search" overflow="wrap" %}
```bash
grep -i -- 'keyword' file.txt
```
{% endcode %}

{% code title="Show line numbers" overflow="wrap" %}
```bash
grep -n -- 'keyword' file.txt
```
{% endcode %}

{% code title="Exclude matching lines" overflow="wrap" %}
```bash
grep -v -- 'keyword' file.txt
```
{% endcode %}

{% code title="Match whole words or entire lines" overflow="wrap" %}
```bash
grep -w -- 'keyword' file.txt
grep -x -- 'keyword' file.txt
```
{% endcode %}

{% code title="Count matching lines" overflow="wrap" %}
```bash
grep -c -- 'keyword' file.txt
```
{% endcode %}

{% code title="Print only the matched text" overflow="wrap" %}
```bash
grep -o -- 'keyword' file.txt
```
{% endcode %}

{% code title="Limit matches per file" overflow="wrap" %}
```bash
grep -m 5 -- 'keyword' file.txt
```
{% endcode %}

{% code title="Search recursively, ignoring binary files" overflow="wrap" %}
```bash
grep -rIn -- 'keyword' .
```
{% endcode %}

{% code title="Search recursively, case-insensitive, filenames only" overflow="wrap" %}
```bash
grep -ril -- 'keyword' .
```
{% endcode %}

{% code title="List files without a match" overflow="wrap" %}
```bash
grep -rIL -- 'keyword' .
```
{% endcode %}

{% code title="Include or exclude file extensions" overflow="wrap" %}
```bash
grep -rIn --include='*.conf' -- 'keyword' .
grep -rIn --exclude='*.log' -- 'keyword' .
```
{% endcode %}

{% code title="Exclude directories" overflow="wrap" %}
```bash
grep -rIn --exclude-dir='.git' --exclude-dir='node_modules' -- 'keyword' .
```
{% endcode %}

{% code title="Match either pattern (OR)" overflow="wrap" %}
```bash
grep -E 'error|warning' file.txt
```
{% endcode %}

{% code title="Match both patterns on the same line (AND)" overflow="wrap" %}
```bash
grep 'error' file.txt | grep 'timeout'
```
{% endcode %}

{% code title="Exclude multiple patterns" overflow="wrap" %}
```bash
grep -Ev 'debug|info' file.txt
```
{% endcode %}

{% code title="Read patterns from a file" overflow="wrap" %}
```bash
grep -f patterns.txt file.txt
```
{% endcode %}

{% code title="Display context before and after a match" overflow="wrap" %}
```bash
grep -B 3 'keyword' file.txt
grep -A 3 'keyword' file.txt
grep -C 3 'keyword' file.txt
```
{% endcode %}

{% code title="Filter command output" overflow="wrap" %}
```bash
ps aux | grep -i '[n]ginx'
```
{% endcode %}

{% code title="Remove comments and blank lines" overflow="wrap" %}
```bash
grep -Ev '^[[:space:]]*(#|$)' file.conf
```
{% endcode %}

{% code title="Extract IPv4-like strings (not address validation)" overflow="wrap" %}
```bash
grep -oE '[0-9]{1,3}(\.[0-9]{1,3}){3}' file.txt | sort -u
```
{% endcode %}

</details>

<details open>

<summary>Linux — Fast Recursive Searching (ripgrep)</summary>

`rg` is optional and normally respects ignore files and skips hidden and binary files.

{% code title="Search recursively with line numbers" overflow="wrap" %}
```bash
rg -n 'keyword' .
```
{% endcode %}

{% code title="Search ignoring case" overflow="wrap" %}
```bash
rg -i 'keyword' .
```
{% endcode %}

{% code title="Show matching filenames" overflow="wrap" %}
```bash
rg -l 'keyword' .
```
{% endcode %}

{% code title="Include a specific extension" overflow="wrap" %}
```bash
rg -g '*.conf' 'keyword' .
```
{% endcode %}

{% code title="Exclude a directory" overflow="wrap" %}
```bash
rg -g '!node_modules/**' 'keyword' .
```
{% endcode %}

{% code title="Include hidden and ignored files" overflow="wrap" %}
```bash
rg --hidden --no-ignore 'keyword' .
```
{% endcode %}

</details>

<details open>

<summary>Linux — Output Filtering &#x26; Text Manipulation</summary>

{% code title="Extract the first column" overflow="wrap" %}
```bash
awk '{print $1}' file.txt
```
{% endcode %}

{% code title="Extract fields using a delimiter" overflow="wrap" %}
```bash
cut -d ':' -f 1 file.txt
```
{% endcode %}

{% code title="Filter rows by a numeric field" overflow="wrap" %}
```bash
awk '$2 > 100' file.txt
```
{% endcode %}

{% code title="Replace text in output without editing the file" overflow="wrap" %}
```bash
sed 's/old/new/g' file.txt
```
{% endcode %}

{% code title="Print a range of lines" overflow="wrap" %}
```bash
sed -n '10,20p' file.txt
```
{% endcode %}

{% code title="Sort and remove duplicates" overflow="wrap" %}
```bash
sort -u file.txt
```
{% endcode %}

{% code title="Count and rank repeated lines" overflow="wrap" %}
```bash
sort file.txt | uniq -c | sort -nr
```
{% endcode %}

{% code title="Count lines" overflow="wrap" %}
```bash
wc -l file.txt
```
{% endcode %}

{% code title="Show the first or last ten lines" overflow="wrap" %}
```bash
head -n 10 file.txt
tail -n 10 file.txt
```
{% endcode %}

{% code title="Follow a log file" overflow="wrap" %}
```bash
tail -f app.log
```
{% endcode %}

{% code title="Convert lowercase to uppercase" overflow="wrap" %}
```bash
tr '[:lower:]' '[:upper:]' < file.txt
```
{% endcode %}

{% code title="Handle filenames containing spaces safely" overflow="wrap" %}
```bash
find . -type f -name '*.txt' -print0 | xargs -0 -r wc -l
```
{% endcode %}

</details>

<details open>

<summary>Windows CMD — File Searching</summary>

{% code title="List files recursively with full paths" overflow="wrap" %}
```batch
dir /s /b /a-d
```
{% endcode %}

{% code title="List directories recursively" overflow="wrap" %}
```batch
dir /s /b /ad
```
{% endcode %}

{% code title="Find files by extension" overflow="wrap" %}
```batch
dir /s /b /a-d *.config
```
{% endcode %}

{% code title="List hidden files" overflow="wrap" %}
```batch
dir /s /b /a:h-d
```
{% endcode %}

{% code title="Sort files by size, largest first" overflow="wrap" %}
```batch
dir /a-d /o-s
```
{% endcode %}

{% code title="Sort files by modification time, newest first" overflow="wrap" %}
```batch
dir /a-d /t:w /o-d
```
{% endcode %}

{% code title="Find a filename recursively" overflow="wrap" %}
```batch
where /r C:\Temp example.conf
```
{% endcode %}

{% code title="Locate an executable on PATH" overflow="wrap" %}
```batch
where python.exe
```
{% endcode %}

</details>

<details open>

<summary>Windows CMD — Text Filtering</summary>

`findstr` supports a limited regular-expression syntax, not full PCRE. Use `Select-String` for richer patterns.

{% code title="Search for a literal string" overflow="wrap" %}
```batch
find "keyword" file.txt
```
{% endcode %}

{% code title="Case-insensitive search" overflow="wrap" %}
```batch
find /i "keyword" file.txt
```
{% endcode %}

{% code title="Exclude matching lines" overflow="wrap" %}
```batch
find /v "keyword" file.txt
```
{% endcode %}

{% code title="Count matching lines" overflow="wrap" %}
```batch
find /c "keyword" file.txt
```
{% endcode %}

{% code title="Search with line numbers" overflow="wrap" %}
```batch
findstr /n /l /c:"keyword" file.txt
```
{% endcode %}

{% code title="Search recursively, ignoring case" overflow="wrap" %}
```batch
findstr /s /i /n /l /c:"keyword" *.txt
```
{% endcode %}

{% code title="List matching filenames only" overflow="wrap" %}
```batch
findstr /s /i /m /l /c:"keyword" *.txt
```
{% endcode %}

{% code title="Search an exact phrase" overflow="wrap" %}
```batch
findstr /l /c:"hello world" file.txt
```
{% endcode %}

{% code title="Match either of two literal patterns" overflow="wrap" %}
```batch
findstr /l /c:"error" /c:"warning" file.txt
```
{% endcode %}

{% code title="Exclude matching lines" overflow="wrap" %}
```batch
findstr /v /l /c:"keyword" file.txt
```
{% endcode %}

{% code title="Match line start or end" overflow="wrap" %}
```batch
findstr /r /c:"^keyword" file.txt
findstr /r /c:"keyword$" file.txt
```
{% endcode %}

{% code title="Filter command output" overflow="wrap" %}
```batch
tasklist | findstr /i /c:"notepad"
```
{% endcode %}

</details>

<details open>

<summary>Windows PowerShell — File Searching</summary>

{% code title="List files recursively" overflow="wrap" %}
```powershell
Get-ChildItem -Path . -Recurse -File -ErrorAction SilentlyContinue
```
{% endcode %}

{% code title="List directories recursively" overflow="wrap" %}
```powershell
Get-ChildItem -Path . -Recurse -Directory -ErrorAction SilentlyContinue
```
{% endcode %}

{% code title="Find files by extension" overflow="wrap" %}
```powershell
Get-ChildItem -Path . -Recurse -File -Filter '*.conf'
```
{% endcode %}

{% code title="Include hidden files" overflow="wrap" %}
```powershell
Get-ChildItem -Path . -Force -Recurse -File
```
{% endcode %}

{% code title="Find hidden files only" overflow="wrap" %}
```powershell
Get-ChildItem -Path . -Recurse -Hidden -File
```
{% endcode %}

{% code title="Find recently modified files" overflow="wrap" %}
```powershell
Get-ChildItem -Recurse -File | Where-Object { $_.LastWriteTime -gt (Get-Date).AddDays(-7) }
```
{% endcode %}

{% code title="Find files larger than 100 MiB" overflow="wrap" %}
```powershell
Get-ChildItem -Recurse -File | Where-Object { $_.Length -gt 100MB }
```
{% endcode %}

{% code title="Show the ten largest files" overflow="wrap" %}
```powershell
Get-ChildItem -Recurse -File | Sort-Object Length -Descending | Select-Object -First 10 FullName, Length
```
{% endcode %}

{% code title="Display file owner and ACL" overflow="wrap" %}
```powershell
Get-Acl -Path .\file.txt | Format-List Owner, Access
```
{% endcode %}

{% code title="Output full filenames only" overflow="wrap" %}
```powershell
Get-ChildItem -Recurse -File | Select-Object -ExpandProperty FullName
```
{% endcode %}

</details>

<details open>

<summary>Windows PowerShell — Text Filtering</summary>

PowerShell matching is case-insensitive by default. Prefer filtering objects by properties over parsing formatted console output.

{% code title="Search a literal string" overflow="wrap" %}
```powershell
Select-String -Path .\file.txt -Pattern 'keyword' -SimpleMatch
```
{% endcode %}

{% code title="Search case-sensitively" overflow="wrap" %}
```powershell
Select-String -Path .\file.txt -Pattern 'keyword' -CaseSensitive
```
{% endcode %}

{% code title="Search recursively in text files" overflow="wrap" %}
```powershell
Get-ChildItem -Recurse -File -Filter '*.txt' | Select-String -Pattern 'keyword'
```
{% endcode %}

{% code title="Exclude matching lines" overflow="wrap" %}
```powershell
Get-Content .\file.txt | Where-Object { $_ -notmatch 'keyword' }
```
{% endcode %}

{% code title="Match either pattern" overflow="wrap" %}
```powershell
Select-String -Path .\file.txt -Pattern 'error','warning'
```
{% endcode %}

{% code title="Match both patterns on the same line" overflow="wrap" %}
```powershell
Get-Content .\file.txt | Where-Object { $_ -match 'error' -and $_ -match 'timeout' }
```
{% endcode %}

{% code title="Display context lines" overflow="wrap" %}
```powershell
Select-String -Path .\file.txt -Pattern 'keyword' -Context 3,3
```
{% endcode %}

{% code title="Show filenames with matches" overflow="wrap" %}
```powershell
Get-ChildItem -Recurse -File -Filter '*.txt' | Select-String -Pattern 'keyword' -List | Select-Object -ExpandProperty Path
```
{% endcode %}

{% code title="Extract every regex match" overflow="wrap" %}
```powershell
Select-String -Path .\file.txt -Pattern '\d+' -AllMatches | ForEach-Object { $_.Matches.Value }
```
{% endcode %}

{% code title="Filter objects by property" overflow="wrap" %}
```powershell
Get-Process | Where-Object { $_.ProcessName -like '*note*' }
```
{% endcode %}

{% code title="Sort and deduplicate text" overflow="wrap" %}
```powershell
Get-Content .\file.txt | Sort-Object -Unique
```
{% endcode %}

{% code title="Count lines" overflow="wrap" %}
```powershell
(Get-Content .\file.txt | Measure-Object -Line).Lines
```
{% endcode %}

{% code title="Follow a log file" overflow="wrap" %}
```powershell
Get-Content .\app.log -Tail 10 -Wait
```
{% endcode %}

</details>

## References

* [GNU Grep manual](https://www.gnu.org/software/grep/manual/grep.html)
* [GNU Findutils manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html)
* [ripgrep documentation](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md)
* [Microsoft Findstr](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/findstr)
* [Microsoft Get-ChildItem](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem)
* [Microsoft Select-String](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/select-string)
