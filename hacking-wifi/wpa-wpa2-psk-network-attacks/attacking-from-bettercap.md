---
description: Use Bettercap to validate WiFi exposure.
icon: screwdriver-wrench
---

# Wireless Assessment with Bettercap

Bettercap supports wireless discovery and client-association testing.

### Install Bettercap

Build and install Bettercap from its official repository:

```bash
git clone https://github.com/bettercap/bettercap

cd bettercap

make build

ls -la bettercap

sudo make install
```

### Start wireless reconnaissance

Start Bettercap with the monitor-mode interface:

```bash
./bettercap -iface wlan0mon
```

Enable WiFi reconnaissance to identify access points and connected clients:

```bash
wifi.recon on
```

Review the discovered wireless devices and record the relevant identifiers.

<figure><img src="../../.gitbook/assets/image (489).png" alt=""><figcaption></figcaption></figure>

### Validate association handling

Send association requests to the selected access points:

```bash
wifi.assoc all
```

Use this step to validate monitoring, rate limits, and alerting.

<figure><img src="../../.gitbook/assets/image (490).png" alt=""><figcaption></figcaption></figure>

### Record the outcome

Document the tested BSSID, channel, time window, and observed response.

Remove the test setup and restore normal wireless operation after validation.
