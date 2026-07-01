---
icon: terminal
---

# Sudo (su) - Linux Privilege Escalation

**Sudo Group:** By checking the user groups, we find that the user "pi" belongs to the sudo group. Since we already know his password, we can get root privileges.

```bash
id
```

<figure><img src="../../.gitbook/assets/image (991).png" alt=""><figcaption></figcaption></figure>

Then we run `sudo su` and enter the user password "pi":

```bash
sudo su
```
