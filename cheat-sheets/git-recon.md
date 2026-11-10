---
title: "Git Recon Cheat Sheet: Exposed Repositories and Secret Discovery"
description: >-
  Git reconnaissance commands for exposed repositories, source recovery, commit history, deleted files, code searches and automated secret detection.
icon: magnifying-glass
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

# Git Recon

## Git Recon — Cheat Sheet

{% hint style="info" %}
**What is Git Recon?**

Git reconnaissance examines repository files and history for information omitted from the current tree. Deleted or replaced content can remain in commits, tags, and objects; inspect an isolated repository copy when reviewing unfamiliar code.
{% endhint %}

<details open>

<summary>Detecting an Exposed .git</summary>

{% code title="Inspect the body, not just the status — soft 404s return 200" overflow="wrap" %}
```bash
curl -s -o /dev/null -w "%{http_code}" https://example.com/.git/HEAD
```
{% endcode %}

{% code title="Reveals where the real source lives" overflow="wrap" %}
```bash
curl -s https://example.com/.git/config
```
{% endcode %}

{% code title="Goldmine of object hashes + author PII" overflow="wrap" %}
```bash
curl -s https://example.com/.git/logs/HEAD
```
{% endcode %}

{% code title="Directory listing enabled = trivial dump" overflow="wrap" %}
```bash
curl -s https://example.com/.git/ | grep -i 'index of'
```
{% endcode %}

{% code title="Mass-detection across scope" overflow="wrap" %}
```text
nuclei -u https://example.com -t http/exposures/configs/git-config.yaml
```
{% endcode %}

{% code title="Pair with subdomain enumeration output" overflow="wrap" %}
```bash
for h in $(cat hosts.txt); do echo -n "$h "; curl -sk -o /dev/null -w "%{http_code}\n" "https://$h/.git/HEAD"; done
```
{% endcode %}

{% code title="Don&#x27;t forget non-git VCS metadata" overflow="wrap" %}
```bash
curl -s https://example.com/.svn/wc.db -o wc.db && sqlite3 wc.db 'select local_relpath from NODES;'
```
{% endcode %}

</details>

<details open>

<summary>Dumping &amp; Reconstructing the Repo</summary>

{% code title="pip install git-dumper" overflow="wrap" %}
```text
git-dumper https://example.com/.git/ ./loot
```
{% endcode %}

{% code title="Throttle to avoid tripping WAF/rate limits" overflow="wrap" %}
```text
git-dumper --threads 12 --retry 3 https://example.com/.git/ ./loot
```
{% endcode %}

{% code title="Classic fallback dumper" overflow="wrap" %}
```text
GitTools/Dumper/gitdumper.sh https://example.com/.git/ ./loot
```
{% endcode %}

{% code title="Recovers history when checkout fails" overflow="wrap" %}
```text
GitTools/Extractor/extractor.sh ./loot ./extracted
```
{% endcode %}

{% code title="Materialize source from rebuilt .git" overflow="wrap" %}
```text
cd loot && git checkout -- . && git status
```
{% endcode %}

{% code title="Unreferenced objects = deleted secrets" overflow="wrap" %}
```bash
git fsck --full --unreachable --dangling
```
{% endcode %}

{% code title="Read objects directly when checkout is broken" overflow="wrap" %}
```bash
git cat-file -p <blob-sha>
```
{% endcode %}

{% code title="Index-driven recovery without listing" overflow="wrap" %}
```bash
curl -s https://example.com/.git/index | git ls-files --stage --debug || python3 -c "import dulwich"
```
{% endcode %}

</details>

<details open>

<summary>Mining Commit History for Secrets</summary>

{% code title="HEAD is clean ≠ history is clean" overflow="wrap" %}
```bash
git log --all --full-history -p | grep -iE 'password|secret|api[_-]?key|token|aws_'
```
{% endcode %}

{% code title="Locate the add/remove commit precisely" overflow="wrap" %}
```bash
git log -p -S 'AKIA' --all
```
{% endcode %}

{% code title="Deleted sensitive files are still in objects" overflow="wrap" %}
```bash
git log --all --diff-filter=D --name-only | grep -iE '\.env|\.pem|id_rsa|credentials|config\.(json|yml)'
```
{% endcode %}

{% code title="Time-travel to the file&#x27;s leaked state" overflow="wrap" %}
```bash
git show <sha>:path/to/.env
```
{% endcode %}

{% code title="Full object-to-path inventory" overflow="wrap" %}
```bash
git rev-list --objects --all | grep -iE '\.env|\.pem|\.pfx|\.kdbx|backup'
```
{% endcode %}

{% code title="Rewrites frequently leave the original behind" overflow="wrap" %}
```bash
git for-each-ref --format='%(refname)' | grep -E 'stash|original|backup' ; git stash list
```
{% endcode %}

{% code title="History doubles as a people-and-email dump" overflow="wrap" %}
```bash
git log --all --source --remotes --pretty=format:'%h %an <%ae> %s'
```
{% endcode %}

</details>

<details open>

<summary>GitHub / GitLab Code Dorking</summary>

{% code title="Scope to org:/repo: you&#x27;re permitted to test" overflow="wrap" %}
```text
org:exampleorg AWS_SECRET_ACCESS_KEY
```
{% endcode %}

{% code title="Target credential-bearing filenames" overflow="wrap" %}
```text
org:exampleorg filename:.env DB_PASSWORD
```
{% endcode %}

{% code title="CI/CD and config files are secret-heavy" overflow="wrap" %}
```text
org:exampleorg path:**/*.yml "password:" OR "client_secret:"
```
{% endcode %}

{% code title="Catch leaks in personal repos, not just the org" overflow="wrap" %}
```text
"@example.com" "-----BEGIN OPENSSH PRIVATE KEY-----"
```
{% endcode %}

{% code title="Batch the manual dorks via API" overflow="wrap" %}
```text
github-dorks -d example.com  (or trufflehog / gitrob across org repos)
```
{% endcode %}

{% code title="High-signal token prefixes" overflow="wrap" %}
```text
https://github.com/search?q=org%3Aexampleorg+xoxb-&type=code
```
{% endcode %}

{% code title="Gists/pastes escape repo scanning" overflow="wrap" %}
```text
site:gist.github.com "example.com" password
```
{% endcode %}

</details>

<details open>

<summary>Automated Secret Scanning — gitleaks &amp; TruffleHog</summary>

{% code title="Scans all of history by default" overflow="wrap" %}
```bash
gitleaks detect --source ./loot --report-format json --report-path gitleaks.json
```
{% endcode %}

{% code title="Cover all branches + verbose triage" overflow="wrap" %}
```bash
gitleaks detect --source . --log-opts="--all --full-history" -v
```
{% endcode %}

{% code title="Verification = active keys, not dead strings" overflow="wrap" %}
```bash
trufflehog git file://./loot --only-verified
```
{% endcode %}

{% code title="Org-wide scan, no local clone needed" overflow="wrap" %}
```bash
trufflehog github --org=exampleorg --only-verified --json
```
{% endcode %}

{% code title="Bound the scan for large repos" overflow="wrap" %}
```bash
trufflehog git file://. --since-commit HEAD~50 --branch main
```
{% endcode %}

{% code title="Scan loose files, not a repo" overflow="wrap" %}
```bash
gitleaks detect --source . --no-git
```
{% endcode %}

{% code title="Dedup-focused alternative scanner" overflow="wrap" %}
```text
noseyparker scan ./loot && noseyparker report
```
{% endcode %}

{% code title="Mirrors common pre-commit defenses" overflow="wrap" %}
```bash
git secrets --scan-history
```
{% endcode %}

</details>

<details open>

<summary>Validating &amp; Weaponizing Found Secrets</summary>

{% code title="Set the key in ~/.aws/credentials as [loot]" overflow="wrap" %}
```bash
aws sts get-caller-identity --profile loot
```
{% endcode %}

{% code title="Response header reveals token scopes" overflow="wrap" %}
```bash
curl -s https://api.github.com/user -H "Authorization: Bearer ghp_xxxx"
```
{% endcode %}

{% code title="Maps the token to a workspace" overflow="wrap" %}
```bash
curl -s https://slack.com/api/auth.test -d token=xoxb-xxxx
```
{% endcode %}

{% code title="sk_live_ = production payments access" overflow="wrap" %}
```bash
curl -s https://api.stripe.com/v1/account -u sk_live_xxxx:
```
{% endcode %}

{% code title="Offload validation to TruffleHog detectors" overflow="wrap" %}
```bash
trufflehog --help | grep -A2 detectors  # 800+ verifiers built in
```
{% endcode %}

{% code title="Leaked secrets feed credential reuse" overflow="wrap" %}
```bash
jq -r '.foundSecrets[].secret' gitleaks.json | sort -u > secrets.txt
```
{% endcode %}

{% code title="Rotation, not deletion — the blob survives" overflow="wrap" %}
```text
Document: commit SHA, file path, key prefix, scopes, validation timestamp
```
{% endcode %}

</details>
