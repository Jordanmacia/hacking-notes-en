---
description: How monitor mode captures wireless frames for authorized WiFi analysis.
icon: wifi
---

# What Is Monitor Mode?

Monitor mode lets a wireless adapter capture nearby 802.11 frames. It supports passive analysis during scoped WiFi assessments.

{% hint style="warning" %}
Capture traffic from equipment you own or are authorized to assess.
{% endhint %}

### Why it is needed

Most wireless assessment workflows require monitor mode. The adapter listens without joining the access point.

This exposes wireless management and data frames for inspection. It does not grant network access.

### What you can observe

Monitor mode can reveal metadata from nearby wireless traffic:

* Access point and client MAC addresses.
* Network names, channels, and signal strength.
* Authentication, association, and other management frames.

### Important limitations

Capture depends on range, channel, and adapter support. Encrypted payloads remain unreadable without the required keys.

<figure><img src="../../../.gitbook/assets/image (13) (2).png" alt="" width="375"><figcaption></figcaption></figure>
