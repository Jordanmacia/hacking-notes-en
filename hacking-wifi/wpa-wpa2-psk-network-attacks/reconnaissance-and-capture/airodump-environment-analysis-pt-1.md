---
description: Passively identify authorized access points and clients with Airodump-ng.
icon: magnifying-glass
---

# Airodump Environment Analysis

`airodump-ng` passively displays nearby wireless access points and clients. Keep collection aligned with the approved assessment scope.

{% hint style="warning" %}
Limit captures to authorized equipment. Nearby networks may appear in the output.
{% endhint %}

### Start a passive scan

Run Airodump-ng against the monitor-mode interface:

```bash
airodump-ng wlan0mon
```

The scan hops across channels. The `CH` column shows each access point's channel.

### Read the access point table

Each row represents a discovered access point.

* `BSSID` identifies the access point radio by MAC address.
* `PWR` estimates signal strength. `-1` means the value is unavailable.
* `Beacons` counts observed beacon frames.
* `#Data` counts captured data frames.
* `CH` shows the operating channel.
* `MB` shows the advertised maximum data rate.
* `ENC`, `CIPHER`, and `AUTH` summarize the advertised security configuration.
* `ESSID` shows the network name, when broadcast.

WPA2 with `CCMP` and `PSK` is a common home and small-office configuration.

### Read the client table

The lower table lists observed wireless client stations. `STATION` shows the client MAC address.

`BSSID` links a client to the access point it uses. A client marked as `not associated` is visible but not currently connected to an access point.

<figure><img src="../../../.gitbook/assets/image (447).png" alt=""><figcaption></figcaption></figure>

The `Probes` field can list network names requested by a client. Treat this information as sensitive assessment data.

<figure><img src="../../../.gitbook/assets/{2811747A-E389-4ED2-A568-BA9CD5DA7387}.png" alt=""><figcaption></figcaption></figure>

### Build an assessment baseline

Record only authorized access points and clients. Include their channels, security settings, and observed association state.

This baseline supports later validation and reporting.
