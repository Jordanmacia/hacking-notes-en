---
description: Generate a precomputed WPA/WPA2 key database with GenPMK.
icon: database
---

# Creating a Rainbow Table with GenPMK

GenPMK creates a precomputed PMK database from a password list and network name.

Each password produces a key for one specific ESSID. Generating these values beforehand speeds up later lookups.

### Check the tool

{% code overflow="wrap" %}
```bash
genpmk
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (14).png" alt=""><figcaption></figcaption></figure>

### Generate the database

Use the password list and ESSID to create the `dic.genpmk` database:

{% code overflow="wrap" %}
```bash
genpmk -f passwords.txt -s jordan -d dic.genpmk
```
{% endcode %}

The parameters are:

* `-f passwords.txt` imports the password candidates.
* `-s jordan` sets the target network name.
* `-d dic.genpmk` defines the output database.

The generated database can be reused for the same ESSID. It avoids calculating the same keys again.

<figure><img src="../../../.gitbook/assets/image (15).png" alt=""><figcaption></figcaption></figure>
