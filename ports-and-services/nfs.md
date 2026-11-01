---
title: "NFS Cheat Sheet: Exports, Mounts and Root Squashing"
description: "NFS export discovery, read-only mounts, UID mapping, write permissions and root-squash checks."
icon: folder-tree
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
  tags:
    visible: false
---
# NFS

<p><i class="fa-folder-tree" style="color:green;">:folder-tree:</i> <strong>2049/TCP</strong></p>

**Port details:** 2049/TCP; NFSv3 often also needs 111/TCP/UDP and mountd ports; NFSv4 can use 2049 directly

## Quick start

{% code title="Identify RPC/NFS and list advertised exports" overflow="wrap" %}
```bash
TARGET=192.0.2.10
EXPORT=/backups
MOUNT=/mnt/nfs-audit

nmap -sV -p 111,2049 --script nfs-showmount "$TARGET"
showmount -e "$TARGET"
```
{% endcode %}


<details open>

<summary>Mount and inspect an export</summary>

Inspect relevant backups and configuration files. NFSv4-only deployments can reject showmount. The v4 pseudoroot mount is an alternative: unmount the previous mount first; exported paths may differ.

{% code title="Mount a discovered export read-only" overflow="wrap" %}
```bash
sudo mkdir -p "$MOUNT"
sudo mount -t nfs -o ro,nosuid,nodev,noexec "$TARGET:$EXPORT" "$MOUNT"
ls -lan "$MOUNT"
find "$MOUNT" -maxdepth 2 -type f -readable -print
```
{% endcode %}

{% code title="Mount the NFSv4 pseudoroot when the server supports it" overflow="wrap" %}
```bash
sudo mount -t nfs -o vers=4,ro,nosuid,nodev,noexec "$TARGET:/" "$MOUNT"
```
{% endcode %}

</details>

<details open>

<summary>UID mapping, writes and root squashing</summary>

AUTH_SYS commonly uses numeric UID/GID, not username spelling. Kerberos-secured exports differ. Run the write marker only in a permitted directory. UID 0 ownership suggests unsquashed root for that export; root_squash maps it to an anonymous identity. Escalation also depends on remote privileged file use or executable/SUID compatibility.

{% code title="Test root ownership in an approved writable directory" overflow="wrap" %}
```bash
sudo mount -o remount,rw "$MOUNT"
sudo touch "$MOUNT/.nfs-audit-marker"
ls -ln "$MOUNT/.nfs-audit-marker"
sudo rm "$MOUNT/.nfs-audit-marker"
```
{% endcode %}

</details>

<details open>

<summary>Finish the session</summary>

Remove test files and unmount. Local nosuid/noexec settings protect this mount; the target host may use different settings.

{% code title="Unmount after inspection" overflow="wrap" %}
```bash
sudo umount "$MOUNT"
```
{% endcode %}

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| showmount fails but 2049 responds | Consider NFSv4-only service, mountd filtering or an RPC transport mismatch. |
| Permission denied after mounting | Check export client restrictions, numeric identity, directory traversal permissions and security flavor. |
| Write fails after remount | The server export may be read-only or the mapped identity may lack permission. |

## References and next steps

- [Nmap export discovery](https://nmap.org/nsedoc/scripts/nfs-showmount.html)
- [Linux NFS export options](https://man7.org/linux/man-pages/man5/exports.5.html)
- [Linux showmount limitations](https://man7.org/linux/man-pages/man8/showmount.8.html)
- [Backup exposure: Remote](../hackthebox/windows-easy/remote-hackthebox-writeup.md)
- [Linux privilege escalation](../privesc/nfs-shares/README.md)
