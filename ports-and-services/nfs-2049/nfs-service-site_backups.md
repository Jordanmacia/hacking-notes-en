---
icon: floppy-disk
description: NFS export enumeration and site_backups mount review for Umbraco configuration and credential discovery.
layout:
  description:
    visible: false
---

# NFS Service - site_backups

List exported shares with `showmount`:

```bash
showmount -e 10.10.10.180
```

The `/site_backups` export is visible to everyone.

<figure><img src="../../.gitbook/assets/image (1275).png" alt="" width="563"><figcaption></figcaption></figure>

To access this export, create a directory and mount it locally:

```bash
mkdir /mnt/mounted_files

mount -t nfs 10.10.10.180:/site_backups /mnt/mounted_files
```

<figure><img src="../../.gitbook/assets/image (1276).png" alt=""><figcaption></figcaption></figure>

Use `tree` to list the mounted directory structure:

```
tree -L 2
```

The mount contains a `.config` configuration directory and an `sdf` file from the Umbraco database used by the CMS on port 80.

<figure><img src="../../.gitbook/assets/image (1278).png" alt=""><figcaption></figcaption></figure>

The `.conf` file contains nothing interesting, and `umbraco.sdf` is a binary file.

<figure><img src="../../.gitbook/assets/image (1279).png" alt=""><figcaption></figcaption></figure>

Use `strings` to extract readable characters and save them for detailed analysis:

```bash
strings Umbraco.sdf > /home/jordan/Desktop/htb/remote/content/output
```

The output reveals the password `admin` and the user `smith`.

<figure><img src="../../.gitbook/assets/image (1281).png" alt=""><figcaption></figcaption></figure>
