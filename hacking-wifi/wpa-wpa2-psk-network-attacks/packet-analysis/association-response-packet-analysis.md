---
description: Analyze association response packets in an authorized wireless capture.
icon: boxes-stacked
---

# Association Response Packet Analysis

An association response is sent after the client submits an association request. This page shows how to identify these packets and review their MAC addresses in a capture.

Analyze captures from networks you own or are authorized to assess.

### Filter association responses

Use subtype `1` to filter association response packets:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype==1" 2>/dev/null
```
{% endcode %}

The results show association response packets.

<figure><img src="../../../.gitbook/assets/{CB69502D-036D-465E-9795-8A68407BA2A9}.png" alt=""><figcaption></figcaption></figure>

### List MAC addresses

To list the MAC addresses in the association responses, use:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype==1" -Tfields -e wlan.addr 2>/dev/null | tr ',' '\n' | sort -u
8e:60:c4:67:1c:9f
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{129394E3-5C25-4CAE-8DEF-5DB171355FEF}.png" alt=""><figcaption></figcaption></figure>
