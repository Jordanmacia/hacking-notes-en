---
description: Focus an authorized capture by channel, ESSID, or BSSID.
icon: filter
---

# Airodump Filter Modes

`airodump-ng` can display many access points at once. Filter the capture to focus on an in-scope asset.

{% hint style="warning" %}
Capture authorized equipment only. A filter does not replace assessment authorization.
{% endhint %}

### Choose a filter

Use a channel when you know the access point frequency. Use an ESSID to follow a network by name. Use a BSSID to identify a specific radio.

### Filter by channel

```bash
airodump-ng -c 1 wlan0mon
```

The `-c` value must match the channel observed during reconnaissance.

### Filter by ESSID

Filter by the network's advertised name:

```bash
airodump-ng --essid WIFI wlan0mon
```

### Filter by BSSID

Filter by the access point MAC address:

```bash
airodump-ng --bssid BC:0F:9A:66:1A:8E wlan0mon
```

The BSSID removes ambiguity when multiple networks share the same name.

<figure><img src="../../.gitbook/assets/{974E63C1-098D-4D26-A6C5-9DEE787C41CF}.png" alt=""><figcaption></figcaption></figure>
