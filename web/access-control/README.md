---
description: >-
  Broken access control, IDOR, privilege escalation, role manipulation, authorization bypass, and admin panel exposure.
icon: user-lock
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
# Access Control

Access Control notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Broken access control, IDOR, privilege escalation, role manipulation, authorization bypass, and admin panel exposure.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="access-control-based-on-the-referer-header.md">Access Control Based on the Referer Header</a></td></tr><tr><td><a href="controle-dacces-base-sur-len-tete-referer.md">Access Control Based on the Referer Header</a></td></tr><tr><td><a href="admin-functionality-with-unpredictable-url.md">Admin Functionality with Unpredictable URL</a></td></tr><tr><td><a href="contournement-du-controle-dacces-base-sur-la-methode-http.md">Bypass of Access Control Based on HTTP Method</a></td></tr><tr><td><a href="contournement-du-controle-dacces-base-sur-lurl.md">URL Based Access Control Bypass</a></td></tr><tr><td><a href="bypassing-access-control-based-on-http-method.md">Bypassing Access Control Based on HTTP Method</a></td></tr><tr><td><a href="bypassing-url-based-access-control.md">Bypassing URL Based Access Control</a></td></tr><tr><td><a href="changing-the-role-in-the-user-profile.md">Changing the Role in the User Profile</a></td></tr><tr><td><a href="data-filtering-during-redirection-with-parameter-controlled-id.md">Data Filtering During Redirection with Parameter Controlled Id</a></td></tr><tr><td><a href="filtrage-de-donnees-lors-dune-redirection-avec-id-controle-par-parametre.md">Filtering Data When Redirecting with Id Control by Parameter</a></td></tr><tr><td><a href="filtration-du-mot-de-passe-via-un-id-controle-par-parametre.md">Filtering the Password via an Id Control by Parameter</a></td></tr><tr><td><a href="fonctionnalite-dadministration-non-protegee.md">Unprotected Admin Functionality</a></td></tr><tr><td><a href="fonctionnalite-dadministration-avec-url-imprevisible.md">Admin Functionality with Unpredictable URL</a></td></tr><tr><td><a href="id-utilisateur-controle-par-parametre.md">User ID Controlled by Parameter</a></td></tr><tr><td><a href="id-utilisateur-controle-par-parametre-guid-imprevisible.md">User ID Controlled by Unpredictable GUID Parameter</a></td></tr><tr><td><a href="insecure-direct-references-to-objects.md">Insecure Direct References to Objects</a></td></tr><tr><td><a href="modification-du-role-dans-le-profil-utilisateur.md">Change Role in User Profile</a></td></tr><tr><td><a href="multi-step-process-without-access-control.md">Multi Step Process without Access Control</a></td></tr><tr><td><a href="password-filtering-via-parameter-controlled-id.md">Password Filtering via Parameter Controlled Id</a></td></tr><tr><td><a href="processus-multi-etapes-sans-controle-dacces.md">Multi-step Processes without Access Control</a></td></tr><tr><td><a href="references-directes-non-securisees-aux-objets.md">Insecure Direct Object References</a></td></tr><tr><td><a href="role-utilisateur-controle-par-un-parametre.md">User Role Controlled by a Parameter</a></td></tr><tr><td><a href="unprotected-admin-functionality.md">Unprotected Admin Functionality</a></td></tr><tr><td><a href="user-id-controlled-by-parameter.md">User Id Controlled by Parameter</a></td></tr><tr><td><a href="user-id-controlled-by-parameter-unpredictable-guid.md">User Id Controlled by Parameter Unpredictable Guid</a></td></tr><tr><td><a href="user-role-controlled-by-a-parameter.md">User Role Controlled by a Parameter</a></td></tr></tbody></table>
