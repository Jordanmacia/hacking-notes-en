---
title: "Secrets in Code Cheat Sheet: Git History and API Key Discovery"
description: >-
  Secret discovery patterns and commands for source files, configuration, Git history, cloud keys and entropy checks with gitleaks and TruffleHog.
icon: key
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

# Secrets in Code

## Secrets in Code — Cheat Sheet

{% hint style="info" %}
**What are Secrets in Code?**

Secrets in code are credentials stored in source files, configuration or commit history. Finding them requires examining both present files and earlier revisions; a pattern match is only a candidate until its purpose and validity are established.
{% endhint %}

Pattern matches identify candidates, not confirmed credentials. The first searches return filenames; scanner reports redact matched values so findings can be triaged by location.

<details open>

<summary>Cloud &amp; Service Key Signatures</summary>

{% code title="AWS — high signal, almost never a false positive" overflow="wrap" %}
```text
AKIA[0-9A-Z]{16}
```
{% endcode %}

{% code title="AWS — confirm by pairing with the AKIA ID" overflow="wrap" %}
```text
(?i)aws_secret_access_key\s*[=:]\s*["']?([A-Za-z0-9/+=]{40})
```
{% endcode %}

{% code title="GitHub — prefixes added in 2021, easy to grep" overflow="wrap" %}
```text
ghp_[0-9A-Za-z]{36}
```
{% endcode %}

{% code title="Stripe — sk_live_ is critical severity" overflow="wrap" %}
```text
(sk|rk)_(live|test)_[0-9a-zA-Z]{24,99}
```
{% endcode %}

{% code title="Google/GCP — check key restrictions before triaging" overflow="wrap" %}
```text
AIza[0-9A-Za-z\-_]{35}
```
{% endcode %}

{% code title="Slack — bot tokens grant broad workspace access" overflow="wrap" %}
```text
xox[baprs]-[0-9A-Za-z-]{10,72}
```
{% endcode %}

{% code title="JWT — decode header+payload to assess impact" overflow="wrap" %}
```text
eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}
```
{% endcode %}

{% code title="Crypto material — always critical, never client-safe" overflow="wrap" %}
```text
-----BEGIN (RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----
```
{% endcode %}

</details>

<details open>

<summary>Generic &amp; High-Entropy Regexes</summary>

{% code title="Anchor on the variable name to cut false positives" overflow="wrap" %}
```text
(?i)(api[_-]?key|secret|token|passwd|password|pwd|auth)\s*[=:]\s*["']([^"'\s]{8,})["']
```
{% endcode %}

{% code title="Check fixtures, docs, and exported HTTP captures" overflow="wrap" %}
```text
(?i)(?:bearer)\s+[a-z0-9._\-]{20,}
```
{% endcode %}

{% code title="Connection strings = credentials + host in one line" overflow="wrap" %}
```text
(?i)(postgres|postgresql|mysql|mongodb(\+srv)?|redis|amqp)://[^:@\s]+:[^@\s]+@[^/\s]+
```
{% endcode %}

{% code title="Scan build scripts and Dockerfiles, not just app code" overflow="wrap" %}
```text
(?i)-p\s*['\"]?[^\s'\"]{6,}|--password[= ]['\"]?[^\s'\"]{6,}
```
{% endcode %}

{% code title="Decode before reporting — most are not secrets" overflow="wrap" %}
```text
[A-Za-z0-9+/]{40,}={0,2}
```
{% endcode %}

{% code title="Webhook URLs are credentials, treat as secrets" overflow="wrap" %}
```text
(?i)(slack|discord|telegram)\.com/(api/webhooks|services)/[A-Za-z0-9_/-]+
```
{% endcode %}

{% code title="Per-provider prefixes beat generic detection" overflow="wrap" %}
```text
(?i)(twilio|sendgrid|mailgun|datadog|npm|figma|heroku|do)[_-]?(api[_-]?)?(key|token|secret)
```
{% endcode %}

</details>

<details open>

<summary>Shannon Entropy</summary>

{% code title="Higher entropy ≈ more random ≈ more likely a key" overflow="wrap" %}
```text
H = -Σ p(x) · log2 p(x)   (bits/char)
```
{% endcode %}

{% code title="Different charsets need different thresholds" overflow="wrap" %}
```bash
base64 threshold ≈ 4.5 bits/char  ·  hex ≈ 3.0 bits/char
```
{% endcode %}

{% code title="Quick manual entropy check on a suspect string" overflow="wrap" %}
```bash
python3 -c "import math,sys;s=sys.argv[1];print(round(-sum((s.count(c)/len(s))*math.log2(s.count(c)/len(s)) for c in set(s)),2))" "AKIAIOSFODNN7EXAMPLE"
```
{% endcode %}

{% code title="v3 prefers verified detectors; entropy is secondary" overflow="wrap" %}
```bash
trufflehog filesystem . --no-verification --results=verified,unknown
```
{% endcode %}

{% code title="Entropy is a filter, not a verdict" overflow="wrap" %}
```text
Why entropy alone fails: minified JS, UUIDs, hashes, git SHAs, and base64 assets all score high.
```
{% endcode %}

{% code title="AND the two signals together for precision" overflow="wrap" %}
```text
Combine entropy + keyword proximity: a high-entropy value within ~20 chars of 'key/token/secret' is a strong hit.
```
{% endcode %}

</details>

<details open>

<summary>gitleaks</summary>

{% code title="Scans all commits, not just the working tree" overflow="wrap" %}
```bash
gitleaks detect --source . --redact -v
```
{% endcode %}

{% code title="--log-opts forwards any git log filter" overflow="wrap" %}
```bash
gitleaks detect --source . --log-opts="--all --since=2024-01-01"
```
{% endcode %}

{% code title="No-git mode for filesystem / non-repo scanning" overflow="wrap" %}
```bash
gitleaks dir . --report-format json --report-path leaks.json
```
{% endcode %}

{% code title="Baseline suppresses known/accepted findings" overflow="wrap" %}
```bash
gitleaks git --log-opts="-p" --baseline-path baseline.json
```
{% endcode %}

{% code title="Run as a pre-commit hook to prevent leaks" overflow="wrap" %}
```bash
gitleaks protect --staged -v
```
{% endcode %}

{% code title="Tune rules and allowlist false positives in TOML" overflow="wrap" %}
```text
# .gitleaks.toml  →  [[rules]] id, regex, keywords + [allowlist] paths/regexes
```
{% endcode %}

</details>

<details open>

<summary>trufflehog &amp; noseyparker</summary>

{% code title="Verification = the key actually works right now" overflow="wrap" %}
```bash
trufflehog git https://github.com/org/repo --only-verified
```
{% endcode %}

{% code title="Org-wide sweep — needs a GITHUB_TOKEN env var" overflow="wrap" %}
```bash
trufflehog github --org=acme --only-verified --include-members
```
{% endcode %}

{% code title="NDJSON output integrates cleanly with jq/CI" overflow="wrap" %}
```bash
trufflehog filesystem /path/to/code --json | jq '.SourceMetadata'
```
{% endcode %}

{% code title="Container images leak more than you&#x27;d expect" overflow="wrap" %}
```bash
trufflehog docker --image=org/app:latest --only-verified
```
{% endcode %}

{% code title="Fastest option for very large repos / bulk history" overflow="wrap" %}
```text
noseyparker scan --git-history full ./repo && noseyparker report
```
{% endcode %}

{% code title="Custom rules + bulk directory scanning" overflow="wrap" %}
```text
noseyparker scan --enumerator git-history=full --rules-path custom.yaml ./targets
```
{% endcode %}

</details>

<details open>

<summary>Mining Git History</summary>

{% code title="git pickaxe — searches added/removed lines" overflow="wrap" %}
```bash
git log -p -S 'AKIA' --all
```
{% endcode %}

{% code title="Deleted ≠ gone — history retains the blob" overflow="wrap" %}
```bash
git log --all --full-history -- '*.env' '*.pem' '*id_rsa*'
```
{% endcode %}

{% code title="Read a secret straight out of an old commit" overflow="wrap" %}
```bash
git show <commit>:path/to/.env
```
{% endcode %}

{% code title="Exhaustive history grep when scanners miss it" overflow="wrap" %}
```bash
git rev-list --all | xargs -I{} git grep -I -i -e 'password' -e 'secret' {} 2>/dev/null
```
{% endcode %}

{% code title="Unreachable objects survive history rewrites" overflow="wrap" %}
```bash
git fsck --lost-found && git cat-file -p <sha>
```
{% endcode %}

{% code title="Rotate the key — a deleted commit doesn&#x27;t revoke it" overflow="wrap" %}
```text
Remediation: rotate the secret FIRST, then rewrite history (git-filter-repo / BFG).
```
{% endcode %}

</details>

<details open>

<summary>Where Secrets Actually Leak</summary>

{% code title="Check history even if it&#x27;s gitignored now" overflow="wrap" %}
```text
.env  .env.local  .env.production  .envrc
```
{% endcode %}

{% code title="Client bundles are public — scan them post-build" overflow="wrap" %}
```text
Frontend bundles: main.*.js, chunk-*.js, source maps (.map)
```
{% endcode %}

{% code title="Scan pipeline files AND their build logs" overflow="wrap" %}
```text
CI/CD: .github/workflows/*.yml, .gitlab-ci.yml, Jenkinsfile, circle config
```
{% endcode %}

{% code title="Multi-stage builds don&#x27;t always strip earlier layers" overflow="wrap" %}
```text
Containers: Dockerfile (ARG/ENV), docker-compose.yml, image layers
```
{% endcode %}

{% code title="tfstate and k8s Secrets = plaintext/base64, not encrypted" overflow="wrap" %}
```text
Configs & infra: settings.py, application.properties, *.tfstate, *.tfvars, k8s manifests
```
{% endcode %}

{% code title="Mobile apps ship secrets to the device" overflow="wrap" %}
```text
Mobile: APK/IPA — strings, res/values/strings.xml, BuildConfig, decompiled smali
```
{% endcode %}

{% code title="Captured HTTP traffic carries live auth headers" overflow="wrap" %}
```text
Logs, notebooks & exports: *.log, *.ipynb outputs, *.har, Postman/Insomnia collections
```
{% endcode %}

{% code title="The whole org surface leaks, not just the default branch" overflow="wrap" %}
```text
GitHub side-channels: gists, issues/PR comments, wiki, Actions logs, commit messages
```
{% endcode %}

</details>
