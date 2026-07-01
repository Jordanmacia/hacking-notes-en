---
icon: terminal
---

# Sudo (Mosh-Server) - Linux Privilege Escalation

By checking permissions with the `sudo -l` command, we discover that the user **svcMosh** can run the binary **mosh-server** with admin privileges without providing a password

```bash
sudo -l
```

<figure><img src="../../.gitbook/assets/image (856).png" alt=""><figcaption></figcaption></figure>

> Since you can run **mosh-server** as root, you can use this to connect to **mosh** using **sudo** to run the server as administrator.

The following command will run **mosh-server** with root privileges, then establish a connection with the client **mosh**:

```bash
mosh --server="sudo /usr/bin/mosh-server" localhost
```

This will allow **mosh** to connect to the **mosh-server** server that is running as root on **localhost**. Using this method, you will have privileged access to the machine with administrator rights.

<figure><img src="../../.gitbook/assets/image (857).png" alt=""><figcaption></figcaption></figure>
