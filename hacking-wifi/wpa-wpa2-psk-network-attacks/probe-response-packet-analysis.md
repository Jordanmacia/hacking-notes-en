---
description: Identify and analyze Wi-Fi probe response packets in an authorized capture.
icon: boxes-stacked
---

# Probe Response Packet Analysis

### Overview

An access point sends a probe response after receiving a matching probe request. The response provides network details to the requesting client.

Probe responses can include the SSID, supported rates, channel information, and security capabilities. They help the client decide whether to join the network.

Analyze captures only from networks you own or are authorized to assess.

### Filter probe responses

Probe responses use management-frame subtype `5`. Filter a saved capture with Tshark:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 5" 2>/dev/null
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{EC6A061B-4B45-41D9-B392-397D1B74A4F2}.png" alt=""><figcaption></figcaption></figure>

### Inspect a specific access point

Filter responses by the access point BSSID:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 5 && wlan.bssid == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the BSSID from your authorized capture.

### Review packet fields

Use verbose output to inspect the response details:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 5" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **Source address** identifies the responding access point.
* **Destination address** identifies the requesting client.
* **SSID** identifies the network advertised by the response.
* **BSSID** identifies the access point for that network.

### Interpret the results

Correlate a probe response with an earlier probe request. Check the client address, timestamps, and SSID.

A response confirms that an access point advertised network information. It does not confirm that the client connected successfully.

Compare these frames with authentication and association traffic in the same capture.
