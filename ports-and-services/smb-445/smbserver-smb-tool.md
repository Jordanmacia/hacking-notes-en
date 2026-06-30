---
icon: network-wired
description: Creating a temporary SMB file share with smbserver.py for file transfer during penetration tests.
layout:
  description:
    visible: false
---

# SMBServer (SMB Tool)

> **SMB (Server Message Block)** is a file sharing protocol used primarily in Windows networks. It allows a client to access files, printers, and other resources on a server. `smbserver` creates an SMB server on a machine and exposes local directories over the network. This is useful for SMB configuration testing and controlled security assessments.

### SMB File Sharing

```bash
smbserver.py share $(pwd) -smb2support
```

* **`share`**: SMB share name.
* **`$(pwd)`**: Current directory that you wish to share.
* **`-smb2support`**: Option to enable support for SMB2 (enhanced version of the SMB protocol).

### **Access the SMB share**

Once the SMB server is launched, you can access your share from another device using the following address:

```bash
\\10.10.10.10\share\file
```
