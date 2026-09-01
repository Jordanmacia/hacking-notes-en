---
description: Capture WPA/WPA2 authentication traffic for offline analysis.
icon: screwdriver-wrench
---

# Wireless Capture with hcxdumptool

hcxdumptool captures wireless traffic for WPA/WPA2 security assessments.

The capture can contain authentication material. It does not reveal a password by itself.

### Create a capture

Start a capture on the monitor-mode interface:

```bash
sudo hcxdumptool -i wlan0mon -w Capture.pcapng
```

The command writes packet data to `Capture.pcapng`.

Use a dedicated channel whenever possible. This reduces unrelated collection.

<figure><img src="../../../.gitbook/assets/image (491).png" alt=""><figcaption></figcaption></figure>

### Validate the evidence

Confirm that the output file exists and contains authentication traffic.

Record the interface, channel, BSSID, and capture duration with the evidence.

<figure><img src="../../../.gitbook/assets/image (492).png" alt=""><figcaption></figcaption></figure>

Protect the capture as sensitive assessment data. Delete it when retention ends.
