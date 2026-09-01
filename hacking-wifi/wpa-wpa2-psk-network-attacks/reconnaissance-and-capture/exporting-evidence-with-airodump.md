---
description: Save approved captures and understand Airodump-ng output files.
icon: file-export
---

# Exporting Evidence with Airodump

Save each authorized capture in a dedicated working directory. Use clear names to preserve evidence traceability.

{% hint style="warning" %}
Treat captures as sensitive data. Apply the exercise retention and access rules.
{% endhint %}

### Create a working directory

```bash
mkdir WIFI
```

### Save the capture

The `-w` option defines the exported file prefix. Combine it with the authorized BSSID and monitor-mode interface.

```bash
airodump-ng -w CAPTURE --bssid BC:0F:9A:66:1A:8E wlan0mon
```

### Review the output files

`airodump-ng` creates several files using the selected prefix:

* CAPTURE-01.cap
* CAPTURE-01.csv
* CAPTURE-01.kismet.csv
* CAPTURE-01.kismet.netxml
* CAPTURE-01.log.csv

The `.cap` file contains the packet capture. CSV and XML files support inventory and later analysis.

<figure><img src="../../../.gitbook/assets/{BFA71AB4-D3C8-4B05-A73B-70F36F481599}.png" alt=""><figcaption></figcaption></figure>
