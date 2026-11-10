---
description: >-
  WiFi security testing guide covering wireless network assessment, WPA/WPA2 PSK
  security, WEP weaknesses, packet analysis, and defensive validation.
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
  anchors:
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

This WiFi security testing guide supports authorized wireless network assessments. Explore wireless fundamentals, WPA/WPA2 PSK security, WEP weaknesses, packet analysis, credential-strength validation, and defensive hardening checks.

## WiFi security testing topics

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-circle-info" style="color:$primary;">:circle-info:</i></h3></td><td><h4>Introduction</h4></td><td>Scope, prerequisites, lab setup considerations, and WiFi assessment overview notes.</td><td><a href="introduction/">introduction</a></td></tr><tr><td><h3><i class="fa-book-open" style="color:$primary;">:book-open:</i></h3></td><td><h4>Basic Concepts</h4></td><td>Network interfaces, wireless adapters, IP addressing, and MAC address fundamentals.</td><td><a href="basic-concepts.md">basic-concepts.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>WPA/WPA2 PSK Network Attacks</h4></td><td>Monitor mode, Airodump, handshakes, deauthentication, Evil Twin, Bettercap, hcxdumptool, WPS, and cracking workflows.</td><td><a href="wpa-wpa2-psk-network-attacks/">wpa-wpa2-psk-network-attacks</a></td></tr><tr><td><h3><i class="fa-lock-open" style="color:$primary;">:lock-open:</i></h3></td><td><h4>WEP Networks</h4></td><td>Legacy WEP network attack notes and common weakness review.</td><td><a href="wep-networks/">wep-networks</a></td></tr></tbody></table>

## Wireless network assessment objectives

* Understand WiFi communication elements, protocols, and wireless network security mechanisms.
* Assess approved WPA, WPA2 PSK, and legacy WEP networks for known weaknesses.
* Analyze wireless traffic and discovered network data to validate security controls.
* Identify and remediate common WiFi security risks.
* Use wireless security tools to assess and harden WiFi communication systems.

## WiFi security research tools

Use these tools for WiFi security research, wireless sensing, signal analysis, and defensive validation workflows.

<table data-column-title-hidden data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-wifi" style="color:$primary;">:wifi:</i></h3></td><td><h4>RuView WiFi Sensing</h4></td><td>WiFi CSI sensing notes for ESP32-based experiments, presence detection, movement research, room activity analysis, and privacy-aware validation.</td><td><a href="../hacking-tools/enumeration/ruview-wifi-sensing.md">ruview-wifi-sensing.md</a></td></tr></tbody></table>
