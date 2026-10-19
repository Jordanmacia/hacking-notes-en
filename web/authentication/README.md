---
title: "PortSwigger Authentication Labs: Passwords, MFA and Session Flaws"
description: >-
  Authentication bypass, user enumeration, password reset flaws, 2FA bypass,
  brute force, session cookies, and account takeover.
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
    visible: false
  actions:
    visible: true
  anchors:
    visible: true
tags:
  - authentication-bypass
  - user-enumeration
  - password-reset-flaws
  - 2fa-bypass
  - brute-force
  - session-cookies
  - and-account-takeover
---

# PortSwigger Authentication Labs: Passwords, MFA and Session Flaws

Authentication notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Labs

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>2FA Bypass via Brute Force</h4></td><td>2FA Bypass via Brute Force notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="2fa-bypass-via-brute-force.md">2fa-bypass-via-brute-force.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Broken 2FA Logic</h4></td><td>Broken 2FA Logic notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="broken-2fa-logic.md">broken-2fa-logic.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Broken Brute-Force Protection with IP-Based Blocking</h4></td><td>Broken Brute-Force Protection with IP-Based Blocking notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="broken-brute-force-protection-ip-block.md">broken-brute-force-protection-ip-block.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Broken Brute-Force Protection with Multiple Credentials per Request</h4></td><td>Broken Brute-Force Protection with Multiple Credentials per Request notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remedi</td><td><a href="broken-brute-force-protection-with-multiple-credentials-per-request.md">broken-brute-force-protection-with-multiple-credentials-per-request.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Brute Forcing a Persistent Session Cookie</h4></td><td>Brute Forcing a Persistent Session Cookie notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="brute-forcing-a-stay-logged-in-cookie.md">brute-forcing-a-stay-logged-in-cookie.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Flawed Logic in Password Reset</h4></td><td>Flawed Logic in Password Reset notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="flawed-password-reset-logic.md">flawed-password-reset-logic.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Offline Password Cracking</h4></td><td>Offline Password Cracking notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="offline-password-cracking.md">offline-password-cracking.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Password Brute Force via Password Change Functionality</h4></td><td>Password Brute Force via Password Change Functionality notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context</td><td><a href="password-brute-force-via-password-change.md">password-brute-force-via-password-change.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Password Reset Poisoning via Middleware</h4></td><td>Password Reset Poisoning via Middleware notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="password-reset-poisoning-via-middleware.md">password-reset-poisoning-via-middleware.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Simple 2FA Bypass</h4></td><td>Simple 2FA Bypass notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="simple-2fa-bypass.md">simple-2fa-bypass.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Username Enumeration via Account Lockout</h4></td><td>Username Enumeration via Account Lockout notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="username-enumeration-via-account-lock.md">username-enumeration-via-account-lock.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Username Enumeration via Different Responses</h4></td><td>Username Enumeration via Different Responses notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="username-enumeration-via-different-responses.md">username-enumeration-via-different-responses.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Username Enumeration via Response Timing</h4></td><td>Username Enumeration via Response Timing notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="username-enumeration-via-response-timing.md">username-enumeration-via-response-timing.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$warning;">:key:</i></h3></td><td><h4>Username Enumeration via Subtly Different Responses</h4></td><td>Username Enumeration via Subtly Different Responses notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.</td><td><a href="username-enumeration-via-subtly-different-responses.md">username-enumeration-via-subtly-different-responses.md</a></td></tr></tbody></table>
