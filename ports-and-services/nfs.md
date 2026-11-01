---
title: "NFS Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Discover exported paths, mount only the required export, and inspect file permissions and UID mapping before considering privilege escalation."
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

**Default ports:** 2049/TCP; NFSv3 often also needs 111/TCP/UDP and mountd ports; NFSv4 can use 2049 directly

Discover exported paths, mount only the required export, and inspect file permissions and UID mapping before considering privilege escalation.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
EXPORT=/backups
MOUNT=/mnt/nfs-audit
```
{% endcode %}


{% code title="Identify RPC/NFS and list advertised exports" overflow="wrap" %}
```bash
nmap -sV -p 111,2049 --script nfs-showmount "$TARGET"
showmount -e "$TARGET"
```
{% endcode %}


<details open>

<summary>Mount and inspect an export</summary>

{% code title="Mount a discovered export read-only" overflow="wrap" %}
```bash
sudo mkdir -p "$MOUNT"
sudo mount -t nfs -o ro,nosuid,nodev,noexec "$TARGET:$EXPORT" "$MOUNT"
ls -lan "$MOUNT"
find "$MOUNT" -maxdepth 2 -type f -readable -print
```
{% endcode %}


Inspect a small set of relevant backups and configuration files. `showmount` queries the older mount service; failure does not rule out an NFSv4-only server.

{% code title="Mount the NFSv4 pseudoroot when the server supports it" overflow="wrap" %}
```bash
sudo mount -t nfs -o vers=4,ro,nosuid,nodev,noexec "$TARGET:/" "$MOUNT"
```
{% endcode %}


Use this as an alternative to the previous mount, after unmounting it. Paths visible under the v4 pseudoroot may differ from advertised v3 export paths.

</details>

<details open>

<summary>UID mapping, writes and root squashing</summary>

For AUTH_SYS exports, access often depends on numeric UID/GID. Matching a local username is insufficient; Kerberos-secured exports use a different authentication model. A readable export is not automatically writable.

{% code title="Test root ownership in an approved writable directory" overflow="wrap" %}
```bash
sudo mount -o remount,rw "$MOUNT"
sudo touch "$MOUNT/.nfs-audit-marker"
ls -ln "$MOUNT/.nfs-audit-marker"
sudo rm "$MOUNT/.nfs-audit-marker"
```
{% endcode %}


Use the marker check only where a write is permitted. Root-owned output suggests unsquashed UID 0 for that export and security flavor. `root_squash` commonly maps it to an anonymous identity. A writable unsquashed export can let local root modify files trusted by remote privileged processes; SUID escalation additionally depends on target mount options and executable compatibility.

</details>

<details open>

<summary>Finish the session</summary>

{% code title="Unmount after inspection" overflow="wrap" %}
```bash
sudo umount "$MOUNT"
```
{% endcode %}


Do not leave privileged or test files on the export. Local `nosuid` and `noexec` protect the assessment mount; they do not describe the target host's own mount policy.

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
