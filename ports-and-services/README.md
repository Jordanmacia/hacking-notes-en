---
title: Ports and Services
description: >-
  Essential service commands, organized by port: enumeration, authentication,
  file access and exploitation prerequisites.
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

# Ports and Services

Commands for the service you found, ordered by port. Replace the example target, account and paths before use.

<table data-view="cards" data-full-width="true" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-folder-open" style="color:green;">:folder-open:</i></h3></td><td><h4>21 - FTP</h4></td><td><p><strong>21/TCP</strong></p><p>Anonymous access, file transfers, upload permissions and FTP authentication.</p></td><td><a href="ftp.md">ftp.md</a></td></tr><tr><td><h3><i class="fa-terminal" style="color:green;">:terminal:</i></h3></td><td><h4>22 - SSH</h4></td><td><p><strong>22/TCP</strong></p><p>SSH authentication, private keys, file access and credential checks.</p></td><td><a href="ssh.md">ssh.md</a></td></tr><tr><td><h3><i class="fa-envelope" style="color:orange;">:envelope:</i></h3></td><td><h4>25/465/587 - SMTP</h4></td><td><p><strong>25 / 465 / 587 TCP</strong></p><p>SMTP capabilities, TLS, authentication, mailbox enumeration and relay checks.</p></td><td><a href="smtp.md">smtp.md</a></td></tr><tr><td><h3><i class="fa-globe" style="color:blue;">:globe:</i></h3></td><td><h4>53 - DNS</h4></td><td><p><strong>53/TCP &#x26; UDP</strong></p><p>DNS records, zone transfers, hostname discovery and Active Directory service discovery.</p></td><td><a href="dns.md">dns.md</a></td></tr><tr><td><h3><i class="fa-shield-halved" style="color:red;">:shield-halved:</i></h3></td><td><h4>80/443 - HTTP &#x26; TLS</h4></td><td><p><strong>80 / 443 TCP</strong></p><p>Web service identification, virtual hosts, content discovery and TLS inspection.</p></td><td><a href="http-tls.md">http-tls.md</a></td></tr><tr><td><h3><i class="fa-ticket" style="color:yellow;">:ticket:</i></h3></td><td><h4>88 - Kerberos</h4></td><td><p><strong>88/TCP &#x26; UDP</strong></p><p>User discovery, AS-REP roasting, Kerberoasting and key- or ticket-based authentication.</p></td><td><a href="kerberos.md">kerberos.md</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:violet;">:network-wired:</i></h3></td><td><h4>135/139/445 - SMB &#x26; RPC</h4></td><td><p><strong>135 / 139 / 445 TCP</strong></p><p>SMB dialects, share permissions, RPC users and groups, credential access and remote execution.</p></td><td><a href="smb-rpc.md">smb-rpc.md</a></td></tr><tr><td><h3><i class="fa-circle-nodes" style="color:cyan;">:circle-nodes:</i></h3></td><td><h4>161 - SNMP</h4></td><td><p><strong>161/UDP</strong></p><p>Community discovery, useful OIDs, process information, extend output and SNMPv3 queries.</p></td><td><a href="snmp.md">snmp.md</a></td></tr><tr><td><h3><i class="fa-address-book" style="color:purple;">:address-book:</i></h3></td><td><h4>389/636/3268/3269 - LDAP</h4></td><td><p><strong>389 / 636 / 3268 / 3269 TCP</strong></p><p>Naming contexts, authenticated directory searches, users, groups and service principals.</p></td><td><a href="ldap.md">ldap.md</a></td></tr><tr><td><h3><i class="fa-microsoft" style="color:red;">:microsoft:</i></h3></td><td><h4>1433 - MSSQL</h4></td><td><p><strong>1433/TCP</strong></p><p>SQL Server permissions, data, directory and file reads, outbound NTLM and command execution.</p></td><td><a href="mssql.md">mssql.md</a></td></tr><tr><td><h3><i class="fa-mixer" style="color:green;">:mixer:</i></h3></td><td><h4>2049 - NFS</h4></td><td><p><strong>2049/TCP</strong></p><p>Export discovery, mounted files, numeric identities and root-squash checks.</p></td><td><a href="nfs.md">nfs.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:orange;">:database:</i></h3></td><td><h4>3306 - MySQL &#x26; MariaDB</h4></td><td><p><strong>3306/TCP</strong></p><p>Database enumeration, FILE privileges, server-side file reads and writes.</p></td><td><a href="mysql.md">mysql.md</a></td></tr><tr><td><h3><i class="fa-desktop" style="color:blue;">:desktop:</i></h3></td><td><h4>3389 - RDP</h4></td><td><p><strong>3389/TCP &#x26; UDP</strong></p><p>RDP security metadata, known-account login and Restricted Admin authentication.</p></td><td><a href="rdp.md">rdp.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:blue;">:database:</i></h3></td><td><h4>5432 - PostgreSQL</h4></td><td><p><strong>5432/TCP</strong></p><p>Roles, database contents, server-file reads and COPY PROGRAM execution.</p></td><td><a href="postgresql.md">postgresql.md</a></td></tr><tr><td><h3><i class="fa-windows" style="color:blue;">:windows:</i></h3></td><td><h4>5985/5986 - WinRM</h4></td><td><p><strong>5985 / 5986 TCP</strong></p><p>WinRM access using passwords, NT hashes and mapped client certificates.</p></td><td><a href="winrm.md">winrm.md</a></td></tr><tr><td><h3><i class="fa-layer-group" style="color:red;">:layer-group:</i></h3></td><td><h4>6379 - Redis</h4></td><td><p><strong>6379/TCP</strong></p><p>Redis authentication, permitted commands, key types and selected data reads.</p></td><td><a href="redis.md">redis.md</a></td></tr></tbody></table>
