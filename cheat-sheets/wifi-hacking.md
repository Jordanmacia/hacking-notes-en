---
title: Wi-Fi
description: >-
  Wireless interface discovery, monitor capture and offline handshake validation.
icon: envelope
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Wi-Fi

{% hint style="info" %}
**What is Wi-Fi?**

Wi-Fi assessment examines radio exposure, authentication and encryption separately. A captured association or handshake provides evidence about a connection, but password recovery depends on the protocol, capture quality and password strength. Monitor-mode support varies by adapter and driver.
{% endhint %}

Interface and channel changes affect the adapter's current connection. Use the interface names and capture artifacts from your setup.

<details open>

<summary>Adapter & Network Inventory</summary>

{% code title="Inspect wireless interfaces and drivers" overflow="wrap" %}
```bash
iw dev
ip -br link
```
{% endcode %}

{% code title="Inspect supported wireless modes" overflow="wrap" %}
```bash
iw list
```
{% endcode %}

{% code title="List nearby networks through NetworkManager" overflow="wrap" %}
```bash
nmcli -f SSID,BSSID,CHAN,SIGNAL,SECURITY device wifi list
```
{% endcode %}

{% code title="Inspect a connected interface's link parameters" overflow="wrap" %}
```bash
iw dev wlan0 link
```
{% endcode %}

</details>

<details open>

<summary>Monitor Capture</summary>

{% code title="Inspect processes that may conflict with monitor mode" overflow="wrap" %}
```bash
airmon-ng check
```
{% endcode %}

{% code title="Start monitor mode on the selected adapter" overflow="wrap" %}
```bash
airmon-ng start wlan0
```
{% endcode %}

{% code title="Capture a selected BSSID and channel" overflow="wrap" %}
```bash
airodump-ng --bssid 02:11:22:33:44:55 --channel 6 --write lab-capture wlan0mon
```
{% endcode %}

{% code title="Stop monitor mode after capture" overflow="wrap" %}
```bash
airmon-ng stop wlan0mon
```
{% endcode %}

</details>

<details open>

<summary>Offline Evidence</summary>

{% code title="Inspect EAPOL frames in a saved capture" overflow="wrap" %}
```bash
tshark -r lab-capture-01.cap -Y eapol
```
{% endcode %}

{% code title="Convert a capture to Hashcat WPA format" overflow="wrap" %}
```bash
hcxpcapngtool -o lab-wpa.22000 lab-capture-01.cap
```
{% endcode %}

{% code title="Test a selected dictionary against captured WPA material" overflow="wrap" %}
```bash
hashcat -m 22000 lab-wpa.22000 candidates.txt
```
{% endcode %}

{% code title="Inspect recovered candidates from the potfile" overflow="wrap" %}
```bash
hashcat -m 22000 lab-wpa.22000 --show
```
{% endcode %}

</details>
