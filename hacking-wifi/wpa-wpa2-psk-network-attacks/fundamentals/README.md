---
description: Core WPA/WPA2 PSK concepts and adapter preparation.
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
  - wpa
  - wpa2
  - fundamentals
  - monitor-mode
---

# Fundamentals

Start here before capture or active testing. These pages cover monitor mode, adapter preparation, MAC address handling, and the role of WPA/WPA2 handshakes.

## Contents

| Topic | Scope |
| --- | --- |
| [What Is Monitor Mode?](#what-is-monitor-mode) | Capture raw 802.11 frames for wireless analysis. |
| [Configuring the Wireless Card in Monitor Mode](#configuring-the-wireless-card-in-monitor-mode) | Enable, verify, and restore monitor mode on a test adapter. |
| [MAC Address Spoofing and Tips](#mac-address-spoofing-and-tips) | Change adapter identifiers and avoid common wireless mistakes. |
| [What Is a Handshake?](#what-is-a-handshake) | Understand WPA/WPA2 authentication evidence and handshake capture value. |

## What Is Monitor Mode? <a href="#what-is-monitor-mode" id="what-is-monitor-mode"></a>

Monitor mode lets a wireless adapter capture nearby 802.11 frames. It supports passive analysis during scoped WiFi assessments.

{% hint style="warning" %}
Capture traffic from equipment you own or are authorized to assess.
{% endhint %}

### Why it is needed <a href="#what-is-monitor-mode-why-it-is-needed" id="what-is-monitor-mode-why-it-is-needed"></a>

Most wireless assessment workflows require monitor mode. The adapter listens without joining the access point.

This exposes wireless management and data frames for inspection. It does not grant network access.

### What you can observe <a href="#what-is-monitor-mode-what-you-can-observe" id="what-is-monitor-mode-what-you-can-observe"></a>

Monitor mode can reveal metadata from nearby wireless traffic:

* Access point and client MAC addresses.
* Network names, channels, and signal strength.
* Authentication, association, and other management frames.

### Important limitations <a href="#what-is-monitor-mode-important-limitations" id="what-is-monitor-mode-important-limitations"></a>

Capture depends on range, channel, and adapter support. Encrypted payloads remain unreadable without the required keys.

<figure><img src="../../../.gitbook/assets/image (13) (2).png" alt="" width="375"><figcaption></figcaption></figure>

---

## Configuring the Wireless Card in Monitor Mode <a href="#configuring-the-wireless-card-in-monitor-mode" id="configuring-the-wireless-card-in-monitor-mode"></a>

Use this workflow on an approved wireless adapter. Monitor mode can disrupt the adapter's normal network connection.

{% hint style="warning" %}
`airmon-ng check kill` stops services that may affect connectivity. Save active work first.
{% endhint %}

### 1. Identify the wireless interface <a href="#configuring-the-wireless-card-in-monitor-mode-1-identify-the-wireless-interface" id="configuring-the-wireless-card-in-monitor-mode-1-identify-the-wireless-interface"></a>

List the available network interfaces:

```bash
ip a
```

Identify the wireless adapter name. This example uses `wlx00c0cabd0890`.

<figure><img src="../../../.gitbook/assets/{F180DED4-9062-458B-9DFB-5D5196146768}.png" alt=""><figcaption></figcaption></figure>

### 2. Stop conflicting processes <a href="#configuring-the-wireless-card-in-monitor-mode-2-stop-conflicting-processes" id="configuring-the-wireless-card-in-monitor-mode-2-stop-conflicting-processes"></a>

Stop services that can interfere with monitor mode:

```bash
airmon-ng check kill
```

This can stop NetworkManager and disconnect the system from WiFi.

### 3. Enable monitor mode <a href="#configuring-the-wireless-card-in-monitor-mode-3-enable-monitor-mode" id="configuring-the-wireless-card-in-monitor-mode-3-enable-monitor-mode"></a>

Start monitor mode on the selected adapter:

```bash
airmon-ng start wlx00c0cabd0890
```

The tool may create or rename a monitor interface. Do not assume a fixed name.

<figure><img src="../../../.gitbook/assets/{55CCC10D-F432-46AB-BF0D-893F699207CC}.png" alt=""><figcaption></figcaption></figure>

### 4. Verify the interface <a href="#configuring-the-wireless-card-in-monitor-mode-4-verify-the-interface" id="configuring-the-wireless-card-in-monitor-mode-4-verify-the-interface"></a>

Confirm that the adapter reports `Mode:Monitor`:

```bash
iwconfig

ifconfig wlan0mon up
```

<figure><img src="../../../.gitbook/assets/{27671677-BF7E-4C46-AF64-BE6EC0F964B4}.png" alt=""><figcaption></figcaption></figure>

Use the monitor interface name shown in the output for subsequent lab tasks.

### 5. Restore normal operation <a href="#configuring-the-wireless-card-in-monitor-mode-5-restore-normal-operation" id="configuring-the-wireless-card-in-monitor-mode-5-restore-normal-operation"></a>

Stop monitor mode when the assessment ends. Replace `wlan0mon` with your interface name:

```bash
airmon-ng stop wlan0mon
```

Restart NetworkManager to restore normal network management:

```bash
sudo systemctl restart NetworkManager
```

If the connection does not return, reconnect through NetworkManager after it restarts.

---

## MAC Address Spoofing and Tips <a href="#mac-address-spoofing-and-tips" id="mac-address-spoofing-and-tips"></a>

Changing an adapter's MAC address can support privacy testing and scoped wireless assessments. Keep testing limited to equipment you own or are authorized to assess.

{% hint style="warning" %}
Do not use a MAC address to impersonate another device or bypass access controls.
{% endhint %}

### Before you start <a href="#mac-address-spoofing-and-tips-before-you-start" id="mac-address-spoofing-and-tips-before-you-start"></a>

Record the adapter's permanent MAC address. You need it to restore normal operation later.

Replace `wlan0mon` with your active wireless interface throughout this guide.

### 1. Inspect the current address <a href="#mac-address-spoofing-and-tips-1-inspect-the-current-address" id="mac-address-spoofing-and-tips-1-inspect-the-current-address"></a>

View the current and permanent MAC addresses:

```bash
macchanger -s wlan0mon
```

<figure><img src="../../../.gitbook/assets/{EBE2303B-FEA8-454A-BA9C-12F25254BEC7}.png" alt=""><figcaption></figcaption></figure>

The permanent address belongs to the adapter hardware. The current address can change temporarily.

<figure><img src="../../../.gitbook/assets/image (445).png" alt="" width="405"><figcaption></figcaption></figure>

### 2. Change the address <a href="#mac-address-spoofing-and-tips-2-change-the-address" id="mac-address-spoofing-and-tips-2-change-the-address"></a>

Bring the interface down before changing its MAC address:

```bash
ip link set dev wlan0mon down
```

Assign a random MAC address:

```bash
macchanger -r wlan0mon
```

Bring the interface back up:

```bash
ip link set dev wlan0mon up
```

### 3. Verify the change <a href="#mac-address-spoofing-and-tips-3-verify-the-change" id="mac-address-spoofing-and-tips-3-verify-the-change"></a>

Confirm the new address:

```bash
macchanger -s wlan0mon
```

<figure><img src="../../../.gitbook/assets/image (446).png" alt=""><figcaption></figcaption></figure>

### 4. Restore the permanent address <a href="#mac-address-spoofing-and-tips-4-restore-the-permanent-address" id="mac-address-spoofing-and-tips-4-restore-the-permanent-address"></a>

Restore the hardware MAC address after the lab:

```bash
ip link set dev wlan0mon down
macchanger -p wlan0mon
ip link set dev wlan0mon up
```

### Operational notes <a href="#mac-address-spoofing-and-tips-operational-notes" id="mac-address-spoofing-and-tips-operational-notes"></a>

* The changed address usually resets after restarting the adapter or system.
* Changing the MAC address can interrupt existing WiFi or DHCP connections.
* Use locally administered or randomly generated addresses for scoped tests.

---

## What Is a Handshake? <a href="#what-is-a-handshake" id="what-is-a-handshake"></a>

A WPA/WPA2 handshake is the authentication exchange between a client and an access point. It occurs when the client connects or reconnects to the network.

The capture contains cryptographic values. It does not contain the password in plain text.

### Passive capture <a href="#what-is-a-handshake-passive-capture" id="what-is-a-handshake-passive-capture"></a>

During an assessment, wait for a natural reconnection. Keep the capture limited to the in-scope access point and channel.

### Active capture <a href="#what-is-a-handshake-active-capture" id="what-is-a-handshake-active-capture"></a>

A scoped test network can use an active technique to trigger a client reconnection. A targeted deauthentication test is one option when the access point and client are explicitly in scope.

### Later validation <a href="#what-is-a-handshake-later-validation" id="what-is-a-handshake-later-validation"></a>

Preserve the capture file and record its source, date, and scope. Then validate that the exchange is complete before continuing the authorized analysis.

{% hint style="info" %}
A handshake capture proves an authentication event. It does not prove password strength by itself.
{% endhint %}

<figure><img src="../../../.gitbook/assets/image (448).png" alt=""><figcaption></figcaption></figure>
