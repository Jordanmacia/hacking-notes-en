---
description: WPA/WPA2 handshake extraction, conversion, and password auditing.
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
tags:
  - wifi
  - wpa
  - wpa2
  - password-auditing
  - handshake
---

# Password Auditing

Use these workflows to extract handshake material, convert captures, and test candidate passphrases with common wireless auditing tools.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Extracting a Handshake Hash with Aircrack-ng</h4></td><td>Convert captured handshake evidence into crackable hash material.</td><td><a href="extracting-the-handshake-hash-with-aircrack.md">extracting-the-handshake-hash-with-aircrack.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Recover Network Passwords with John</h4></td><td>Test extracted hashes with John the Ripper wordlists.</td><td><a href="john-brute-force-network-password-recovery.md">john-brute-force-network-password-recovery.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Recover Network Passwords with Aircrack-ng</h4></td><td>Run dictionary checks against WPA/WPA2 captures.</td><td><a href="aircrack-brute-force-network-password-recovery.md">aircrack-brute-force-network-password-recovery.md</a></td></tr><tr><td><h3><i class="fa-screwdriver-wrench" style="color:$primary;">:screwdriver-wrench:</i></h3></td><td><h4>Wireless Capture with hcxdumptool</h4></td><td>Capture PMKID and handshake material with hcxdumptool.</td><td><a href="attacking-with-hcxdumptool.md">attacking-with-hcxdumptool.md</a></td></tr><tr><td><h3><i class="fa-screwdriver-wrench" style="color:$primary;">:screwdriver-wrench:</i></h3></td><td><h4>Prepare Captures for Password Auditing</h4></td><td>Convert captures and test candidate passphrases with hash tools.</td><td><a href="using-hcxpcaptool-and-recovering-the-password.md">using-hcxpcaptool-and-recovering-the-password.md</a></td></tr></tbody></table>
