---
description: Precompute WPA/WPA2 keys in a Pyrit database and test a captured handshake.
icon: database
---

# Pyrit Database Attack Cracking

Pyrit database attacks precompute keys before testing the capture. This makes the final lookup very fast.

The workflow imports password candidates, adds the target ESSID, and generates the required values.

<figure><img src="../../../.gitbook/assets/image (19).png" alt=""><figcaption></figcaption></figure>

### Import password candidates

Import the password list into the Pyrit database:

{% code overflow="wrap" %}
```bash
pyrit -i passwords.txt import_passwords
```
{% endcode %}

### Create the ESSID

Add the target network name:

<figure><img src="../../../.gitbook/assets/image (20).png" alt=""><figcaption></figcaption></figure>

{% code overflow="wrap" %}
```bash
pyrit -e jordan create_essid
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (21).png" alt=""><figcaption></figcaption></figure>

### Precompute the keys

Generate the database values for the imported passwords and ESSID:

{% code overflow="wrap" %}
```bash
pyrit batch
```
{% endcode %}

### Test the capture

Run the database attack against the captured handshake:

{% code overflow="wrap" %}
```bash
pyrit -r Capture-01.cap attack_db
```
{% endcode %}

This test takes 0.0001 seconds. Pyrit checks about 93 million passwords per second.

The precomputed database avoids calculating each password during the final lookup.

<figure><img src="../../../.gitbook/assets/image (23).png" alt=""><figcaption></figcaption></figure>
