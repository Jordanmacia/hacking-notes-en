---
icon: network-wired
description: >-
  Port and service enumeration notes for penetration testing, including FTP,
  SSH, SMB, Kerberos, LDAP, SNMP, WinRM, RDP, databases, C2 panels, and exposed
  management services.
tags:
  - port-enumeration
  - service-enumeration
  - nmap
  - ftp-anonymous-login
  - ssh-authentication
  - smb-shares
  - kerberos
  - ldap
  - snmp
  - mssql-xp-cmdshell
  - nfs-exports
  - rdp
  - winrm
  - vnc
  - mongodb
  - elasticsearch
  - influxdb
  - consul
  - c2-exposure
  - service-exploitation
layout:
  description:
    visible: false
  tags:
    visible: false
---

# Ports and Services

Practical service enumeration and exploitation notes for penetration testing and CTF workflows. Use this section to move from open ports to verified attack paths: anonymous access, weak credentials, exposed files, default configurations, known CVEs, remote command execution, and lateral movement.

## Service Enumeration Workflow

1. Identify open ports, protocol versions, and exposed products.
2. Check anonymous access, default credentials, weak authentication, and management panels.
3. Enumerate service-specific data: shares, users, banners, tickets, databases, OIDs, mailboxes, or directory objects.
4. Validate known CVEs, dangerous features, credential reuse, and misconfigurations.
5. Convert findings into a clean attack path: file read, credential discovery, remote command execution, reverse shell, privilege escalation, or lateral movement.

## High-Value Checks

* **Identity services:** Kerberos, LDAP, SMB, WinRM, and RDP often expose users, tickets, hashes, and administrative paths.
* **File and data services:** FTP, SMB, NFS, MongoDB, MSSQL, Elasticsearch, and InfluxDB commonly reveal credentials or sensitive files.
* **Remote execution surfaces:** distcc, gdbserver, Consul, C2 panels, MSSQL `xp_cmdshell`, and vulnerable SMB services can lead directly to code execution.
* **Remote access services:** SSH, RDP, VNC, and WinRM are useful for credential validation, tunneling, and lateral movement.

## Service Notes

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>FTP - 21</strong></td><td>Anonymous access, uploads and common abuse paths.</td><td><a href="ftp-21">ftp-21</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>SSH - 22</strong></td><td>Authentication checks, SSH tunneling, and lateral access.</td><td><a href="ssh-22">ssh-22</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>HTTP &#x26; HTTPS - 80/443</strong></td><td>Web enumeration and common attack surface checks.</td><td><a href="http-and-https-80-443">http-and-https-80-443</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>Kerberos - 88</strong></td><td>Ticket abuse, roasting and AD authentication checks.</td><td><a href="kerberos-88">kerberos-88</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>SNMP - 161</strong></td><td>Community strings, OIDs, and information leaks.</td><td><a href="snmp-161">snmp-161</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>LDAP - 389/636/3268/3269</strong></td><td>Directory enumeration and bind abuse.</td><td><a href="ldap-389-636-3268-3269">ldap-389-636-3268-3269</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>SMB - 445</strong></td><td>Shares, null sessions, and relay opportunities.</td><td><a href="smb-445">smb-445</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>IKE/IPsec - 500</strong></td><td>VPN fingerprinting and key exchange checks.</td><td><a href="ike-ipsec-500.md">ike-ipsec-500.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>gdbserver - 1337</strong></td><td>Abuse of remote debugging and code execution.</td><td><a href="gdbserver-1337.md">gdbserver-1337.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>MSSQL - 1433</strong></td><td>Database access, xp_cmdshell and escalation checks.</td><td><a href="mssql-1433">mssql-1433</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>NFS - 2049</strong></td><td>Exports, mounts, and privilege abuse paths.</td><td><a href="nfs-2049">nfs-2049</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>distcc - 3632</strong></td><td>Distributed compiler exposure and RCE checks.</td><td><a href="distcc-3632.md">distcc-3632.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>RDP - 3389</strong></td><td>Remote desktop access, logins and pivoting.</td><td><a href="rdp-3389">rdp-3389</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>James Server - 4555/119/110</strong></td><td>Email server abuse and credential management.</td><td><a href="james-server-4555-119-110.md">james-server-4555-119-110.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>WinRM - 5986</strong></td><td>Remote PowerShell administration and admin access checks.</td><td><a href="winrm-5986">winrm-5986</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>VNC - 5800,5801,5900,5901</strong></td><td>Remote desktop access and weak authentication checks.</td><td><a href="vnc-5800-5801-5900-5901.md">vnc-5800-5801-5900-5901.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>HardHatC2 - 7096</strong></td><td>C2 exposure and abuse of operator service.</td><td><a href="hardhatc2-7096.md">hardhatc2-7096.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>InfluxDB - 8086</strong></td><td>Database exposure and query surface checks.</td><td><a href="influxdb-8086.md">influxdb-8086.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>Devzat - 8443</strong></td><td>Chat service exposure and local abuse paths.</td><td><a href="devzat-8443.md">devzat-8443.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>Consul - 8500</strong></td><td>Service discovery exposure and ACL review.</td><td><a href="consul-8500.md">consul-8500.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>Elasticsearch - 9200</strong></td><td>Index exposure, data leaks and query audits.</td><td><a href="elasticsearch-9200.md">elasticsearch-9200.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>MongoDB - 27017</strong></td><td>Database exposure and authentication bypass checks.</td><td><a href="mongodb-27017.md">mongodb-27017.md</a></td></tr><tr><td><h4><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h4></td><td><strong>Havoc-C2 - 40056</strong></td><td>Team server exposure and takeover checks.</td><td><a href="havoc-c2-40056.md">havoc-c2-40056.md</a></td></tr></tbody></table>

## Recommended Tools

* [Nmap](../reconnaissance/nmap.md) for port scanning, service detection, and NSE scripts.
* CrackMapExec, NetExec, Impacket, and rpcclient for SMB, LDAP, Kerberos, WinRM, and MSSQL checks.
* Hydra, Kerbrute, and service-specific clients for controlled credential validation.
* Gobuster, ffuf, Nikto, and Burp Suite for HTTP and HTTPS service discovery.
* snmpwalk, ldapsearch, smbclient, enum4linux-ng, and showmount for protocol-specific enumeration.
