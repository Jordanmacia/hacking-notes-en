---
title: "Parameter Discovery Cheat Sheet: Arjun, Param Miner and ffuf"
description: >-
  Hidden parameter discovery with Arjun, Param Miner, ffuf and x8, covering query fields, request bodies, wordlists and mass assignment checks.
icon: sliders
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

# Parameter Discovery

## Parameter Discovery — Cheat Sheet

{% hint style="info" %}
**What is Parameter Discovery?**

Parameter discovery identifies input names an endpoint accepts beyond its visible forms or documentation. A changed response suggests a candidate parameter, but confirmation requires repeated baseline comparisons and a concrete behavior change.
{% endhint %}

<details open>

<summary>Arjun</summary>

{% code title="Arjun infers the page&#x27;s baseline (status, length, word count) first, then bulk-tests params in chunks and binary-searches any chunk that changes the response." overflow="wrap" %}
```bash
arjun -u https://target.com/api/endpoint
```
{% endcode %}

{% code title="Use -m JSON for application/json APIs so candidate params are sent inside a JSON body, not as urlencoded pairs." overflow="wrap" %}
```bash
arjun -u https://target.com/api/endpoint -m POST
```
{% endcode %}

{% code title="Essential for REST/GraphQL-adjacent APIs where urlencoded probing returns identical errors for every key." overflow="wrap" %}
```bash
arjun -u https://target.com/api/endpoint -m JSON
```
{% endcode %}

{% code title="-i takes a list of endpoints (e.g. from a crawler); -oJ writes JSON, -oB sends results straight to a Burp instance." overflow="wrap" %}
```bash
arjun -i targets.txt -oT found.txt -t 20
```
{% endcode %}

{% code title="Pair with technology-specific lists (e.g. SecLists burp-parameter-names.txt) to cut request volume on a known stack." overflow="wrap" %}
```bash
arjun -u https://target.com/page -w params.txt
```
{% endcode %}

{% code title="Authenticated discovery surfaces parameters gated behind login — often the ones controlling IDOR or privilege state." overflow="wrap" %}
```bash
arjun -u https://target.com/page --headers "Cookie: session=abc; Authorization: Bearer eyJ..."
```
{% endcode %}

{% code title="Use on flaky or rate-limited targets where response size jitters and produces noisy diffs." overflow="wrap" %}
```bash
arjun -u https://target.com/page --stable -d 2 --rate-limit 30
```
{% endcode %}

{% code title="Header-mode finds debug/ACL-bypass headers that change behavior without appearing in any normal request." overflow="wrap" %}
```bash
arjun -u https://target.com/page -m headers
```
{% endcode %}

</details>

<details open>

<summary>Param Miner (Burp)</summary>

{% code title="Results land in the Burp issue/log pane; it uses a built-in 65k+ param list plus bucketing to find reflected/behavior-changing names." overflow="wrap" %}
```text
Right-click request -> Guess query parameters
```
{% endcode %}

{% code title="Respects the request&#x27;s existing Content-Type, so it probes urlencoded vs JSON bodies appropriately." overflow="wrap" %}
```text
Right-click request -> Guess body parameters
```
{% endcode %}

{% code title="Detecting a reflected, unkeyed header (e.g. X-Forwarded-Host) is the entry point for web cache poisoning." overflow="wrap" %}
```text
Right-click request -> Guess headers
```
{% endcode %}

{% code title="Without it, a caching layer returns identical responses and Param Miner reports zero findings on a CDN-fronted site." overflow="wrap" %}
```text
Param Miner -> Settings -> 'add cachebuster'
```
{% endcode %}

{% code title="Feed it the whole site map after a crawl to mine every endpoint in one pass." overflow="wrap" %}
```text
Param Miner -> 'Bulk scan' -> selected requests
```
{% endcode %}

{% code title="Custom lists go in the extension&#x27;s word-list field; smaller targeted lists drastically reduce request count." overflow="wrap" %}
```text
Param Miner -> 'rare headers' / 'fcbz cachebuster' wordlists
```
{% endcode %}

{% code title="A param reflected into a Location header or HTML sink immediately suggests open-redirect or XSS follow-up." overflow="wrap" %}
```text
Identify reflected param via 'identify which part of the request the param is reflected in'
```
{% endcode %}

</details>

<details open>

<summary>ffuf &amp; x8 Hidden Param Fuzzing</summary>

{% code title="First run with no filter to learn the baseline size, then add -fs to hide it so only behavior-changing params remain." overflow="wrap" %}
```bash
ffuf -u 'https://target.com/page?FUZZ=test' -w params.txt -fs 4242
```
{% endcode %}

{% code title="Reflection-based discovery is the most reliable signal: a param echoing &#x27;test&#x27; back is real and likely a sink." overflow="wrap" %}
```bash
ffuf -u 'https://target.com/page?FUZZ=test' -w params.txt -mr 'test'
```
{% endcode %}

{% code title="-fw (word count) is often more stable than -fs when responses contain small dynamic timestamps." overflow="wrap" %}
```bash
ffuf -u https://target.com/page -X POST -d 'FUZZ=test' -H 'Content-Type: application/x-www-form-urlencoded' -w params.txt -fw 12
```
{% endcode %}

{% code title="When a missing-key error gives 400 and an accepted key gives 200, -fc 400 isolates valid params instantly." overflow="wrap" %}
```bash
ffuf -u https://target.com/page -X POST -d '{"FUZZ":"test"}' -H 'Content-Type: application/json' -w params.txt -fc 400
```
{% endcode %}

{% code title="x8 batches many params per request and shrinks the set on any change, so it is far faster than one-param-per-request." overflow="wrap" %}
```text
x8 -u https://target.com/page -w params.txt
```
{% endcode %}

{% code title="--param-template lets x8 mine nested or typed JSON bodies that simple urlencoded probing would miss." overflow="wrap" %}
```text
x8 -u https://target.com/page -X POST -b '{"key":"value"}' -w params.txt --param-template '{"%k":"%v"}'
```
{% endcode %}

{% code title="x8 reports which params changed status, length, or reflection, classifying the likely impact of each hit." overflow="wrap" %}
```text
x8 -u https://target.com/page -w params.txt --headers 'Authorization: Bearer eyJ...' --output found.txt
```
{% endcode %}

</details>

<details open>

<summary>Wordlists &amp; Sources</summary>

{% code title="Fast, high-hit-rate list for a first pass before escalating to larger or tool-bundled lists." overflow="wrap" %}
```text
SecLists/Discovery/Web-Content/burp-parameter-names.txt
```
{% endcode %}

{% code title="Reserve the big lists for high-value endpoints; on a CDN-cached target add a cachebuster or they waste requests." overflow="wrap" %}
```text
Arjun's db/params.txt (~25k) / Param Miner bundled lists (~65k)
```
{% endcode %}

{% code title="Tools like LinkFinder, getJS, or a JS scanner pull URLs and param names straight from bundled scripts." overflow="wrap" %}
```text
Mine the app's own JS: grep -roE '[?&][a-zA-Z0-9_]+=' app.js | sort -u
```
{% endcode %}

{% code title="Archived URLs reveal deprecated-but-still-wired params that no longer appear in the live UI — prime hidden-param hunting ground." overflow="wrap" %}
```bash
gau target.com | unfurl -u keys | sort -u
```
{% endcode %}

{% code title="Feed its output to arjun -i or x8 to validate which archived params still trigger backend behavior." overflow="wrap" %}
```bash
paramspider -d target.com
```
{% endcode %}

{% code title="Active crawling catches params the archives never saw — e.g. those built dynamically by SPA routing." overflow="wrap" %}
```bash
katana -u https://target.com -jc -kf all | grep '?'
```
{% endcode %}

{% code title="Documented params hint at naming conventions (snake_case, isAdmin vs is_admin) — generate variants to find hidden ones." overflow="wrap" %}
```text
Build a custom list from API docs / Swagger: jq '.paths' openapi.json
```
{% endcode %}

</details>

<details open>

<summary>Mass Assignment Hunting</summary>

{% code title="Frameworks that auto-map request keys to model attributes (Rails, Spring, Laravel, Sequelize) are vulnerable when binding isn&#x27;t allowlisted." overflow="wrap" %}
```text
PUT /api/users/me {"name":"x","role":"admin"}
```
{% endcode %}

{% code title="Read the object back via its GET endpoint to confirm a field was actually persisted, not just silently ignored." overflow="wrap" %}
```text
PATCH /api/account {"email":"a@b.com","isAdmin":true,"verified":true,"balance":99999}
```
{% endcode %}

{% code title="Setting id/foreign keys at creation time can let you collide with or attach to another tenant&#x27;s records." overflow="wrap" %}
```text
POST /api/users {"username":"x","id":1,"organizationId":2,"tenantId":"victim"}
```
{% endcode %}

{% code title="If GET /user shows role, credits, emailVerified but the edit form only sends name, those read-only fields are prime targets." overflow="wrap" %}
```text
Compare GET response keys vs accepted POST/PUT keys
```
{% endcode %}

{% code title="Rails strong params and similar guards frequently allowlist top-level keys but miss nested hashes." overflow="wrap" %}
```text
Nested override: {"user":{"profile":{"role":"admin"}}} or user[role]=admin
```
{% endcode %}

{% code title="Validation that only checks `=== true` while the ORM cast()s loosely is a common bypass." overflow="wrap" %}
```text
Type-juggle the flag: "isAdmin":1 / "true" / "on" / [true]
```
{% endcode %}

{% code title="A hidden &#x27;debug&#x27;, &#x27;admin&#x27;, or &#x27;price&#x27; param surfaced during discovery is often the exact lever for mass assignment." overflow="wrap" %}
```text
Submit discovered hidden params back as write fields
```
{% endcode %}

{% code title="Use a privilege-field wordlist (admin, role, is_staff, scopes, permissions, plan, credits) and diff the readback." overflow="wrap" %}
```text
Burp Intruder: brute privilege field names against PATCH, watch for role/state change
```
{% endcode %}

</details>

<details open>

<summary>Detection &amp; Triage</summary>

{% code title="Send ?notaparam=canary123 and record the response — that triple (status/size/words) is your filter for all tools." overflow="wrap" %}
```text
Baseline first: capture status, Content-Length, and word count of a request with a junk param
```
{% endcode %}

{% code title="Use a distinctive token like zqx9c so you don&#x27;t false-positive on the word &#x27;test&#x27; appearing naturally." overflow="wrap" %}
```text
Reflection check: inject a unique canary value and grep the response for it
```
{% endcode %}

{% code title="A 500 often means the value hit unvalidated logic — promising for injection; a 302 may indicate a redirect/auth path." overflow="wrap" %}
```text
Status-code shift: 200 -> 302/500/403 when a param is supplied
```
{% endcode %}

{% code title="ffuf -fw / -fs and Arjun&#x27;s word-count diffing exist precisely to catch these silent content changes." overflow="wrap" %}
```text
Length/word-count delta even with identical status
```
{% endcode %}

{% code title="Pair with --rate-limit and multiple samples so network jitter doesn&#x27;t masquerade as a timing signal." overflow="wrap" %}
```text
Timing oracle: param that changes response time (e.g. triggers a DB query)
```
{% endcode %}

{% code title="Arjun&#x27;s --stable and Param Miner&#x27;s cachebuster option are the built-in answers to these false positives." overflow="wrap" %}
```text
Beware cache & WAF noise: add a cachebuster, throttle, and re-test hits twice
```
{% endcode %}

{% code title="Hidden file/path/url/id params are the usual gateways to path traversal, SSRF, and object-reference abuse." overflow="wrap" %}
```text
Confirm impact, don't just report names: chain the param into IDOR/LFI/SSRF/SSTI tests
```
{% endcode %}

</details>
