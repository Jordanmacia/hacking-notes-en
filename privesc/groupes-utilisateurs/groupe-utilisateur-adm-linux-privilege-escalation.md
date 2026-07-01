---
icon: users
---

# User Group (adm) - Linux Privilege Escalation

> The adm group usually has permissions to access system logs in the /var/log directory and other resources related to system administration.

With **find** we search for all server logs:

```bash
find /var/log -group adm 2>/dev/null
```

<figure><img src="../../.gitbook/assets/Pasted image 20231127224142.png" alt=""><figcaption></figcaption></figure>

We find that we have access to newspapers, for example, from**apache2**:

<figure><img src="../../.gitbook/assets/Pasted image 20231127224031.png" alt=""><figcaption></figcaption></figure>

Souvent, ces documents peuvent contenir des **informations confidentielles** :

<figure><img src="../../.gitbook/assets/Pasted image 20231127224359.png" alt=""><figcaption></figcaption></figure>
