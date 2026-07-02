---
description: >-
  Active Directory lateral movement notes covering Pass-the-Hash, Pass-the-Ticket, Overpass-the-Hash, token impersonation, NTLM roasting, LLMNR poisoning, and Kerberos tickets.
icon: right-left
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

# Lateral Movement

Lateral movement playbook for Active Directory labs: reuse hashes, request tickets, poison name resolution, impersonate tokens, and pivot through domain access.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>Pass-the-Hash on Windows</h4></td><td>Reuse NTLM hashes from Windows tooling and sessions.</td><td><a href="pass-the-hash-on-windows.md">pass-the-hash-on-windows.md</a></td></tr><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>Pass-the-Hash on Linux</h4></td><td>Use Impacket and Linux tooling for Pass-the-Hash.</td><td><a href="pass-the-hash-on-linux.md">pass-the-hash-on-linux.md</a></td></tr><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>Overpass-the-Hash / Pass-the-Key</h4></td><td>Request Kerberos tickets from NTLM or AES keys.</td><td><a href="over-pass-the-hash-pass-the-key.md">over-pass-the-hash-pass-the-key.md</a></td></tr><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>Pass-the-Ticket</h4></td><td>Inject or reuse Kerberos tickets for access.</td><td><a href="pass-the-ticket.md">pass-the-ticket.md</a></td></tr><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>Request TGT / TGS</h4></td><td>Request Kerberos tickets directly with tooling.</td><td><a href="ask-tgt-tgs.md">ask-tgt-tgs.md</a></td></tr><tr><td><h3><i class="fa-ticket" style="color:$primary;">:ticket:</i></h3></td><td><h4>Golden and Silver Tickets</h4></td><td>Understand forged Kerberos tickets and their abuse paths.</td><td><a href="kerberos-golden-ticket-and-silver-ticket.md">kerberos-golden-ticket-and-silver-ticket.md</a></td></tr><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>NTLM Roasting</h4></td><td>Capture and crack NTLM material from coerced authentication.</td><td><a href="ntlm-roasting.md">ntlm-roasting.md</a></td></tr><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>LLMNR / NBT-NS Poisoning</h4></td><td>Poison local name resolution and capture hashes.</td><td><a href="llmnr-nbt-ns-poisoning.md">llmnr-nbt-ns-poisoning.md</a></td></tr><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>Token Impersonation</h4></td><td>Abuse available tokens to impersonate users.</td><td><a href="token-impersonation.md">token-impersonation.md</a></td></tr></tbody></table>
