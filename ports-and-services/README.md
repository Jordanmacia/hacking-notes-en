---
title: Ports and Services
description: "Network-service cheat sheets for enumeration, authentication, file access and common attack paths, organized by default port."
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
---

# Ports and Services

Find the service behind an open port and choose the next useful check. Each page brings together its essential tools, commands and attack paths, with the permissions and results that matter.

## Service Cheat Sheets

<table data-view="cards" data-full-width="true" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-folder-open" style="color:green;">:folder-open:</i></h3></td><td><h4>FTP</h4></td><td><p><strong>21/TCP</strong></p><p>FTP enumeration, anonymous access, file transfers, upload permissions and FTPS checks.</p></td><td><a href="ftp.md">ftp.md</a></td></tr><tr><td><h3><i class="fa-terminal" style="color:green;">:terminal:</i></h3></td><td><h4>SSH</h4></td><td><p><strong>22/TCP</strong></p><p>SSH authentication, recovered private keys, file transfers and local or SOCKS forwarding.</p></td><td><a href="ssh.md">ssh.md</a></td></tr><tr><td><h3><i class="fa-envelope" style="color:orange;">:envelope:</i></h3></td><td><h4>SMTP</h4></td><td><p><strong>25 / 465 / 587 TCP</strong></p><p>SMTP capabilities, TLS, mailbox enumeration, authenticated access and relay checks.</p></td><td><a href="smtp.md">smtp.md</a></td></tr><tr><td><h3><i class="fa-globe" style="color:blue;">:globe:</i></h3></td><td><h4>DNS</h4></td><td><p><strong>53/TCP &amp; UDP</strong></p><p>DNS records, reverse lookups, zone transfers, hostname discovery and Active Directory SRV queries.</p></td><td><a href="dns.md">dns.md</a></td></tr><tr><td><h3><i class="fa-shield-halved" style="color:red;">:shield-halved:</i></h3></td><td><h4>HTTP &amp; TLS</h4></td><td><p><strong>80 / 443 TCP</strong></p><p>HTTP service discovery, virtual hosts, exposed files, response analysis and TLS configuration.</p></td><td><a href="http-tls.md">http-tls.md</a></td></tr><tr><td><h3><i class="fa-ticket" style="color:yellow;">:ticket:</i></h3></td><td><h4>Kerberos</h4></td><td><p><strong>88/TCP &amp; UDP</strong></p><p>Kerberos user discovery, roasting, key-based authentication, forged tickets, delegation and ticket handling.</p></td><td><a href="kerberos.md">kerberos.md</a></td></tr><tr><td><h3><i class="fa-circle-nodes" style="color:cyan;">:circle-nodes:</i></h3></td><td><h4>SNMP</h4></td><td><p><strong>161/UDP</strong></p><p>SNMP discovery, communities, useful OIDs, exposed data, SNMPv3 access and writable-agent checks.</p></td><td><a href="snmp.md">snmp.md</a></td></tr><tr><td><h3><i class="fa-address-book" style="color:purple;">:address-book:</i></h3></td><td><h4>LDAP</h4></td><td><p><strong>389 / 636 / 3268 / 3269 TCP</strong></p><p>LDAP naming contexts, anonymous and authenticated queries, user attributes, groups and Global Catalog access.</p></td><td><a href="ldap.md">ldap.md</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:violet;">:network-wired:</i></h3></td><td><h4>SMB &amp; RPC</h4></td><td><p><strong>135 / 139 / 445 TCP</strong></p><p>SMB shares, guest access, file permissions, RPC enumeration, remote execution and signing checks.</p></td><td><a href="smb-rpc.md">smb-rpc.md</a></td></tr><tr><td><h3><i class="fa-microsoft" style="color:red;">:microsoft:</i></h3></td><td><h4>MSSQL</h4></td><td><p><strong>1433/TCP</strong></p><p>SQL Server enumeration, directory and file access, NTLM authentication, xp_cmdshell and OLE execution.</p></td><td><a href="mssql.md">mssql.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:green;">:folder-tree:</i></h3></td><td><h4>NFS</h4></td><td><p><strong>2049/TCP</strong></p><p>NFS export discovery, read-only mounts, UID mapping, write permissions and root-squash checks.</p></td><td><a href="nfs.md">nfs.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:orange;">:database:</i></h3></td><td><h4>MySQL &amp; MariaDB</h4></td><td><p><strong>3306/TCP</strong></p><p>MySQL and MariaDB enumeration, FILE privileges, LOAD_FILE, INTO OUTFILE and web execution prerequisites.</p></td><td><a href="mysql.md">mysql.md</a></td></tr><tr><td><h3><i class="fa-desktop" style="color:blue;">:desktop:</i></h3></td><td><h4>RDP</h4></td><td><p><strong>3389/TCP &amp; UDP</strong></p><p>RDP security checks, domain or local login, desktop access and Restricted Admin authentication.</p></td><td><a href="rdp.md">rdp.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:blue;">:database:</i></h3></td><td><h4>PostgreSQL</h4></td><td><p><strong>5432/TCP</strong></p><p>PostgreSQL roles, database queries, server-file access and command execution with COPY PROGRAM.</p></td><td><a href="postgresql.md">postgresql.md</a></td></tr><tr><td><h3><i class="fa-windows" style="color:blue;">:windows:</i></h3></td><td><h4>WinRM</h4></td><td><p><strong>5985 / 5986 TCP</strong></p><p>WinRM access over HTTP or HTTPS using passwords, NT hashes and mapped client certificates.</p></td><td><a href="winrm.md">winrm.md</a></td></tr><tr><td><h3><i class="fa-layer-group" style="color:red;">:layer-group:</i></h3></td><td><h4>Redis</h4></td><td><p><strong>6379/TCP</strong></p><p>Redis authentication, ACLs, key discovery, data access and persistence-related attack prerequisites.</p></td><td><a href="redis.md">redis.md</a></td></tr></tbody></table>

## Use the right branch

1. Identify the actual service and version; a port number is only a starting hint. Include relevant UDP listeners instead of relying on a TCP scan alone.
2. Check what is exposed without credentials. Keep guest, anonymous and authenticated results separate.
3. With an account, inspect its real permissions before selecting file access, command execution or a domain attack path.
4. Confirm the outcome, remove test artifacts, and restore configuration values changed during a check.

Set each page's Bash variables before copying commands. `192.0.2.10`, `192.0.2.20` and `lab.example` are placeholders; replace them with your lab addresses. Names used for TLS and Kerberos must resolve to the intended host. Replace file paths and object names with discovered values. Install only the tools needed for the selected task; the source links document their options. Most pages need Nmap plus a protocol client, rather than every tool mentioned in the collection.

## Continue the assessment

- [Nmap scanning reference](../cheat-sheets/nmap.md)
- [Web vulnerability labs](../web/README.md)
- [Active Directory methodology](../active-directory/README.md)
- [File transfers and shell use](../cheat-sheets/post-exploitation.md)
- [Pivoting and port forwarding](../cheat-sheets/pivoting-port-forwarding.md)
- [Payload Playground tools](https://payloadplayground.com/tools) for optional encoding, response inspection and payload-building helpers; protocol syntax is linked to upstream documentation in each service page.
