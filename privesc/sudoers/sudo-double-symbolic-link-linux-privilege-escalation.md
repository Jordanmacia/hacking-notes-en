---
icon: terminal
---

# Sudo (double symbolic link) - Linux Privilege Escalation

### SUDO - Clean\_synLink.sh

We are looking for a vulnerability that allows for privilege escalation. We discover a file with SUID permissions.

<figure><img src="../../.gitbook/assets/image (2615).png" alt=""><figcaption></figcaption></figure>

#### **Analyse du Script de Nettoyage de Symlink**

> We analyze a script called `clean_symlink.sh`, which checks if the file provided as an argument is a symlink pointing to a `.png` file. If the symlink points to a critical file, the script deletes it. Otherwise, it moves the symlink to the `/var/quarantined/` directory. If the environment variable `CHECK_CONTENT` is set to `true`, the script attempts to read the contents of the file.

Here is the command to create the symlinks needed for operation:

```bash
ln -s /root/root.txt flag.txt
ln -s /home/bob/flag.txt flag.png
```

Then we run the script with the following command to get the root flag:

```bash
sudo CHECK_CONTENT=true /usr/bin/bash /opt/ghost/clean_symlink.sh /home/bob/flag.png 
```

We thus obtain the flag `root.txt`.

<figure><img src="../../.gitbook/assets/image (2616).png" alt=""><figcaption></figcaption></figure>
