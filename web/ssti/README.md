---
description: >-
  Server-side template injection, sandbox escape, template engine detection, documented exploits, custom payloads, and RCE.
icon: brackets-curly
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
# SSTI

SSTI notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Server-side template injection, sandbox escape, template engine detection, documented exploits, custom payloads, and RCE.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="injection-de-template-cote-serveur-basique-ruby.md">Basic Ruby Server-Side Template Injection</a></td></tr><tr><td><a href="ssti-basique-en-contexte-de-code-python.md">Basic SSTI in a Python Code Context</a></td></tr><tr><td><a href="ssti-dans-un-environnement-sandbox.md">SSTI in a Sandbox Environment</a></td></tr><tr><td><a href="ssti-dans-un-langage-inconnu-avec-un-exploit-documente-node.md">SSTI in an Unknown Language with a Documented Node.js Exploit</a></td></tr><tr><td><a href="ssti-utilisant-la-documentation-du-moteur-java.md">SSTI Using Java Template Engine Documentation</a></td></tr><tr><td><a href="ssti-avec-exploit-personnalise.md">SSTI with a Custom Exploit</a></td></tr><tr><td><a href="ssti-avec-filtrage-dinformations-via-des-objets-utilisateur-python.md">SSTI Information Disclosure via Python User Objects</a></td></tr></tbody></table>
