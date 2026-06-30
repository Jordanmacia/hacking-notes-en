---
icon: network-wired
description: SMB share enumeration and null-session access with smbclient.
layout:
  description:
    visible: false
---

# smbclient (SMB Tool)

> `smbclient` is a command-line tool for interacting with SMB/CIFS servers. Similar to an FTP client, it allows you to access network shares, navigate directories, transfer files, and list available resources.

### **Shared resources**

To obtain a list of resources available on an SMB server:

```bash
smbclient -L 127.0.0.1 -N
```

<figure><img src="../../.gitbook/assets/image (1645).png" alt=""><figcaption></figcaption></figure>

### **Connect to an SMB share with a null session**

To access an SMB share without providing credentials:

```bash
smbclient //server/share -N
```
