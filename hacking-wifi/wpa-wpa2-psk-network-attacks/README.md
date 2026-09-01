---
description: WPA/WPA2 PSK wireless assessment guide organized by workflow.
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

This section covers wireless observation, capture, disruption testing, password auditing, and defensive review for WPA/WPA2 PSK networks.

{% hint style="warning" %}
Active tests can affect connectivity. Plan a recovery path before starting.
{% endhint %}

### WPA/WPA2 assessment categories

Select a category to open its grouped assessment guides.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-wifi" style="color:$primary;">:wifi:</i></h3></td><td><h4>Fundamentals</h4></td><td>Monitor mode, adapter setup, MAC address handling, and WPA/WPA2 handshakes.</td><td><a href="fundamentals/">fundamentals</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>Reconnaissance and Capture</h4></td><td>Airodump, Bettercap, passive observation, hidden SSIDs, and capture evidence.</td><td><a href="reconnaissance-and-capture/">reconnaissance-and-capture</a></td></tr><tr><td><h3><i class="fa-boxes-stacked" style="color:$primary;">:boxes-stacked:</i></h3></td><td><h4>Packet Analysis</h4></td><td>Probe, association, beacon, authentication, deauthentication, and disassociation frames.</td><td><a href="packet-analysis/">packet-analysis</a></td></tr><tr><td><h3><i class="fa-link-slash" style="color:$primary;">:link-slash:</i></h3></td><td><h4>Client Disruption Tests</h4></td><td>Deauthentication, disassociation, beacon flood, CTS, and TKIP countermeasure tests.</td><td><a href="client-disruption-tests/">client-disruption-tests</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Password Auditing</h4></td><td>Handshake extraction, Aircrack-ng, John, hcxdumptool, and hcxpcaptool workflows.</td><td><a href="password-auditing/">password-auditing</a></td></tr><tr><td><h3><i class="fa-gauge-high" style="color:$primary;">:gauge-high:</i></h3></td><td><h4>Precomputed Attacks</h4></td><td>Rainbow tables, GenPMK, Cowpatty, Airolib, and Pyrit database workflows.</td><td><a href="precomputed-attacks/">precomputed-attacks</a></td></tr><tr><td><h3><i class="fa-mask" style="color:$primary;">:mask:</i></h3></td><td><h4>Evil Twin</h4></td><td>Rogue AP setup, captive portal components, routing, DHCP, and credential-flow risks.</td><td><a href="evil-twin/">evil-twin</a></td></tr><tr><td><h3><i class="fa-shuffle" style="color:$primary;">:shuffle:</i></h3></td><td><h4>Traffic Manipulation</h4></td><td>Capture decryption and HTTP traffic manipulation demonstrations.</td><td><a href="traffic-manipulation/">traffic-manipulation</a></td></tr><tr><td><h3><i class="fa-unlock-keyhole" style="color:$primary;">:unlock-keyhole:</i></h3></td><td><h4>WPS</h4></td><td>WPS exposure review, attack paths, and remediation priorities.</td><td><a href="wps/">wps</a></td></tr></tbody></table>
