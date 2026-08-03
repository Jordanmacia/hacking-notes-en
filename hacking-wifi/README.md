---
description: >-
  WiFi hacking notes for wireless fundamentals, WPA/WPA2 PSK assessment, WEP
  networks, packet analysis, wireless tooling, and defensive validation.
noRobotsIndex: true
icon: wifi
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
  - wireless
  - wpa
  - wpa2
  - wep
  - aircrack-ng
  - bettercap
  - evil-twin
  - wireless-security
---

# Hacking WiFi

WiFi security notes for authorized labs and controlled assessments: wireless fundamentals, WPA/WPA2 PSK attacks, WEP network weaknesses, traffic analysis, password recovery workflows, and defensive checks.

## Main Areas

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-circle-info" style="color:$primary;">:circle-info:</i></h3></td><td><h4>Introduction</h4></td><td>Scope, prerequisites, lab setup considerations, and WiFi assessment overview notes.</td><td><a href="introduction/">introduction</a></td></tr><tr><td><h3><i class="fa-book-open" style="color:$primary;">:book-open:</i></h3></td><td><h4>Basic Concepts</h4></td><td>Network interfaces, wireless adapters, IP addressing, and MAC address fundamentals.</td><td><a href="basic-concepts.md">basic-concepts.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>WPA/WPA2 PSK Network Attacks</h4></td><td>Monitor mode, Airodump, handshakes, deauthentication, Evil Twin, Bettercap, hcxdumptool, WPS, and cracking workflows.</td><td><a href="wpa-wpa2-psk-network-attacks/">wpa-wpa2-psk-network-attacks</a></td></tr><tr><td><h3><i class="fa-lock-open" style="color:$primary;">:lock-open:</i></h3></td><td><h4>WEP Networks</h4></td><td>Legacy WEP network attack notes and common weakness review.</td><td><a href="wep-networks/">wep-networks</a></td></tr></tbody></table>

## Objectives

* Understand basic WiFi communication elements and protocols.
* Identify different WiFi network security mechanisms.
* Perform basic WiFi network attacks in authorized lab environments.
* Extract information from detected networks to identify weaknesses.
* Protect networks against common WiFi-based attacks.
* Use tools to assess and harden WiFi communication systems.

## Wireless Research Tooling

Use this area for tools that complement WiFi security testing with research, sensing, signal analysis, or defensive validation workflows.

<table data-column-title-hidden data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-wifi" style="color:$primary;">:wifi:</i></h3></td><td><h4>RuView WiFi Sensing</h4></td><td>WiFi CSI sensing notes for ESP32-based experiments, presence detection, movement research, room activity analysis, and privacy-aware validation.</td><td><a href="../hacking-tools/enumeration/ruview-wifi-sensing.md">ruview-wifi-sensing.md</a></td></tr></tbody></table>
