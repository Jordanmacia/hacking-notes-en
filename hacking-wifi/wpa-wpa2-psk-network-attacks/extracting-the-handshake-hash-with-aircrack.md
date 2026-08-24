---
description: >-
  Export an authorized WPA/WPA2 handshake capture for offline password-audit
  tooling.
icon: key
---

# Extracting a Handshake Hash with Aircrack-ng

### Overview

Use this workflow only for a network you own or are authorized to assess.

Aircrack-ng exports a captured WPA/WPA2 handshake to an `.hccap` file. This file contains handshake data for offline password-audit tools. It does not reveal the network passphrase.

Confirm that the capture contains a valid handshake before exporting it.

### Export the handshake capture

Convert `CAPTURE-01.cap` to an `.hccap` file:

{% code overflow="wrap" %}
```bash
aircrack-ng -J myCapture CAPTURE-01.cap
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{07C7C5AB-FD31-4E4F-AB28-D5B9E4C8CF32}.png" alt=""><figcaption></figcaption></figure>

The command creates `myCapture.hccap`.

### Create a hash entry

Use `hccap2john` to convert the exported file into a hash entry:

{% code overflow="wrap" %}
```bash
hccap2john myCapture.hccap > hash
```
{% endcode %}

The `hash` file contains the extracted handshake hash. Use it only with approved password-audit tooling.

### Validate the output

Review the output before using it:

* Confirm that the output contains a hash entry.
* Keep the capture and hash file within the authorized assessment scope.
* Treat the hash as sensitive authentication material.

<figure><img src="../../.gitbook/assets/{1F46BB2A-B9D1-43B2-8D59-CAE04AE8A306}.png" alt=""><figcaption></figcaption></figure>
