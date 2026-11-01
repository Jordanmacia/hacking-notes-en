---
title: Ports and Services
description: "Focused network-service cheat sheets with essential commands, permission checks, attack prerequisites and troubleshooting."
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

Go from an open port to the next useful check. Each service has one page with essential commands, authentication variants, attack prerequisites and common failure cases. Examples target a Linux assessment workstation; SQL, PowerShell and tool-console blocks are labeled separately.

## Choose a service

<table data-view="cards" data-full-width="true" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-folder-open" style="color:$primary;">:folder-open:</i></h3></td><td><h4>FTP</h4></td><td>21/TCP; explicit FTPS on 21, implicit FTPS commonly 990/TCP. Identify FTP access, inspect exposed files, and distinguish writable storage from a web-executable directory.</td><td><a href="ftp.md">ftp.md</a></td></tr><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>SSH</h4></td><td>22/TCP; configurable. Check the SSH service, use recovered credentials or keys, and reach internal services through a controlled tunnel.</td><td><a href="ssh.md">ssh.md</a></td></tr><tr><td><h3><i class="fa-globe" style="color:$primary;">:globe:</i></h3></td><td><h4>DNS</h4></td><td>53/UDP and TCP. Query the target nameserver for hostnames, mail systems and domain controllers, then check whether it exposes an entire zone.</td><td><a href="dns.md">dns.md</a></td></tr><tr><td><h3><i class="fa-globe" style="color:$primary;">:globe:</i></h3></td><td><h4>HTTP &amp; TLS</h4></td><td>80/443 TCP; also inspect detected HTTP services on alternate ports. Identify the web service, route requests to the correct virtual host, discover exposed content, and inspect TLS before moving into vulnerability-specific testing.</td><td><a href="http-tls.md">http-tls.md</a></td></tr><tr><td><h3><i class="fa-ticket" style="color:$primary;">:ticket:</i></h3></td><td><h4>Kerberos</h4></td><td>88/TCP and UDP; related password service 464/TCP and UDP. Find valid domain principals and request roastable material, keeping account discovery, ticket retrieval and password recovery distinct.</td><td><a href="kerberos.md">kerberos.md</a></td></tr><tr><td><h3><i class="fa-circle-nodes" style="color:$primary;">:circle-nodes:</i></h3></td><td><h4>SNMP</h4></td><td>161/UDP for queries; 162/UDP is commonly used for traps. Use focused SNMP queries to recover system details, running processes, interfaces and exposed command arguments.</td><td><a href="snmp.md">snmp.md</a></td></tr><tr><td><h3><i class="fa-address-book" style="color:$primary;">:address-book:</i></h3></td><td><h4>LDAP</h4></td><td>389/TCP LDAP or STARTTLS; 636/TCP LDAPS; 3268/3269 TCP Global Catalog. Discover directory naming contexts, bind with the correct identity, and retrieve useful attributes without confusing anonymous RootDSE access with unrestricted directory access.</td><td><a href="ldap.md">ldap.md</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>SMB &amp; RPC</h4></td><td>445/TCP SMB; 139/TCP legacy transport; 135/TCP RPC endpoint mapper plus dynamic RPC ports. Map anonymous and authenticated access, inspect shares and directory data, then evaluate execution or relay prerequisites separately.</td><td><a href="smb-rpc.md">smb-rpc.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$primary;">:folder-tree:</i></h3></td><td><h4>NFS</h4></td><td>2049/TCP; NFSv3 often also needs 111/TCP/UDP and mountd ports; NFSv4 can use 2049 directly. Discover exported paths, mount only the required export, and inspect file permissions and UID mapping before considering privilege escalation.</td><td><a href="nfs.md">nfs.md</a></td></tr><tr><td><h3><i class="fa-envelope" style="color:$primary;">:envelope:</i></h3></td><td><h4>SMTP</h4></td><td>25/TCP server delivery; 587/TCP submission/STARTTLS; 465/TCP implicit TLS. Identify mail capabilities, distinguish mailbox enumeration from relay behavior, and validate authentication without sending unnecessary messages.</td><td><a href="smtp.md">smtp.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>MSSQL</h4></td><td>1433/TCP default instance; 1434/UDP SQL Browser; named instances can use other TCP ports. Choose the next step from the actual SQL permissions: inspect data, list directories, read files, trigger outbound authentication, or execute commands.</td><td><a href="mssql.md">mssql.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>MySQL &amp; MariaDB</h4></td><td>3306/TCP classic protocol; 33060/TCP is a separate MySQL X Protocol endpoint. Inspect database access and FILE privileges, then distinguish server-side file reads, file writes and application-dependent code execution.</td><td><a href="mysql.md">mysql.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>PostgreSQL</h4></td><td>5432/TCP; configurable. Enumerate PostgreSQL roles and data, then check server-file and server-program privileges before attempting file access or command execution.</td><td><a href="postgresql.md">postgresql.md</a></td></tr><tr><td><h3><i class="fa-desktop" style="color:$primary;">:desktop:</i></h3></td><td><h4>RDP</h4></td><td>3389/TCP and UDP; initial connection typically uses TCP. Inspect the RDP endpoint, validate a known account and open a desktop with the correct domain and certificate expectations.</td><td><a href="rdp.md">rdp.md</a></td></tr><tr><td><h3><i class="fa-windows" style="color:$primary;">:windows:</i></h3></td><td><h4>WinRM</h4></td><td>5985/TCP HTTP; 5986/TCP HTTPS. Connect through WinRM with a password, NT hash or mapped client certificate, then verify the remote identity and session privileges.</td><td><a href="winrm.md">winrm.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>Redis</h4></td><td>6379/TCP default; TLS and other listeners are configurable. Establish the Redis authentication boundary, inspect permitted server information, and read selected keys without confusing data access with OS command execution.</td><td><a href="redis.md">redis.md</a></td></tr></tbody></table>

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
