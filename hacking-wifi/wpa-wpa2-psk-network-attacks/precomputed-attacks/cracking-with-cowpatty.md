---
description: Test WPA/WPA2 password candidates against a capture with Cowpatty.
icon: key
---

# Cracking with Cowpatty

Cowpatty is installed by default in Parrot. It can test password lists against captured handshakes.

### Check the tool

{% code overflow="wrap" %}
```bash
cowpatty
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (6) (1) (1).png" alt=""><figcaption></figcaption></figure>

### Run the test

Provide the capture file, password list, and network name. The target password is `92212345`. The list contains 500,000 candidates.

{% code overflow="wrap" %}
```bash
cowpatty -r Capture-01.cap -f passwords.txt -s jordan
```
{% endcode %}

Cowpatty tests about 10,000 passwords per second in this run.

<figure><img src="../../../.gitbook/assets/image (7).png" alt=""><figcaption></figcaption></figure>
