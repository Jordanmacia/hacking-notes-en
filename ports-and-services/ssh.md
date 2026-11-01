---
title: "SSH Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Check the SSH service, use recovered credentials or keys, and reach internal services through a controlled tunnel."
icon: terminal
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
# SSH

**Default ports:** 22/TCP; configurable

Check the SSH service, use recovered credentials or keys, and reach internal services through a controlled tunnel.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
PORT=22
USER=analyst
```
{% endcode %}


{% code title="Identify SSH and enumerate host keys" overflow="wrap" %}
```bash
nmap -sV -p "$PORT" --script ssh-hostkey "$TARGET"
```
{% endcode %}


<details open>

<summary>Authentication and recovered keys</summary>

{% code title="Connect with a password prompt" overflow="wrap" %}
```bash
ssh -p "$PORT" "$USER@$TARGET"
```
{% endcode %}


{% code title="Use one private key without offering other agent keys" overflow="wrap" %}
```bash
chmod 600 id_rsa
ssh -p "$PORT" -i ./id_rsa -o IdentitiesOnly=yes "$USER@$TARGET"
```
{% endcode %}


{% code title="Inspect authentication methods for a known username" overflow="wrap" %}
```bash
nmap -p "$PORT" --script ssh-auth-methods --script-args "ssh.user=$USER" "$TARGET"
```
{% endcode %}


The method probe starts an authentication exchange. Supported methods do not prove that the username exists. Verify an unfamiliar host-key fingerprint before trusting it.

</details>

<details open>

<summary>Files and internal services</summary>

{% code title="Download a file over SSH" overflow="wrap" %}
```bash
scp -P "$PORT" -i ./id_rsa "$USER@$TARGET:/tmp/report.txt" ./report.txt
```
{% endcode %}


{% code title="Forward a remote loopback-only database to local port 15432" overflow="wrap" %}
```bash
ssh -N -p "$PORT" -L 127.0.0.1:15432:127.0.0.1:5432 "$USER@$TARGET"
```
{% endcode %}


{% code title="Create a local SOCKS proxy" overflow="wrap" %}
```bash
ssh -N -p "$PORT" -D 127.0.0.1:1080 "$USER@$TARGET"
```
{% endcode %}


Keep the tunnel process running; close it when finished. The forwarding destination is resolved and contacted from the SSH server. SOCKS clients must support remote DNS or use known destination IPs.

</details>

<details open>

<summary>Credential testing and legacy findings</summary>

{% code title="Test one username with a bounded password list" overflow="wrap" %}
```bash
hydra -l "$USER" -P passwords.txt -s "$PORT" -t 2 -f "$TARGET" ssh
```
{% endcode %}


Check the attempt budget and account policy first. Treat an old OpenSSH banner as a research lead: distribution backports and configuration affect applicability. Key generation alone does not grant access; installing a key requires an existing write path to the correct account.

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| Permission denied (publickey) | Verify username, key format, file permissions, and whether the key belongs to that account. |
| Tunnel connects, service does not | Check the destination from the remote host and server forwarding policy. |
| No matching algorithm | Inspect `ssh -vv` output; enable a specific legacy algorithm only for the affected host when justified. |

## References and next steps

- [OpenSSH client manual](https://man.openbsd.org/ssh)
- [Nmap authentication-method probe](https://nmap.org/nsedoc/scripts/ssh-auth-methods.html)
- [Recovered SSH key: Traverxec](../hackthebox/linux-easy/traverxec-hackthebox-writeup.md)
- [More forwarding patterns](../cheat-sheets/pivoting-port-forwarding.md)
