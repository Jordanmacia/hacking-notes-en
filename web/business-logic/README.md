---
description: >-
  Business logic flaws, workflow bypass, client-side trust abuse, inconsistent controls, and application logic exploitation.
icon: lightbulb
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
# Business Logic

Business Logic notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Business logic flaws, workflow bypass, client-side trust abuse, inconsistent controls, and application logic exploitation.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="contournement-par-machine-a-etats-defaillante.md">Bypass via Flawed State Machine</a></td></tr><tr><td><a href="contournement-dauthentification-via-oracle-de-chiffrement.md">Authentication Bypass via Encryption Oracle</a></td></tr><tr><td><a href="contournement-des-controles-dacces-par-parsing-incoherent-des-adresses-e-mail.md">Bypassing Access Controls via Inconsistent Email Address Parsing</a></td></tr><tr><td><a href="bypassing-access-controls-by-inconsistent-parsing-of-email-addresses.md">Bypassing Access Controls by Inconsistent Parsing of Email Addresses</a></td></tr><tr><td><a href="bypassing-authentication-via-encryption-oracle.md">Bypassing Authentication via Encryption Oracle</a></td></tr><tr><td><a href="confiance-excessive-cote-client.md">Excessive Trust in Client-Side Controls</a></td></tr><tr><td><a href="controles-de-securite-incoherents.md">Inconsistent Security Controls</a></td></tr><tr><td><a href="echec-logique-de-bas-niveau.md">Low-Level Logic Failure</a></td></tr><tr><td><a href="failed-state-machine-workaround.md">Failed State Machine Workaround</a></td></tr><tr><td><a href="faille-logique-permettant-de-generer-de-largent-infini.md">Logical Flaw Generating Infinite Money</a></td></tr><tr><td><a href="gestion-incoherente-des-entrees-exceptionnelles.md">Inconsistent Handling of Exceptional Input</a></td></tr><tr><td><a href="high-level-logical-vulnerability.md">High Level Logical Vulnerability</a></td></tr><tr><td><a href="inconsistent-management-of-exceptional-entries.md">Inconsistent Management of Exceptional Entries</a></td></tr><tr><td><a href="inconsistent-security-controls.md">Inconsistent Security Controls</a></td></tr><tr><td><a href="insufficient-workflow-validation.md">Insufficient Workflow Validation</a></td></tr><tr><td><a href="isolement-faible-sur-un-endpoint-a-double-usage.md">Weak Isolation on a Dual-Use Endpoint</a></td></tr><tr><td><a href="logical-flaw-allowing-you-to-generate-infinite-money.md">Logical Flaw Allowing You to Generate Infinite Money</a></td></tr><tr><td><a href="low-isolation-on-a-dual-use-endpoint.md">Low Isolation on a Dual Use Endpoint</a></td></tr><tr><td><a href="low-level-logic-failure.md">Low Level Logic Failure</a></td></tr><tr><td><a href="overconfidence-on-the-client-side.md">Overconfidence on the Client Side</a></td></tr><tr><td><a href="poorly-applied-business-rules.md">Poorly Applied Business Rules</a></td></tr><tr><td><a href="regles-metier-mal-appliquees.md">Poorly Applied Business Rules</a></td></tr><tr><td><a href="validation-insuffisante-du-flux-de-travail.md">Insufficient Workflow Validation</a></td></tr><tr><td><a href="vulnerabilite-logique-de-haut-niveau.md">High-level Logical Vulnerability</a></td></tr></tbody></table>
