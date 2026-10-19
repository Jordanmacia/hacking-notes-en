---
title: "Pivoting and Port Forwarding Cheat Sheet: SSH, SOCKS and Tunnels"
description: >-
  Network pivoting commands for SSH forwards, SOCKS, Ligolo-ng, TCP relays, proxychains, sshuttle, Plink and Windows portproxy mappings.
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
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Pivoting and Port Forwarding Cheat Sheet: SSH, SOCKS and Tunnels

## Pivoting & Port Forwarding — Cheat Sheet

{% hint style="info" %}
**What is Pivoting & Port Forwarding?**

Port forwarding carries traffic through a reachable intermediate host. Local forwards listen on your machine, remote forwards listen on the SSH server, and dynamic forwards provide a SOCKS proxy for multiple destinations.
{% endhint %}

<details open>

<summary>SSH Local Forward (-L)</summary>

The listener is on the SSH client; INTERNAL_HOST is reached by the SSH server. A destination of 127.0.0.1 means that server's loopback. Use high local ports unless privileged binding is intended; -f backgrounds SSH after authentication. Explicitly choose a non-loopback bind only when sharing the listener.

{% code title="Local loopback listener into an internal service" overflow="wrap" %}
```bash
ssh -N -L 127.0.0.1:LOCAL_PORT:INTERNAL_HOST:INTERNAL_PORT USER@PIVOT
```
{% endcode %}

{% code title="Several forwarded services over one SSH connection" overflow="wrap" %}
```bash
ssh -N -L 127.0.0.1:8443:INTERNAL_HOST:443 -L 127.0.0.1:15985:INTERNAL_HOST:5985 USER@PIVOT
```
{% endcode %}

{% code title="Use a forwarded SMB service" overflow="wrap" %}
```bash
smbclient -L //127.0.0.1 -p LOCAL_PORT -U USER
```
{% endcode %}

</details>

<details open>

<summary>SSH Remote Forward (-R)</summary>

The listener is on the SSH server; DESTINATION is reached by the SSH client. For an SSH callback use DESTINATION=127.0.0.1 and DESTINATION_PORT=22. Reverse dynamic SOCKS requires compatible OpenSSH. GatewayPorts is an sshd_config setting on the server for non-loopback remote listeners; it does not control local -L/-D binds.

{% code title="Remote loopback TCP listener" overflow="wrap" %}
```bash
ssh -N -R 127.0.0.1:REMOTE_PORT:DESTINATION:DESTINATION_PORT USER@SERVER
```
{% endcode %}

{% code title="OpenSSH reverse dynamic SOCKS" overflow="wrap" %}
```bash
ssh -N -R 127.0.0.1:1080 USER@SERVER
```
{% endcode %}

{% code title="Server setting for explicitly selected non-loopback remote binds" overflow="wrap" %}
```text
GatewayPorts clientspecified
```
{% endcode %}

</details>

<details open>

<summary>SSH Dynamic / SOCKS (-D)</summary>

The client listens locally; connections leave from PIVOT. Select the SOCKS listener in proxy-aware tools or a dedicated proxychains configuration.

{% code title="Local dynamic SOCKS listener" overflow="wrap" %}
```bash
ssh -N -D 127.0.0.1:1080 USER@PIVOT
```
{% endcode %}

{% code title="Reach the pivot through a jump host" overflow="wrap" %}
```bash
ssh -N -D 127.0.0.1:1080 -J USER@JUMP USER@PIVOT
```
{% endcode %}

{% code title="Resolve the destination name on the proxy side" overflow="wrap" %}
```bash
curl --socks5-hostname 127.0.0.1:1080 http://INTERNAL_HOST/
```
{% endcode %}

</details>

<details open>

<summary>Ligolo-ng (TUN Interface)</summary>

Operator shell and proxy console commands are separate. Match proxy/agent versions; these examples use manual interface creation and the modern tunnel_start command. INTERNAL_SUBNET is a CIDR. Ligolo-ng proxies connections, not arbitrary raw packets: prefer TCP-connect scanning where applicable rather than assuming SYN scanning works.

{% code title="Operator Linux shell: create and enable the interface" overflow="wrap" %}
```bash
sudo ip tuntap add user "$USER" mode tun ligolo
sudo ip link set ligolo up
```
{% endcode %}

{% code title="Operator shell: start the proxy" overflow="wrap" %}
```bash
./proxy -selfcert -laddr 0.0.0.0:11601
```
{% endcode %}

{% code title="Proxy console: obtain the certificate fingerprint" overflow="wrap" %}
```text
certificate_fingerprint
```
{% endcode %}

{% code title="Agent host: connect with the verified fingerprint" overflow="wrap" %}
```bash
./agent -connect OPERATOR:11601 -accept-fingerprint FINGERPRINT
```
{% endcode %}

{% code title="Proxy console: choose the agent, then start tunneling" overflow="wrap" %}
```text
session
ifconfig
tunnel_start --tun ligolo
```
{% endcode %}

{% code title="Operator shell: route an internal network" overflow="wrap" %}
```bash
sudo ip route add INTERNAL_SUBNET dev ligolo
```
{% endcode %}

{% code title="Selected agent console: relay a listener back to the operator" overflow="wrap" %}
```text
listener_add --addr 0.0.0.0:1234 --to 127.0.0.1:4444
```
{% endcode %}

{% code title="Operator shell: route the special agent-loopback address" overflow="wrap" %}
```bash
sudo ip route add 240.0.0.1/32 dev ligolo
```
{% endcode %}

</details>

<details open>

<summary>TCP Relays</summary>

Bind explicitly when other hosts must connect. Source and destination must differ to avoid a relay loop. The FIFO fallback handles one connection; Netcat listen flags vary by implementation. Meterpreter routing remains in [Metasploit](metasploit.md).

{% code title="Local TCP listener into an internal service" overflow="wrap" %}
```bash
socat TCP-LISTEN:8080,bind=127.0.0.1,fork,reuseaddr TCP:INTERNAL_HOST:80
```
{% endcode %}

{% code title="Relay into a verified TLS connection" overflow="wrap" %}
```bash
socat TCP-LISTEN:8443,bind=127.0.0.1,fork,reuseaddr OPENSSL:TLS_HOST:443,cafile=ca.pem
```
{% endcode %}

{% code title="Bridge one fixed destination through SOCKS4A" overflow="wrap" %}
```bash
socat TCP-LISTEN:8080,bind=127.0.0.1,fork SOCKS4A:127.0.0.1:INTERNAL_HOST:80,socksport=1080
```
{% endcode %}

{% code title="Netcat FIFO relay; choose an unused temporary path" overflow="wrap" %}
```bash
mkfifo /tmp/relay.pipe
nc -lvp 8080 < /tmp/relay.pipe | nc INTERNAL_HOST 80 > /tmp/relay.pipe
rm -f /tmp/relay.pipe
```
{% endcode %}

</details>

<details open>

<summary>Proxychains &amp; Other Helpers</summary>

Save the configuration as pivot.conf. Replace strict_chain with dynamic_chain only to skip unavailable proxies; do not enable both. Proxychains handles supported TCP connections, not raw-packet or ICMP scans. Windows portproxy needs administrative rights and IP Helper; it forwards TCP only.

{% code title="Dedicated SOCKS proxy configuration" overflow="wrap" %}
```text
strict_chain
proxy_dns
[ProxyList]
socks5 127.0.0.1 1080
```
{% endcode %}

{% code title="TCP-connect scan through the selected proxy" overflow="wrap" %}
```text
proxychains4 -f ./pivot.conf nmap -sT -Pn -n INTERNAL_SUBNET
```
{% endcode %}

{% code title="sshuttle subnet routing; Python is needed on the pivot" overflow="wrap" %}
```bash
sshuttle -r USER@PIVOT INTERNAL_SUBNET
```
{% endcode %}

{% code title="PuTTY Plink: concrete remote TCP forward" overflow="wrap" %}
```batch
plink.exe -ssh -N -R 127.0.0.1:2222:127.0.0.1:22 USER@SERVER
```
{% endcode %}

{% code title="Windows portproxy: add, inspect and remove only this mapping" overflow="wrap" %}
```batch
netsh interface portproxy add v4tov4 listenaddress=127.0.0.1 listenport=13389 connectaddress=INTERNAL_HOST connectport=3389
netsh interface portproxy show all
netsh interface portproxy delete v4tov4 listenaddress=127.0.0.1 listenport=13389
```
{% endcode %}

</details>

Chisel tunnels: [Chisel](chisel.md). Connection payloads: [Reverse Shells](reverse-shells.md). WinRM authentication: [WinRM credentials](../ports-and-services/winrm-5986/evil-winrm-credentials.md). References: [OpenSSH](https://man.openbsd.org/ssh), [Ligolo-ng](https://docs.ligolo.ng/Quickstart/).
