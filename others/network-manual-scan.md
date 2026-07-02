---
description: >-
  Manual network scanning notes for host discovery, port checks, banner grabbing, service
  validation, and quick enumeration without heavy scanners.
icon: magnifying-glass
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Manual Network Scanning

{% hint style="info" %}
This document details manual network scanning techniques without automated tools like Nmap. You will learn to use simple and effective commands (like `/dev/tcp`, `ping`, `netcat`, etc.) to identify active hosts, check for open ports, and diagnose services on a network. Ideal for understanding the basics of network diagnostics and customizing your analyzes according to your needs.
{% endhint %}

## Specific port (HTTP - port 80)

```bash
echo '' > /dev/tcp/192.168.1.1/80 && echo "[+] HTTP Open" || echo "[-] HTTP Closed"
```

## Plusieurs ports (SSH, HTTP, HTTPS)

A simple command to test a list of ports:

```bash
for port in 22 80 443; do
  echo '' > /dev/tcp/192.168.1.1/$port && echo "[+] Port $port Open" || echo "[-] Port $port Closed"
done
```

## Liste d'IP et d'un port unique

To check if a given port (for example, 22) is open on multiple IPs:

```bash
for ip in 192.168.1.1 192.168.1.2 192.168.1.3; do
  echo '' > /dev/tcp/$ip/22 && echo "[+] SSH Open on $ip" || echo "[-] SSH Closed on $ip"
done
```

## Loop to scan a range of ports

To scan a machine's ports over a specific range:

```bash
for port in {20..30}; do
  echo '' > /dev/tcp/192.168.1.1/$port && echo "[+] Port $port Open" || echo "[-] Port $port Closed"
done
```

## Service over multiple IPs and ports

To test a set of IPs and multiple ports:

```bash
for ip in 192.168.1.1 192.168.1.2; do
  for port in 80 443 8080; do
    echo '' > /dev/tcp/$ip/$port && echo "[+] $ip:$port Open" || echo "[-] $ip:$port Closed"
  done
done
```

## Advanced script to diagnose a network

Create a small script to scan ports on a target and save the results to a file:

```bash
#!/bin/bash

target="192.168.1.1"
output="scan_results.txt"

echo "Scanning $target..." > $output
for port in {1..1024}; do
  if echo '' > /dev/tcp/$target/$port 2>/dev/null; then
    echo "[+] Port $port Open" | tee -a $output
  else
    echo "[-] Port $port Closed" >> $output
  fi
done
echo "Scan completed. Results saved in $output."
```
