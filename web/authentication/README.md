---
description: >-
  Authentication bypass, user enumeration, password reset flaws, 2FA bypass, brute force, session cookies, and account takeover.
icon: key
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
# Authentication

Authentication notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Authentication bypass, user enumeration, password reset flaws, 2FA bypass, brute force, session cookies, and account takeover.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="2fa-bypass-par-attaque-de-force-brute.md">2FA Bypass via Brute Force</a></td></tr><tr><td><a href="brute-forcage-dun-cookie-de-session-persistante.md">Brute Forcing a Persistent Session Cookie</a></td></tr><tr><td><a href="bypass-simple-dune-authentification-a-deux-facteurs-2fa.md">Simple 2FA Bypass</a></td></tr><tr><td><a href="cracking-offline-de-mots-de-passe.md">Offline Password Cracking</a></td></tr><tr><td><a href="enumeration-de-nom-dutilisateur-par-verrouillage-de-compte.md">Username Enumeration via Account Lockout</a></td></tr><tr><td><a href="enumeration-de-noms-dutilisateur-via-reponses-subtilement-differentes.md">Username Enumeration via Subtly Different Responses</a></td></tr><tr><td><a href="enumeration-dutilisateurs-par-temps-de-reponse.md">Username Enumeration via Response Timing</a></td></tr><tr><td><a href="enumeration-dutilisateurs-via-des-reponses-differentes.md">Username Enumeration via Different Responses</a></td></tr><tr><td><a href="force-brute-du-mot-de-passe-via-la-fonctionnalite-de-changement-de-mot-de-passe.md">Password Brute Force via Password Change Functionality</a></td></tr><tr><td><a href="logique-de-2fa-cassee.md">Broken 2FA Logic</a></td></tr><tr><td><a href="logique-defaillante-dans-la-reinitialisation-de-mot-de-passe.md">Flawed Logic in Password Reset</a></td></tr><tr><td><a href="empoisonnement-du-reset-de-mot-de-passe-via-un-middleware.md">Password Reset Poisoning via Middleware</a></td></tr><tr><td><a href="protection-brisee-blocage-base-sur-ladresse-ip.md">Broken Brute-Force Protection with IP-Based Blocking</a></td></tr><tr><td><a href="protection-cassee-plusieurs-identifiants-par-requete.md">Broken Brute-Force Protection with Multiple Credentials per Request</a></td></tr></tbody></table>
