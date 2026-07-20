---
description: >-
  Active Directory pentesting methodology for domain enumeration, Kerberos attacks, ACL abuse, credential extraction, token abuse, and lateral movement.
icon: microsoft
tags:
  - active-directory-pentesting
  - ad-enumeration
  - kerberos-attacks
  - as-rep-roasting
  - kerberoasting
  - bloodhound
  - sharphound
  - acl-abuse
  - dcsync
  - password-spraying
  - credential-dumping
  - lsass
  - sam
  - access-tokens
  - pass-the-hash
  - pass-the-ticket
  - lateral-movement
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
    visible: false
  actions:
    visible: true
---

# Active Directory

Practical Active Directory notes for offensive security labs and internal penetration testing: discovery, domain mapping, Kerberos, credentials, ACLs, BloodHound paths, and lateral movement.

## Active Directory Workflow

1. Build domain context: domain name, domain controllers, users, groups, computers, OUs, GPOs, and trusts.
2. Enumerate accessible shares, sessions, local admin rights, LDAP objects, and BloodHound relationships.
3. Check Kerberos attack paths such as user enumeration, AS-REP Roasting, Kerberoasting, and password spraying.
4. Review ACLs, dangerous permissions, ownership, DACL/SACL/ACE entries, and DCSync rights.
5. Extract or validate credentials through LSASS, SAM, MSCache, tokens, hashes, and tickets.
6. Convert findings into lateral movement paths using WinRM, SMB, Kerberos tickets, token abuse, or hash reuse.

## Active Directory Techniques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-book-open" style="color:$primary;">:book-open:</i></h3></td><td><h4>Fundamentals</h4></td><td>Active Directory security notes for Active Directory Fundamentals, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.</td><td><a href="fundamentals.md">fundamentals.md</a></td></tr><tr><td><h3><i class="fa-flask" style="color:$primary;">:flask:</i></h3></td><td><h4>Lab Setup</h4></td><td>Active Directory security notes for Active Directory Lab, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.</td><td><a href="lab-setup.md">lab-setup.md</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>Enumeration</h4></td><td>Active Directory enumeration workflows for users, groups, computers, GPOs, shares, ACLs, domain controllers, BloodHound, PowerView, LDAP, and Impacket.</td><td><a href="enumeration/README.md">enumeration/</a></td></tr><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>ACL and Permissions</h4></td><td>Active Directory ACL abuse notes covering security descriptors, DACL, SACL, ACE, dangerous rights, BloodHound paths, DCSync, and password spraying.</td><td><a href="acl-security-descriptors-and-permissions/README.md">acl-security-descriptors-and-permissions/</a></td></tr><tr><td><h3><i class="fa-ticket" style="color:$primary;">:ticket:</i></h3></td><td><h4>Kerberos</h4></td><td>Kerberos attack notes for Active Directory covering AS-REP Roasting, Kerberoasting, password spraying, Rubeus, Impacket, SPNs, tickets, and Wireshark analysis.</td><td><a href="kerberos/README.md">kerberos/</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Credentials and Tokens</h4></td><td>Windows and Active Directory credential notes covering LSASS, SAM, MSCache, access tokens, impersonation tokens, LogonSessions, registry hives, and Mimikatz.</td><td><a href="credentials/README.md">credentials/</a></td></tr><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>Lateral Movement</h4></td><td>Active Directory lateral movement notes covering Pass-the-Hash, Pass-the-Ticket, Overpass-the-Hash, token impersonation, NTLM roasting, LLMNR poisoning, and Kerberos tickets.</td><td><a href="lateral-movement/README.md">lateral-movement/</a></td></tr></tbody></table>
## Recommended Tools

* [BloodHound](enumeration/bloodhound-analysis.md) and SharpHound for relationship mapping and attack path analysis.
* [PowerView](enumeration/powerview.md) for PowerShell-based domain enumeration.
* [Impacket and rpcclient](enumeration/impacket-and-rpcclient.md) for Linux-based domain enumeration and abuse.
* [Rubeus](kerberos/rubeus-installation.md) for Kerberos ticket operations from Windows.
* [ldapsearch](enumeration/ldapsearch.md), Pywerview, and JXplorer for LDAP object discovery.
