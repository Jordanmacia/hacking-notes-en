---
description: Identify a hash and test it with John the Ripper.
icon: key
---

# Recover Network Passwords with John

### Overview

Use this workflow only for hashes and networks you own or are authorized to assess.

John the Ripper tests an authorized WPA/WPA2 handshake hash against a wordlist. It does not recover passwords unless a matching value exists.

Create the `hash` file before continuing. See [extracting-the-handshake-hash-with-aircrack.md](extracting-the-handshake-hash-with-aircrack.md "mention").

### Inspect the hash

Copy the hash from the `hash` file when you need to inspect it:

{% code overflow="wrap" %}
```bash
cat hash | xclip -sel clip
```
{% endcode %}

Use HashID to identify the likely hash format:

{% code overflow="wrap" %}
```bash
hashid 'HASH_________'
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{DA3E7C86-2280-46AB-8BFD-6CA6771F9A99}.png" alt=""><figcaption></figcaption></figure>

### Run the password audit

Use the detected format when John requires one. The first command targets WPA-PSK hashes. The second lets John detect the format automatically.

{% code overflow="wrap" %}
```bash
john --format=wpapsk --wordlist=/usr/share/wordlists/rockyou.txt hash

john --wordlist=/usr/share/wordlists/rockyou.txt hash
```
{% endcode %}

Use an approved wordlist for the assessment. `rockyou.txt` is a common example.

### Review the result

If the password appears in the wordlist, John displays the recovered value:

<figure><img src="../../.gitbook/assets/image (451).png" alt=""><figcaption></figcaption></figure>

Record the result securely. Remove temporary hashes after the authorized assessment.
