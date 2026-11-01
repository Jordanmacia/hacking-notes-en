---
title: "SMB & RPC Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Map anonymous and authenticated access, inspect shares and directory data, then evaluate execution or relay prerequisites separately."
icon: network-wired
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
# SMB & RPC

**Default ports:** 445/TCP SMB; 139/TCP legacy transport; 135/TCP RPC endpoint mapper plus dynamic RPC ports

Map anonymous and authenticated access, inspect shares and directory data, then evaluate execution or relay prerequisites separately.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
DOMAIN=LAB
USER=analyst
SHARE=Reports
read -rsp 'Password: ' PASS; printf '\n'
```
{% endcode %}


{% code title="Identify SMB dialects and signing policy" overflow="wrap" %}
```bash
nmap -sV -p 139,445 --script smb-protocols,smb2-security-mode "$TARGET"
```
{% endcode %}


<details open>

<summary>Anonymous, guest and authenticated shares</summary>

{% code title="Test an explicitly empty identity and list shares" overflow="wrap" %}
```bash
smbclient -L "$TARGET" -U '%' -N
```
{% endcode %}


{% code title="Test the guest account separately" overflow="wrap" %}
```bash
smbclient -L "$TARGET" -U 'guest%' -N
```
{% endcode %}


An empty identity, an unknown user mapped to guest and a real guest login are different cases. A successful session does not imply that a share can be listed or read.

{% code title="Enumerate share access with a known domain account" overflow="wrap" %}
```bash
nxc smb "$TARGET" -d "$DOMAIN" -u "$USER" -p "$PASS" --shares
```
{% endcode %}


{% code title="Browse and retrieve a selected file; password is prompted" overflow="wrap" %}
```bash
smbclient "//$TARGET/$SHARE" -U "$DOMAIN/$USER" -c 'ls; get report.txt'
```
{% endcode %}


Use targeted downloads rather than recursively copying every share. Search SYSVOL and backups for exposed configuration, scripts or credential artifacts; encryption formats such as GPP cpassword need their own decoding step.

</details>

<details open>

<summary>RPC users, groups and password policy</summary>

{% code title="Query domain information with rpcclient" overflow="wrap" %}
```bash
rpcclient -U "$DOMAIN/$USER" "$TARGET" -c 'enumdomusers; enumdomgroups; getdompwinfo'
```
{% endcode %}


{% code title="Enumerate users and resolve RIDs where permitted" overflow="wrap" %}
```bash
nxc smb "$TARGET" -d "$DOMAIN" -u "$USER" -p "$PASS" --users
nxc smb "$TARGET" -d "$DOMAIN" -u "$USER" -p "$PASS" --rid-brute
```
{% endcode %}


RID cycling resolves numeric identities; it does not guess passwords. `rpcclient` commonly reaches RPC over SMB named pipes, so port 135 is not a prerequisite for every RPC operation.

</details>

<details open>

<summary>Remote execution and vulnerability prerequisites</summary>

{% code title="Use an NT hash for SMB access" overflow="wrap" %}
```bash
nxc smb "$TARGET" -d "$DOMAIN" -u "$USER" -H 'NT_HASH' --shares
```
{% endcode %}


{% code title="Execute through a temporary service when administrative access permits it" overflow="wrap" %}
```bash
impacket-psexec "$DOMAIN/$USER@$TARGET" whoami
```
{% endcode %}


PsExec requires suitable administrative share and Service Control Manager access and creates a service. A normal authenticated SMB account is insufficient. Local credentials may require `--local-auth` in NetExec.

{% code title="Check MS17-010 on a relevant legacy Windows host" overflow="wrap" %}
```bash
nmap -p 445 --script smb-vuln-ms17-010 "$TARGET"
```
{% endcode %}


SMBv1 support is not proof of MS17-010. Signing not required is one relay prerequisite, not proof that a usable authentication source and privileged relay path exist. Continue relay analysis in Active Directory.

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| STATUS_LOGON_FAILURE | Check domain versus local authentication, password handling and account state. |
| STATUS_ACCESS_DENIED | Distinguish valid authentication from missing share, file, RPC or administrative permissions. |
| Server rejects legacy dialects | Use supported dialects; do not force SMBv1 across the whole assessment. |

## References and next steps

- [Samba smbclient](https://www.samba.org/samba/docs/current/man-html/smbclient.1.html)
- [NetExec share permissions](https://www.netexec.wiki/smb-protocol/enumeration/enumerate-shares-and-access)
- [Impacket PsExec](https://github.com/fortra/impacket/blob/master/examples/psexec.py)
- [Nmap signing policy](https://nmap.org/nsedoc/scripts/smb2-security-mode.html)
- [Nmap MS17-010 check](https://nmap.org/nsedoc/scripts/smb-vuln-ms17-010.html)
- [User descriptions and shares: Cicada](../hackthebox/windows-easy/cicada-hackthebox-writeup.md)
- [SYSVOL and Kerberoasting: Active](../hackthebox/windows-easy/active-hackthebox-writeup.md)
- [AD lateral movement](../active-directory/lateral-movement/README.md)
- [File transfer methods](../cheat-sheets/post-exploitation.md)
