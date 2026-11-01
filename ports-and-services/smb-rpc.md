---
title: "135/139/445 - SMB & RPC"
description: "SMB dialects, share permissions, RPC users and groups, credential access and remote execution."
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

# 135/139/445 - SMB & RPC

<p><i class="fa-network-wired" style="color:violet;">:network-wired:</i> <strong>135 / 139 / 445 TCP</strong></p>

<details open>

<summary>Discovery and signing</summary>

{% code title="Identify SMB dialects and signing requirements" overflow="wrap" %}
```bash
TARGET=192.0.2.10
DOMAIN=LAB
USER=analyst

nmap -sV -p 139,445 --script smb-protocols,smb2-security-mode "$TARGET"
```
{% endcode %}

</details>

<details open>

<summary>Anonymous and authenticated shares</summary>

{% code title="List shares with an empty identity" overflow="wrap" %}
```bash
smbclient -L "$TARGET" -U '%' -N
```
{% endcode %}

{% code title="Test guest access separately" overflow="wrap" %}
```bash
smbclient -L "$TARGET" -U 'guest%' -N
```
{% endcode %}

{% code title="List effective share permissions" overflow="wrap" %}
```bash
read -rsp 'Password: ' PASS; printf '\n'
nxc smb "$TARGET" -d "$DOMAIN" -u "$USER" -p "$PASS" --shares
```
{% endcode %}

{% code title="Browse a share and retrieve one file" overflow="wrap" %}
```bash
smbclient "//$TARGET/Reports" -U "$DOMAIN/$USER" -c 'ls; get report.txt'
```
{% endcode %}

</details>

<details open>

<summary>Users, groups and account policy</summary>

{% code title="Query RPC users, groups and password policy" overflow="wrap" %}
```bash
rpcclient -U "$DOMAIN/$USER" "$TARGET" -c 'enumdomusers; enumdomgroups; getdompwinfo'
```
{% endcode %}

{% code title="Resolve domain identities by RID" overflow="wrap" %}
```bash
nxc smb "$TARGET" -d "$DOMAIN" -u "$USER" -p "$PASS" --rid-brute
```
{% endcode %}

RPC over SMB named pipes can work without port 135. RID cycling resolves identities; it does not guess passwords.

</details>

<details open>

<summary>NT hashes and remote execution</summary>

{% code title="Authenticate with an NT hash" overflow="wrap" %}
```bash
nxc smb "$TARGET" -d "$DOMAIN" -u "$USER" -H 'NT_HASH' --shares
```
{% endcode %}

{% code title="Execute a command through a temporary service" overflow="wrap" %}
```bash
impacket-psexec "$DOMAIN/$USER@$TARGET" whoami
```
{% endcode %}

PsExec needs administrative-share and Service Control Manager access. For local NetExec accounts, use `--local-auth`. Signing not required is only one NTLM relay prerequisite.

</details>
