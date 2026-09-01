---
description: Create the target access point with Airbase-ng.
icon: mask
---

# EvilTwin - Mounting the Access Point with Airbase

## Create the access point

Use `airbase-ng` to create the target access point.

{% code overflow="wrap" %}
```bash
airbase-ng -e jordan -c 6 -P wlan0mon
```
{% endcode %}

### Command purpose

This command starts Airbase-ng through the `wlan0mon` wireless interface.

The access point uses the network name `jordan`.

It operates on channel `6`.

### Configuration values

* `jordan` is the configured network name.
* `6` is the selected wireless channel.
* `wlan0mon` is the monitor-mode wireless interface.
* `-P` is retained from the existing access point configuration.

### What to verify

Confirm that Airbase-ng starts without terminal errors.

Confirm that the output shows the expected network name and channel.

Keep the terminal running while the access point is active.

### Result

Airbase-ng keeps the configured access point active until the process stops.

<figure><img src="../../../.gitbook/assets/image (480).png" alt=""><figcaption></figcaption></figure>
