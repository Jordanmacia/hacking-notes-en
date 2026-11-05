---
title: 2049 - NFS
description: Export discovery, mounted files, numeric identities and root-squash checks.
icon: mixer
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: false
  actions:
    visible: true
  anchors:
    visible: true
---

# NFS

<i class="fa-mixer" style="color:green;">:mixer:</i> **2049/TCP**

<details open>

<summary>Exports and RPC services</summary>

{% code title="Discover exports" overflow="wrap" %}
```bash
TARGET=192.0.2.10
EXPORT=/backups
MOUNT=/mnt/nfs-audit

nmap -sV -p 111,2049 --script nfs-showmount "$TARGET"
showmount -e "$TARGET"
```
{% endcode %}

</details>

<details open>

<summary>Mount and inspect</summary>

{% code title="Mount a discovered export read-only" overflow="wrap" %}
```bash
sudo mkdir -p "$MOUNT"
sudo mount -t nfs -o ro,nosuid,nodev,noexec "$TARGET:$EXPORT" "$MOUNT"
ls -lan "$MOUNT"
find "$MOUNT" -maxdepth 2 -type f -readable -print
```
{% endcode %}

{% code title="Alternative: mount the NFSv4 pseudoroot" overflow="wrap" %}
```bash
sudo mount -t nfs -o vers=4,ro,nosuid,nodev,noexec "$TARGET:/" "$MOUNT"
```
{% endcode %}

Use only one mount at a time. NFSv4-only servers can reject showmount; pseudoroot paths may differ from v3 exports.

</details>

<details open>

<summary>Write permissions and root mapping</summary>

{% code title="Check root ownership in an approved writable export" overflow="wrap" %}
```bash
sudo mount -o remount,rw "$MOUNT"
sudo touch "$MOUNT/.nfs-audit-marker"
ls -ln "$MOUNT/.nfs-audit-marker"
sudo rm "$MOUNT/.nfs-audit-marker"
```
{% endcode %}

AUTH\_SYS uses numeric UID/GID. UID 0 ownership suggests unsquashed root for this export; root\_squash maps it to an anonymous identity. Privilege escalation also needs a remote privileged consumer or compatible executable path.

{% code title="Unmount" overflow="wrap" %}
```bash
sudo umount "$MOUNT"
```
{% endcode %}

</details>
