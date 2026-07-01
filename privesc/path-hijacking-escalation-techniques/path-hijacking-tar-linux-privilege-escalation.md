---
icon: route
---

# PATH Hijacking (tar) - Linux Privilege Escalation

**Binar Search with SUID Permissions**

```bash
find / -perm -4000 2>/dev/null
```

Outcome: An interesting binary file was found:\
\&#xNAN;**`/usr/bin/pandora_backup`**.

<figure><img src="../../.gitbook/assets/image (974).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (975).png" alt=""><figcaption></figcaption></figure>

**Binary analysis with `ltrace`**

To understand how binary works, we used **`ltrace`** (a system call tracking tool) to observe system calls made by this binary:

```bash
ltrace /usr/bin/pandora_backup
```

This allowed us to find that the binary executed the **`tar`** command without using an absolute path for the executable, which creates a potential vulnerability. In other words, if we modify our **`PATH`** to include a directory containing a malicious executable called `tar`, it would be executed instead of the original.

<figure><img src="../../.gitbook/assets/image (977).png" alt=""><figcaption></figcaption></figure>

**Operation via diversion of PATH**

**Created a malicious `tar` file:** We created a file named `tar` in the `/tmp/` directory with execution permissions **SUID**. This file contains a command to open a bash shell with elevated privileges:

```bash
chmod 4777 /bin/bash
```

**Change of variable `PATH`:** To force the system to use our malicious version of `tar`, we modified the variable `PATH` to prioritise the directory `/tmp/`

```bash
export PATH=/tmp/:$PATH
```

<figure><img src="../../.gitbook/assets/image (978).png" alt=""><figcaption></figcaption></figure>

**Execution of Vulnerable binary:** After modifying the `PATH`, we executed the binary **`pandora_backup`**:

<figure><img src="../../.gitbook/assets/image (979).png" alt=""><figcaption></figcaption></figure>

Thanks to executing our modified version of `tar`, a Bash shell with elevated privileges has been opened, giving us `root` access.
