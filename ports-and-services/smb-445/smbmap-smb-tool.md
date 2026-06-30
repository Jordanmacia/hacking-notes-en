---
icon: network-wired
description: SMB share permission review, recursive listing, file discovery, and file download with SMBMap.
layout:
  description:
    visible: false
---

# SMBMap (SMB Tool)

> SMBMap is a useful tool for interacting with SMB shares and evaluating the permissions and content of available files. It allows you to list files, explore directories, search for specific files and download files of interest. Here are some commonly used commands:

### List files with a null session

To list files available on an SMB host without authentication:

```bash
smbmap -H <ip> -u 'null'
smbmap -H <ip> -u none
```

<figure><img src="../../.gitbook/assets/image (1621).png" alt=""><figcaption></figcaption></figure>

### List permissions

To get an overview of permissions on a host:

```bash
smbmap -H <ip>
```

<figure><img src="../../.gitbook/assets/image (1646).png" alt=""><figcaption></figcaption></figure>

### Search for specific files

To explore directories and search for specific files:

```bash
smbmap -H <ip> -r <directory>
```

<figure><img src="../../.gitbook/assets/image (1647).png" alt=""><figcaption></figcaption></figure>

### Download files

To download relevant files, such as `Groups.xml`, which may contain sensitive information:

```bash
smbmap -H <ip> --download <path_to_file>/Groups.xml
```

```bash
smbmap -H 10.10.10.100 --download Replication/active.htb/Policies/{31B2F340-016D-11D2-945F-00C04FB984F9}/MACHINE/Preferences/Groups/Groups.xml
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/image (1649).png" alt=""><figcaption></figcaption></figure></div>
