---
description: Test an authorized WPA/WPA2 capture against a password wordlist.
icon: key
---

# Recover Network Passwords with Aircrack-ng

### Overview

Use this workflow only for networks you own or are authorized to assess.

Aircrack-ng tests a WPA/WPA2 capture against a password wordlist. It recovers a passphrase only when the wordlist contains a match.

Confirm that the capture includes a valid handshake before running the audit.

### Run the password audit

Provide the capture file and an approved wordlist:

{% code overflow="wrap" %}
```bash
aircrack-ng -w /usr/share/wordlists/rockyou.txt CAPTURE-01.cap
```
{% endcode %}

Replace `CAPTURE-01.cap` with your capture filename. `rockyou.txt` is a common example wordlist.

### Review the result

Aircrack-ng displays the recovered key when it finds a matching wordlist entry:

<figure><img src="../../.gitbook/assets/image (452).png" alt=""><figcaption></figcaption></figure>

Record the result securely. Remove temporary captures after the authorized assessment.
