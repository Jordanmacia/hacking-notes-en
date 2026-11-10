---
title: "Content Discovery Cheat Sheet: Directories, Files and Vhosts"
description: >-
  Web content discovery commands for directories, files, virtual hosts, backups and recursive crawling with ffuf, feroxbuster and response filters.
icon: folder-magnifying-glass
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Content Discovery

## Content Discovery — Cheat Sheet

{% hint style="info" %}
**What is Content Discovery?**

Content discovery locates reachable application resources that ordinary navigation may omit. A URL hit becomes useful evidence only after distinguishing the resource from wildcard responses, redirects, and authentication templates.
{% endhint %}

<details open>

<summary>Wordlist Selection</summary>

{% code title="SecLists is the de-facto wordlist collection; clone from danielmiessler/SecLists if not in /usr/share" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/common.txt
```
{% endcode %}

{% code title="raft-medium-* is the sweet spot for time-boxed engagements" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/raft-large-directories.txt
```
{% endcode %}

{% code title="directory-list-2.3-big.txt (~1.2M) only when you have time and rate budget" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/directory-list-2.3-medium.txt
```
{% endcode %}

{% code title="When you find /api/v1/, fuzz the next segment with these lists" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/api/api-endpoints.txt
```
{% endcode %}

{% code title="Wappalyzer or whatweb first; a Java stack needs different paths than PHP" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/<tech>.txt (tomcat.txt, jboss.txt, IIS.txt, nginx.txt)
```
{% endcode %}

{% code title="Download from wordlists.assetnote.io; far better hit rate on SaaS/cloud apps" overflow="wrap" %}
```text
assetnote/wordlists — automated.json / httparchive_directories
```
{% endcode %}

{% code title="Combine with the company name, product names, and dev usernames you&#x27;ve OSINTed" overflow="wrap" %}
```text
cewl -d 2 -m 5 -w custom.txt https://target.com
```
{% endcode %}

{% code title="Great as a first probe before committing to a full brute-force" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/quickhits.txt
```
{% endcode %}

</details>

<details open>

<summary>ffuf Core Patterns</summary>

{% code title="-ac removes most false positives without manually tuning -fs/-fw" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w raft-large-directories.txt -ac
```
{% endcode %}

{% code title="Choose extensions to match the stack; .bak/.old/.zip catch backups" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w wordlist.txt -e .php,.bak,.zip,.old,.txt,.json
```
{% endcode %}

{% code title="403 often means the path is real but ACL-blocked — note it for bypass attempts" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w wordlist.txt -mc 200,204,301,302,307,401,403,405 -fc 404
```
{% endcode %}

{% code title="Run once unfiltered, read the dominant size/word count, then filter it" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w wordlist.txt -fs 1234 -fw 56 -fl 7 -fr 'Not Found'
```
{% endcode %}

{% code title="Drop -t to 5-10 and add -p on fragile or production targets" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w list.txt -t 40 -rate 50 -p 0.1-0.5 -timeout 10
```
{% endcode %}

{% code title="Logged-in surface is usually much larger than anonymous" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w list.txt -H 'Cookie: session=...' -b 'auth=...' -x http://127.0.0.1:8080
```
{% endcode %}

{% code title="Use json or csv output to feed results into the next phase or a report" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w list.txt -o out.json -of json -or -s
```
{% endcode %}

{% code title="clusterbomb = every host x every path; pitchfork = line-aligned pairs" overflow="wrap" %}
```bash
ffuf -w hosts.txt:HOST -w paths.txt:PATH -u https://HOST/PATH -mode clusterbomb
```
{% endcode %}

</details>

<details open>

<summary>feroxbuster &amp; Recursion</summary>

{% code title="Rust-based, fast, multi-threaded; ideal when you want depth without scripting" overflow="wrap" %}
```bash
feroxbuster -u https://target.com -w raft-medium-directories.txt
```
{% endcode %}

{% code title="Unbounded recursion can explode — always cap depth on large sites" overflow="wrap" %}
```bash
feroxbuster -u https://target.com -w list.txt -d 3 --thorough
```
{% endcode %}

{% code title="feroxbuster also auto-extracts links/paths from response bodies with --extract-links" overflow="wrap" %}
```bash
feroxbuster -u https://target.com -w list.txt -x php,html,bak,zip,js,json
```
{% endcode %}

{% code title="Use --smart or --auto-tune to dynamically adapt filtering and rate during the scan" overflow="wrap" %}
```bash
feroxbuster -u https://target.com -w list.txt -C 404,400 -s 200,301,403 --filter-size 0
```
{% endcode %}

{% code title="feroxbuster handles recursion more gracefully; use ffuf recursion for tighter control" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w list.txt -recursion -recursion-depth 2 -recursion-strategy greedy
```
{% endcode %}

{% code title="ffuf equivalent: ffuf ... -o out.json then resume manually; ffuf has no native resume" overflow="wrap" %}
```bash
feroxbuster --resume-from ferox.state
```
{% endcode %}

{% code title="Always exclude logout/delete endpoints in authenticated scans" overflow="wrap" %}
```bash
feroxbuster -u https://target.com -w list.txt --dont-scan '/logout,/exit,/static'
```
{% endcode %}

</details>

<details open>

<summary>Extensions &amp; File Hunting</summary>

{% code title="Server header, error pages, and cookie names (PHPSESSID, JSESSIONID, ASP.NET_SessionId) fingerprint the stack" overflow="wrap" %}
```text
-e .php,.php3,.php5,.phtml,.inc / -x asp,aspx,ashx,asmx / .jsp,.jspx,.do,.action
```
{% endcode %}

{% code title="Use /usr/share/seclists/Discovery/Web-Content/web-extensions.txt" overflow="wrap" %}
```bash
ffuf -u https://target.com/index.FUZZ -w extensions.txt
```
{% endcode %}

{% code title="robots.txt and sitemap.xml are free disclosure — always pull them manually first" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/raft-large-files.txt + .json/.xml/.yaml
```
{% endcode %}

{% code title="Append .map to discovered .js files; use a sourcemap unpacker to rebuild the tree" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w list.txt -e .map
```
{% endcode %}

{% code title="Framework debug pages (Laravel /telescope, Symfony _profiler) leak environment and queries" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/LogFiles-sortbymostpopular.fuzz.txt
```
{% endcode %}

{% code title="Parse a leaked .DS_Store with ds_store_exp to enumerate filenames without brute force" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w list.txt -e .DS_Store,.htaccess,.htpasswd,.git-credentials
```
{% endcode %}

</details>

<details open>

<summary>Backup, Temp &amp; Source Leaks</summary>

{% code title="Vim swap files (.filename.swp) recover unsaved source via vim -r" overflow="wrap" %}
```bash
ffuf -u https://target.com/index.php.FUZZ -w '.bak,.old,.orig,.save,.swp,.tmp,~,.1' (as wordlist)
```
{% endcode %}

{% code title="Try the domain name as the archive name: target.zip, target.com.tar.gz, www.zip" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w files.txt -e .zip,.tar,.tar.gz,.tgz,.gz,.7z,.rar,.bak,.sql
```
{% endcode %}

{% code title="Also try date-stamped names: backup-2024.sql, db_2024-01.sql.gz" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/Web-Content/BackupFiles.fuzz.txt
```
{% endcode %}

{% code title="Check /.git/config, /.git/HEAD; GitTools/Dumper or git-dumper rebuilds the working tree" overflow="wrap" %}
```bash
git clone via exposed /.git/  →  git-dumper https://target.com/.git/ ./loot
```
{% endcode %}

{% code title=".env exposure is one of the highest-impact content-discovery findings" overflow="wrap" %}
```bash
curl -s https://target.com/.svn/wc.db   |   curl -s https://target.com/.env
```
{% endcode %}

{% code title="web.config can disclose connection strings and machine keys (.NET deserialization)" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w files.txt -e .config,.conf,.ini,.yml,.yaml,.properties,.xml
```
{% endcode %}

{% code title="Reading source reveals hardcoded creds, hidden params, and the real auth logic" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w files.txt -e .phps,.php~,.inc,.bak.php
```
{% endcode %}

</details>

<details open>

<summary>Virtual Host Enumeration</summary>

{% code title="Finds internal/staging vhosts that have no public DNS record" overflow="wrap" %}
```bash
ffuf -u http://TARGET_IP/ -H 'Host: FUZZ.target.com' -w subdomains.txt -ac
```
{% endcode %}

{% code title="Note the baseline page size first, then filter exactly that value" overflow="wrap" %}
```bash
ffuf -u http://TARGET_IP/ -H 'Host: FUZZ.target.com' -w subs.txt -fs 4242
```
{% endcode %}

{% code title="Without --append-domain (newer versions) you must supply full FQDNs in the wordlist" overflow="wrap" %}
```bash
gobuster vhost -u http://TARGET_IP -w subs.txt --append-domain
```
{% endcode %}

{% code title="-mc all then filter the common content signature isolates the real vhosts" overflow="wrap" %}
```bash
feroxbuster -u http://TARGET_IP -H 'Host: FUZZ.target.com' -w subs.txt   (or)   ffuf ... -mc all -fw N
```
{% endcode %}

{% code title="namelist.txt and bitquark-subdomains lists complement it" overflow="wrap" %}
```text
/usr/share/seclists/Discovery/DNS/subdomains-top1million-110000.txt
```
{% endcode %}

{% code title="Generate permutations with a tool like gotator/dnsgen, then feed the list to ffuf" overflow="wrap" %}
```bash
ffuf -u http://TARGET_IP/ -H 'Host: FUZZ-dev.target.com' -w subs.txt   (prefix/suffix mutations)
```
{% endcode %}

{% code title="Cross-reference vhost hits against subdomain enumeration results to spot the gap" overflow="wrap" %}
```text
Compare DNS-resolvable subdomains vs IP-only vhosts
```
{% endcode %}

</details>

<details open>

<summary>Workflow, Filtering &amp; Evasion</summary>

{% code title="waybackurls target.com | gau target.com | sort -u feeds historical URLs into ffuf as a wordlist" overflow="wrap" %}
```text
Recon order: robots.txt + sitemap.xml + JS files → passive (waybackurls, gau) → active brute
```
{% endcode %}

{% code title="ffuf -ac and feroxbuster --auto-tune automate this, but verify manually on weird targets" overflow="wrap" %}
```text
Establish the soft-404 baseline: request /thisdoesnotexist-$(date) and read its status/size/words
```
{% endcode %}

{% code title="Start shallow, review hits, then deepen recursion only into promising branches" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w list.txt -ic -mc 200,403 -recursion -recursion-depth 1
```
{% endcode %}

{% code title="Rotate UA and source IP (proxychains/VPN) if the WAF starts returning 429/captcha" overflow="wrap" %}
```bash
ffuf -u https://target.com/FUZZ -w list.txt -p 0.5-1.5 -t 5 -H 'User-Agent: Mozilla/5.0 ...' -timeout 15
```
{% endcode %}

{% code title="Tools like byp4xx/nomore403 automate the common 403/401 bypass permutations" overflow="wrap" %}
```text
403 bypass: try /admin/ vs /admin vs /admin/. , X-Original-URL/X-Rewrite-URL headers, case/encoding tricks
```
{% endcode %}

{% code title="Useful for value fuzzing where you know what a hit looks like" overflow="wrap" %}
```text
Match instead of filter on huge wordlists: -mr 'admin|password|api_key' / -ms 1500-9999
```
{% endcode %}

{% code title="The highest-value files live one directory or one extension past the initial hit" overflow="wrap" %}
```text
Always re-run finds with extensions and one recursion level deeper before moving on
```
{% endcode %}

</details>
