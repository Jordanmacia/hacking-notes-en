---
description: Identify and analyze Wi-Fi probe request packets in an authorized capture.
icon: boxes-stacked
---

# Probe Request Packet Analysis

### Overview

A client sends probe requests during active Wi-Fi scanning. It can send them before joining a network. It can also send them while already connected.

These management frames help the client discover nearby access points. The request can name a specific SSID. It can also use a wildcard SSID to request any available network.

Analyze captures from networks you own or are authorized to assess. Probe requests can expose device identifiers and requested network names.

### Observe probes with Airodump-ng

Run Airodump-ng on the monitor-mode interface:

{% code overflow="wrap" %}
```bash
airodump-ng wlan0mon
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{9EE89EBB-7544-424F-8A2A-E3FD5385777A}.png" alt=""><figcaption></figcaption></figure>

In the **STATION** section, review the **Probes** column. It lists SSIDs requested by observed clients.

An empty value does not rule out probe activity. The client may use a wildcard request. The capture may also miss the frame.

### Filter probe requests

Probe requests use management-frame subtype `4`. Filter a saved capture with Tshark:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 4" 2>/dev/null
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{FEEAED6B-B9B4-4442-869A-742D892A70F5}.png" alt=""><figcaption></figcaption></figure>

### Inspect a specific client

Filter the results by the client source address:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 4 && wlan.sa == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the client MAC address from your authorized capture.

### Review packet fields

Open a matching frame in Wireshark or use verbose Tshark output:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 4" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **Source address** identifies the transmitting client.
* **Destination address** is often broadcast during general discovery.
* **SSID** identifies a directed request, or remains empty for a wildcard request.

### Interpret the results

A probe request shows a client scanning at that moment. It does not prove a successful connection.

Use timestamps, source addresses, and SSID values to correlate requests. Compare them with beacon, probe response, and association frames in the same capture.
