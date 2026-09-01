---
description: Use Cowpatty with a precomputed GenPMK database and captured handshake.
icon: database
---

# Cowpatty Cracking Against a Rainbow Table

After creating a GenPMK database, Cowpatty can use it to check a captured handshake.

The database and capture must use the same network name. Here, the ESSID is `jordan`.

### Run the lookup

Use the precomputed `dic.genpmk` database with the capture:

{% code overflow="wrap" %}
```bash
cowpatty -d dic.genpmk -r Capture-01.cap -s jordan
```
{% endcode %}

The parameters are:

* `-d dic.genpmk` selects the GenPMK database.
* `-r Capture-01.cap` provides the captured handshake.
* `-s jordan` sets the target network name.

Cowpatty finds the password in less than 0.03 seconds. The lookup rate is 445,106 passwords per second.

Precomputed values make the lookup much faster. They avoid recalculating every candidate during this step.

<figure><img src="../../../.gitbook/assets/image (16).png" alt=""><figcaption></figcaption></figure>
