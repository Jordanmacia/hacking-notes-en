---
description: Identify and interpret Wi-Fi disassociation frames in an authorized capture.
icon: boxes-stacked
---

# Disassociation Packet Analysis

### Overview

A disassociation frame ends a client's association with an access point. The client can no longer exchange regular data through that association.

Unlike deauthentication, disassociation does not end the 802.11 authentication relationship. A client may authenticate and associate again afterward.

Analyze captures only from networks you own or are authorized to assess.

### Filter disassociation frames

Disassociation frames use management-frame subtype `10`. Filter a saved capture with Tshark:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 10" 2>/dev/null
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (450).png" alt=""><figcaption></figcaption></figure>

### List destination MAC addresses

Extract the destination address from each matching frame:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 10" -Tfields -e wlan.da 2>/dev/null | sort -u
```
{% endcode %}

### Inspect a specific client

Filter frames that contain a client MAC address:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 10 && wlan.addr == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the client MAC address from your authorized capture.

### Review packet fields

Use verbose output to inspect the frame details:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 10" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **Source address** identifies the frame sender.
* **Destination address** identifies the affected client or broadcast destination.
* **BSSID** identifies the related access point.
* **Reason code** identifies the stated cause of the disassociation.

### Interpret the results

A disassociation frame confirms that an association ended. It does not show whether the client subsequently reconnected.

Review the reason code, source address, and nearby frames. Correlate the event with later authentication and association traffic for the same client.
