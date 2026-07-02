---
description: >-
  Practical offensive security resources for file transfer, pivoting, brute
  force attacks, shell stabilization, buffer overflow exploitation, credential
  extraction, reporting, and post-exploitation workflows.
icon: bookmark
tags:
  - pentesting-resources
  - reverse-shell
  - file-transfer
  - port-forwarding
  - pivoting
  - proxychains
  - chisel
  - ligolo-ng
  - brute-force
  - hashcat
  - hydra
  - shell-stabilization
  - linux-shell-upgrade
  - keepass-dump
  - firefox-credentials
  - buffer-overflow
  - reporting
  - latex-report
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
---

# Resources

Practical pentesting resources for common field tasks: file transfer, reverse shells, pivoting, brute force attacks, shell upgrades, credential extraction, buffer overflow practice, and reporting.

## Field Workflow

1. Stabilize shell access and prepare reliable file transfer in both directions.
2. Establish pivoting, tunneling, and proxy routes to reach internal services.
3. Validate credentials, crack hashes, and extract useful artifacts from browsers, memory dumps, archives, or key files.
4. Upgrade limited shells, escape restricted environments, and keep command history clean for reporting.
5. Use repeatable templates for buffer overflow practice, post-exploitation notes, and final reports.

## Practical Techniques

<table data-view="cards" data-full-width="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>Reverse Shell Generator</h4></td><td>Payload generation, listeners, and quick reverse shell workflows.</td><td><a href="https://www.revshells.com/">https://www.revshells.com/</a></td></tr><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>Port Forwarding</h4></td><td>Port forwarding, tunneling, and access to internal services.</td><td><a href="port-forwarding-techniques.md">port-forwarding-techniques.md</a></td></tr><tr><td><h3><i class="fa-file-arrow-up" style="color:$primary;">:file-arrow-up:</i></h3></td><td><h4>File Transfer</h4></td><td>Transfer methods across Linux, Windows, and restricted environments.</td><td><a href="file-transfer.md">file-transfer.md</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>Manual Network Scanning</h4></td><td>Network checks without relying only on automated scanners.</td><td><a href="network-manual-scan.md">network-manual-scan.md</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Interactive Linux Shell</h4></td><td>Upgrade non-interactive shells and stabilize sessions.</td><td><a href="linux-upgrading-non-interactive-shells.md">linux-upgrading-non-interactive-shells.md</a></td></tr></tbody></table>

## Credentials and Post-Exploitation

<table data-view="cards" data-full-width="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Brute Force Attacks</h4></td><td>Hydra, Hashcat, hash formats, archive cracking, and key attacks.</td><td><a href="brute-force-attacks">brute-force-attacks</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>KeePass Memory Dump</h4></td><td>Extract sensitive information from KeePass memory dumps.</td><td><a href="keepass-memory-dump-.mdp.md">keepass-memory-dump-.mdp.md</a></td></tr><tr><td><h3><i class="fa-firefox" style="color:$primary;">:firefox:</i></h3></td><td><h4>Firefox Profile</h4></td><td>Extract credentials and artifacts from Firefox profiles.</td><td><a href="extracting-credentials-from-firefox-profile.md">extracting-credentials-from-firefox-profile.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>Boot Linux Without a Password</h4></td><td>Recover local access through boot parameters and system options.</td><td><a href="boot-linux-without-password.md">boot-linux-without-password.md</a></td></tr></tbody></table>

## Pivoting, Evasion, and Reporting

<table data-view="cards" data-full-width="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>Pivoting</h4></td><td>Network pivoting, proxying, and port forwarding techniques.</td><td><a href="pivoting">pivoting</a></td></tr><tr><td><h3><i class="fa-door-open" style="color:$primary;">:door-open:</i></h3></td><td><h4>Escaping RBash</h4></td><td>Restricted shell bypasses and returning to Bash.</td><td><a href="escaping-rbash-to-normal-bash-linux.md">escaping-rbash-to-normal-bash-linux.md</a></td></tr><tr><td><h3><i class="fa-python" style="color:$primary;">:python:</i></h3></td><td><h4>Escaping Python</h4></td><td>Escape from a Python context to a system shell.</td><td><a href="escaping-python-to-normal-bash-linux.md">escaping-python-to-normal-bash-linux.md</a></td></tr><tr><td><h3><i class="fa-file-lines" style="color:$primary;">:file-lines:</i></h3></td><td><h4>Professional Reports</h4></td><td>LaTeX report templates and examples for pentest reporting.</td><td><a href="professional-reports-latex">professional-reports-latex</a></td></tr><tr><td><h3><i class="fa-book" style="color:$primary;">:book:</i></h3></td><td><h4>eJPT Guide</h4></td><td>Preparation notes and resources for the eJPT certification.</td><td><a href="ejpt-certification-guide-pratique">ejpt-certification-guide-pratique</a></td></tr><tr><td><h3><i class="fa-microchip" style="color:$primary;">:microchip:</i></h3></td><td><h4>Buffer Overflow</h4></td><td>Linux and Windows buffer overflow methodology and exercises.</td><td><a href="buffer-overflow">buffer-overflow</a></td></tr></tbody></table>

## Additional Notes

<table data-view="cards" data-full-width="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-image" style="color:$primary;">:image:</i></h3></td><td><h4>Steganography</h4></td><td>Extract and hide data with Steghide.</td><td><a href="steganography-steghide.md">steganography-steghide.md</a></td></tr><tr><td><h3><i class="fa-clock-rotate-left" style="color:$primary;">:clock-rotate-left:</i></h3></td><td><h4>PowerShell History</h4></td><td>Review saved PowerShell commands.</td><td><a href="view-history-on-powershell.md">view-history-on-powershell.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$primary;">:folder-tree:</i></h3></td><td><h4>Alternate Data Streams</h4></td><td>Abuse and detection of Windows Alternate Data Streams.</td><td><a href="alternate-data-streams-ads.md">alternate-data-streams-ads.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>PuTTY Key to OpenSSH</h4></td><td>Convert PuTTY keys for use with OpenSSH.</td><td><a href="convert-putty-key-to-openssh.md">convert-putty-key-to-openssh.md</a></td></tr><tr><td><h3><i class="fa-wand-magic-sparkles" style="color:$primary;">:wand-magic-sparkles:</i></h3></td><td><h4>Depix</h4></td><td>Recover information from pixelated images.</td><td><a href="depix-images.md">depix-images.md</a></td></tr></tbody></table>
