---
description: Use Pyrit with a GenPMK database to check a captured WPA/WPA2 handshake.
icon: database
---

# Pyrit Cracking Against a Rainbow Table

The `dic.genpmk` database can also be used with Pyrit.

Pyrit uses `attack_cowpatty` to check the precomputed values against the captured handshake. The ESSID must match the one used when creating the database.

<figure><img src="../../../.gitbook/assets/image (17).png" alt=""><figcaption></figcaption></figure>

### Run the lookup

Use the database, capture, and network name:

{% code overflow="wrap" %}
```bash
pyrit -e jordan -i dic.genpmk -r Capture-01.cap attack_cowpatty
```
{% endcode %}

The parameters are:

* `-e jordan` sets the target network name.
* `-i dic.genpmk` imports the precomputed database.
* `-r Capture-01.cap` provides the captured handshake.

Pyrit finds the password immediately. It checks about 2 million passwords per second.

The precomputed database avoids recalculating each candidate during the lookup.

<figure><img src="../../../.gitbook/assets/image (18).png" alt=""><figcaption></figcaption></figure>
