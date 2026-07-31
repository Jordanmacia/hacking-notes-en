---
description: >-
  WPA and WPA2 PSK wireless assessment notes for monitor mode, Airodump,
  handshakes, frame attacks, Evil Twin workflows, cracking, and WPS.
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
  - psk
  - aircrack-ng
  - airodump
  - bettercap
  - evil-twin
  - hcxdumptool
  - wps
---

# WPA/WPA2 PSK Network Attacks

WPA/WPA2 PSK notes for controlled wireless labs: monitor mode, environment analysis, handshake capture, management frame attacks, packet analysis, offline password recovery, Evil Twin workflows, Bettercap, hcxdumptool, hidden networks, and WPS.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-wifi" style="color:$primary;">:wifi:</i></h3></td><td><h4>What Is Monitor Mode?</h4></td><td>Monitor mode concepts for wireless packet capture.</td><td><a href="what-is-monitor-mode.md">what-is-monitor-mode.md</a></td></tr><tr><td><h3><i class="fa-wifi" style="color:$primary;">:wifi:</i></h3></td><td><h4>Configuring the Wireless Card in Monitor Mode</h4></td><td>Wireless adapter preparation notes for monitor mode.</td><td><a href="configuring-the-wireless-card-in-monitor-mode.md">configuring-the-wireless-card-in-monitor-mode.md</a></td></tr><tr><td><h3><i class="fa-fingerprint" style="color:$primary;">:fingerprint:</i></h3></td><td><h4>MAC Address Spoofing and Tips</h4></td><td>MAC spoofing notes and operational checks.</td><td><a href="mac-address-spoofing-and-tips.md">mac-address-spoofing-and-tips.md</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>Airodump Environment Analysis Pt. 1</h4></td><td>Initial wireless environment analysis notes.</td><td><a href="airodump-environment-analysis-pt-1.md">airodump-environment-analysis-pt-1.md</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>Airodump Environment Analysis Pt. 2</h4></td><td>Extended wireless environment analysis notes.</td><td><a href="airodump-environment-analysis-pt-2.md">airodump-environment-analysis-pt-2.md</a></td></tr><tr><td><h3><i class="fa-filter" style="color:$primary;">:filter:</i></h3></td><td><h4>Airodump Filter Modes</h4></td><td>Filtering notes for focused Airodump captures.</td><td><a href="airodump-filter-modes.md">airodump-filter-modes.md</a></td></tr><tr><td><h3><i class="fa-file-export" style="color:$primary;">:file-export:</i></h3></td><td><h4>Exporting Evidence with Airodump</h4></td><td>Evidence export notes for capture files and reporting.</td><td><a href="exporting-evidence-with-airodump.md">exporting-evidence-with-airodump.md</a></td></tr><tr><td><h3><i class="fa-handshake" style="color:$primary;">:handshake:</i></h3></td><td><h4>What Is a Handshake?</h4></td><td>Handshake concepts and capture validation notes.</td><td><a href="what-is-a-handshake.md">what-is-a-handshake.md</a></td></tr><tr><td><h3><i class="fa-bolt" style="color:$primary;">:bolt:</i></h3></td><td><h4>Targeted Deauthentication Attack</h4></td><td>Targeted deauthentication attack notes.</td><td><a href="targeted-deauthentication-attack.md">targeted-deauthentication-attack.md</a></td></tr><tr><td><h3><i class="fa-broadcast-tower" style="color:$primary;">:broadcast-tower:</i></h3></td><td><h4>Global Deauthentication Attack - Broadcast MAC Address</h4></td><td>Broadcast deauthentication attack notes.</td><td><a href="global-deauthentication-attack-broadcast-mac-address.md">global-deauthentication-attack-broadcast-mac-address.md</a></td></tr><tr><td><h3><i class="fa-user-secret" style="color:$primary;">:user-secret:</i></h3></td><td><h4>Fake Authentication Attack</h4></td><td>Fake authentication workflow notes.</td><td><a href="fake-authentication-attack.md">fake-authentication-attack.md</a></td></tr><tr><td><h3><i class="fa-tower-broadcast" style="color:$primary;">:tower-broadcast:</i></h3></td><td><h4>CTS Frame Attack - Network Bandwidth Hijacking</h4></td><td>CTS frame attack notes.</td><td><a href="cts-frame-attack-network-bandwidth-hijacking.md">cts-frame-attack-network-bandwidth-hijacking.md</a></td></tr><tr><td><h3><i class="fa-tower-broadcast" style="color:$primary;">:tower-broadcast:</i></h3></td><td><h4>CTS Frame Attack - Network Bandwidth Hijacking 2</h4></td><td>Additional CTS frame attack notes.</td><td><a href="cts-frame-attack-network-bandwidth-hijacking-2.md">cts-frame-attack-network-bandwidth-hijacking-2.md</a></td></tr><tr><td><h3><i class="fa-signal" style="color:$primary;">:signal:</i></h3></td><td><h4>Beacon Flood Mode Attack</h4></td><td>Beacon flood mode notes.</td><td><a href="beacon-flood-mode-attack.md">beacon-flood-mode-attack.md</a></td></tr><tr><td><h3><i class="fa-link-slash" style="color:$primary;">:link-slash:</i></h3></td><td><h4>Disassociation Amok Mode Attack</h4></td><td>Disassociation attack notes.</td><td><a href="disassociation-amok-mode-attack.md">disassociation-amok-mode-attack.md</a></td></tr><tr><td><h3><i class="fa-power-off" style="color:$primary;">:power-off:</i></h3></td><td><h4>Michael Shutdown Exploitation - Remote Router Shutdown</h4></td><td>Michael shutdown exploitation notes.</td><td><a href="michael-shutdown-exploitation-remote-router-shutdown.md">michael-shutdown-exploitation-remote-router-shutdown.md</a></td></tr><tr><td><h3><i class="fa-ear-listen" style="color:$primary;">:ear-listen:</i></h3></td><td><h4>Passive Exploitation Techniques</h4></td><td>Passive wireless assessment notes.</td><td><a href="passive-exploitation-techniques.md">passive-exploitation-techniques.md</a></td></tr><tr><td><h3><i class="fa-cubes" style="color:$primary;">:cubes:</i></h3></td><td><h4>Pyrit Installation, Compilation, and Handshake Validation</h4></td><td>Pyrit setup and validation notes.</td><td><a href="pyrit-installation-compilation-and-handshake-validation.md">pyrit-installation-compilation-and-handshake-validation.md</a></td></tr><tr><td><h3><i class="fa-boxes-stacked" style="color:$primary;">:boxes-stacked:</i></h3></td><td><h4>Packet Analysis</h4></td><td>Probe, association, beacon, authentication, deauthentication, and disassociation packet analysis notes.</td><td><a href="probe-request-packet-analysis.md">probe-request-packet-analysis.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Password Recovery and Cracking</h4></td><td>Aircrack, John, Pyrit, Cowpatty, Airolib, and rainbow table notes.</td><td><a href="extracting-the-handshake-hash-with-aircrack.md">extracting-the-handshake-hash-with-aircrack.md</a></td></tr><tr><td><h3><i class="fa-mask" style="color:$primary;">:mask:</i></h3></td><td><h4>Evil Twin Attack</h4></td><td>Evil Twin attack workflow notes.</td><td><a href="evil-twin-attack.md">evil-twin-attack.md</a></td></tr><tr><td><h3><i class="fa-screwdriver-wrench" style="color:$primary;">:screwdriver-wrench:</i></h3></td><td><h4>Bettercap and hcxdumptool</h4></td><td>Bettercap, hcxdumptool, hcxpcaptool, and clientless attack notes.</td><td><a href="attacking-from-bettercap.md">attacking-from-bettercap.md</a></td></tr><tr><td><h3><i class="fa-unlock-keyhole" style="color:$primary;">:unlock-keyhole:</i></h3></td><td><h4>WPS Attacks</h4></td><td>WPS attack notes.</td><td><a href="wps-attacks.md">wps-attacks.md</a></td></tr></tbody></table>
