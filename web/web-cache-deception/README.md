---
description: >-
  Web cache deception, path mapping quirks, cacheable private responses, delimiter abuse, and origin normalization issues.
icon: shield-halved
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---
# Web Cache Deception

Web Cache Deception notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Web cache deception, path mapping quirks, cacheable private responses, delimiter abuse, and origin normalization issues.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="tromper-le-cache-par-manipulation-de-chemins.md">To Deceive the Cache by Manipulation of Paths</a></td></tr><tr><td><a href="tromper-le-cache-via-la-normalisation-cote-serveur-de-cache.md">Cheating Cache via Cache Server-side Normalization</a></td></tr><tr><td><a href="tromper-le-cache-via-la-normalisation-cote-serveur-dorigine.md">Cheating Cache via Original Server-side Normalization</a></td></tr><tr><td><a href="tromper-le-cache-avec-des-delimiteurs-dans-le-chemin.md">Deceive the Cache with Delimiters in the Path</a></td></tr><tr><td><a href="tromperie-du-cache-avec-des-regles-de-correspondance-exacte.md">Deceitful Cache with Exact Match Rules</a></td></tr></tbody></table>
