---
title: "Subdomain Enumeration Cheat Sheet: Passive and Active Recon"
description: >-
  Subdomain enumeration commands for passive sources, certificate logs, DNS brute force, permutations, live-host validation and takeover checks.
icon: server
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

# Subdomain Enumeration

## Subdomain Enumeration — Cheat Sheet

{% hint style="info" %}
**What is Subdomain Enumeration?**

Subdomain enumeration collects hostnames beneath a domain and verifies their current DNS behavior. Passive results can be stale, certificates may contain wildcards, and one hostname can resolve differently across internal and public DNS.
{% endhint %}

<details open>

<summary>Passive Sources &amp; CT Logs</summary>

{% code title="Fast, no API key, often the single best passive source" overflow="wrap" %}
```bash
curl -s "https://crt.sh/?q=%25.example.com&output=json" | jq -r '.[].name_value' | sed 's/\*\.//g' | sort -u
```
{% endcode %}

{% code title="Add API keys in ~/.config/subfinder/provider-config.yaml for more results" overflow="wrap" %}
```bash
subfinder -d example.com -all -recursive -o subfinder.txt
```
{% endcode %}

{% code title="Use -config for API keys; -passive avoids active DNS resolution" overflow="wrap" %}
```bash
amass enum -passive -d example.com -o amass.txt
```
{% endcode %}

{% code title="Lightweight; good to chain into a larger pipeline" overflow="wrap" %}
```text
assetfinder --subs-only example.com | sort -u > assetfinder.txt
```
{% endcode %}

{% code title="Surfaces historical/forgotten subdomains absent from current DNS" overflow="wrap" %}
```bash
echo example.com | gau --subs | unfurl -u domains | sort -u
```
{% endcode %}

{% code title="Alternative CT source when crt.sh is rate-limited or down" overflow="wrap" %}
```bash
curl -s "https://api.certspotter.com/v1/issuances?domain=example.com&include_subdomains=true&expand=dns_names" | jq -r '.[].dns_names[]' | sort -u
```
{% endcode %}

</details>

<details open>

<summary>Active DNS Brute Force</summary>

{% code title="Use SecLists DNS wordlists (e.g. subdomains-top1million-110000.txt)" overflow="wrap" %}
```bash
ffuf -w /path/to/subdomains.txt -u https://FUZZ.example.com -mc 200,301,302,403 -of csv -o ffuf.csv
```
{% endcode %}

{% code title="Add -i to show resolved IPs; -t tunes thread count" overflow="wrap" %}
```bash
gobuster dns -d example.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -t 50 -o gobuster.txt
```
{% endcode %}

{% code title="Pair with a fresh public resolvers list to avoid false positives" overflow="wrap" %}
```bash
dnsx -d example.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-110000.txt -r resolvers.txt -o dnsx-brute.txt
```
{% endcode %}

{% code title="all.txt = best-dns-wordlist; trusted resolvers cut wildcard/poisoned results" overflow="wrap" %}
```bash
puredns bruteforce all.txt example.com -r resolvers.txt --resolvers-trusted trusted.txt -w puredns-brute.txt
```
{% endcode %}

{% code title="shuffledns -mode resolve also validates an existing candidate list" overflow="wrap" %}
```text
shuffledns -d example.com -w wordlist.txt -r resolvers.txt -mode bruteforce -o shuffledns.txt
```
{% endcode %}

{% code title="Essential validation step; -wd flag enables wildcard detection" overflow="wrap" %}
```bash
dnsx -l candidates.txt -r resolvers.txt -a -resp -o resolved.txt
```
{% endcode %}

</details>

<details open>

<summary>Permutations &amp; Alterations</summary>

{% code title="Effective for guessing env/region variants like api-dev, staging-api" overflow="wrap" %}
```text
altdns -i known-subs.txt -o permutations.txt -w words.txt -r -s altdns-resolved.txt
```
{% endcode %}

{% code title="Feed the output into dnsx/puredns to resolve generated candidates" overflow="wrap" %}
```text
gotator -sub known-subs.txt -perm words.txt -depth 1 -numbers 5 -mindup -adv -md | sort -u > gotator.txt
```
{% endcode %}

{% code title="Permutation passes find siblings of already-discovered hosts" overflow="wrap" %}
```bash
echo example.com | dnsgen known-subs.txt | puredns resolve -r resolvers.txt -w dnsgen-resolved.txt
```
{% endcode %}

{% code title="Always validate permutations; raw lists are mostly non-existent" overflow="wrap" %}
```bash
puredns resolve permutations.txt -r resolvers.txt --resolvers-trusted trusted.txt -w perm-valid.txt
```
{% endcode %}

</details>

<details open>

<summary>Resolving &amp; Probing Live Hosts</summary>

{% code title="Turns a raw subdomain list into actionable live web targets" overflow="wrap" %}
```bash
cat all-subs.txt | httpx -silent -title -status-code -tech-detect -o httpx-live.txt
```
{% endcode %}

{% code title="JSON output is easy to filter with jq for triage" overflow="wrap" %}
```bash
httpx -l resolved.txt -sc -cl -location -ip -cdn -json -o httpx.json
```
{% endcode %}

{% code title="Chain into httpx (naabu ... | httpx) to probe discovered ports" overflow="wrap" %}
```text
naabu -list resolved.txt -top-ports 1000 -o naabu-ports.txt
```
{% endcode %}

{% code title="CNAME mapping is the first step toward takeover detection" overflow="wrap" %}
```bash
dnsx -l resolved.txt -cname -resp-only | sort -u > cnames.txt
```
{% endcode %}

{% code title="ProjectDiscovery pipeline pattern for quick recon" overflow="wrap" %}
```bash
subfinder -d example.com -all -silent | dnsx -silent | httpx -silent -title -status-code
```
{% endcode %}

</details>

<details open>

<summary>Subdomain Takeover Checks</summary>

{% code title="Detects takeovers on S3, GitHub Pages, Heroku, Azure, etc." overflow="wrap" %}
```text
subzy run --targets resolved.txt --hide_fails --verify_ssl
```
{% endcode %}

{% code title="Templates updated frequently; run nuclei -update-templates first" overflow="wrap" %}
```text
nuclei -l httpx-live.txt -t http/takeovers/ -o takeovers.txt
```
{% endcode %}

{% code title="Manually verify any hit before claiming the resource" overflow="wrap" %}
```text
subjack -w resolved.txt -t 100 -timeout 30 -ssl -c fingerprints.json -v -o subjack.txt
```
{% endcode %}

{% code title="Cross-reference with the canirobotakeover/EdOverflow takeover guides" overflow="wrap" %}
```bash
for s in $(cat cnames.txt); do dig +short CNAME $s; done | grep -E 'amazonaws|github\.io|herokuapp|azurewebsites|fastly'
```
{% endcode %}

</details>
