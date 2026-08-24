---
description: Identify and analyze Wi-Fi beacon frames in an authorized capture.
icon: boxes-stacked
---

# Beacon Packet Analysis

### Overview

Access points periodically broadcast beacon frames. These frames advertise the network to nearby clients.

Beacons can include the SSID, BSSID, supported rates, channel, and security capabilities. A client can use this information before sending a probe or association request.

Analyze captures only from networks you own or are authorized to assess.

### Filter beacon frames

Beacon frames use management-frame subtype `8`. They are commonly broadcast:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 8" 2>/dev/null
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{9231B3F3-1DEB-47B8-962A-A7456EF76B3B}.png" alt=""><figcaption></figcaption></figure>

### Inspect a specific access point

Filter beacon frames by BSSID:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 8 && wlan.bssid == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the BSSID from your authorized capture.

### Review packet fields

Use verbose output to inspect the advertised network details:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 8" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **BSSID** identifies the broadcasting access point.
* **SSID** identifies the advertised network name.
* **Beacon interval** shows how often the access point advertises.
* **Channel and security information** describe the network configuration.

### Interpret the results

A beacon confirms that an access point advertised at the captured time. It does not confirm that any client joined the network.

An empty SSID field can indicate a hidden network name. Compare beacon frames with probe responses and association traffic to build the full connection sequence.
