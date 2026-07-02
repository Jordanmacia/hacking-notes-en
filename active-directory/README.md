---
description: >-
  Active Directory pentesting methodology for domain enumeration, Kerberos attacks, ACL abuse, credential extraction, token abuse, and lateral movement.
icon: microsoft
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

# Active Directory

Practical Active Directory notes for offensive security labs and internal penetration testing: discovery, domain mapping, Kerberos, credentials, ACLs, BloodHound paths, and lateral movement.

## Keywords

Active Directory pentesting, AD enumeration, Kerberos attacks, AS-REP Roasting, Kerberoasting, BloodHound, SharpHound, ACL abuse, DCSync, password spraying, credential dumping, LSASS, SAM, access tokens, Pass-the-Hash, Pass-the-Ticket, lateral movement.

## Active Directory Workflow

1. Build domain context: domain name, domain controllers, users, groups, computers, OUs, GPOs, and trusts.
2. Enumerate accessible shares, sessions, local admin rights, LDAP objects, and BloodHound relationships.
3. Check Kerberos attack paths such as user enumeration, AS-REP Roasting, Kerberoasting, and password spraying.
4. Review ACLs, dangerous permissions, ownership, DACL/SACL/ACE entries, and DCSync rights.
5. Extract or validate credentials through LSASS, SAM, MSCache, tokens, hashes, and tickets.
6. Convert findings into lateral movement paths using WinRM, SMB, Kerberos tickets, token abuse, or hash reuse.

## Active Directory Techniques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-book-open" style="color:$primary;">:book-open:</i></h3></td><td><h4>Fundamentals</h4></td><td>Core Active Directory concepts: forests, domains, OUs, schemas, domain controllers, and data storage.</td><td><a href="fondamentaux.md">fondamentaux.md</a></td></tr><tr><td><h3><i class="fa-flask" style="color:$primary;">:flask:</i></h3></td><td><h4>Lab Setup</h4></td><td>Build a practical Active Directory lab for enumeration, Kerberos, ACL abuse, and lateral movement practice.</td><td><a href="laboratoire.md">laboratoire.md</a></td></tr><tr><td><h3><i class="fa-magnifying-glass" style="color:$primary;">:magnifying-glass:</i></h3></td><td><h4>Enumeration</h4></td><td>Domain, user, group, computer, GPO, share, ACL, and BloodHound enumeration workflows.</td><td><a href="enumeration/README.md">enumeration/</a></td></tr><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>ACL and Permissions</h4></td><td>Security descriptors, DACL/SACL/ACE concepts, dangerous rights, DCSync, and BloodHound abuse paths.</td><td><a href="descripteurs-de-securite-acl-et-controle-des-permissions-dans-active-directory/README.md">descripteurs-de-securite-acl-et-controle-des-permissions-dans-active-directory/</a></td></tr><tr><td><h3><i class="fa-ticket" style="color:$primary;">:ticket:</i></h3></td><td><h4>Kerberos</h4></td><td>Kerberos Protocol notes, AS-REP Roasting, Kerberoasting, password spraying, Rubeus, Impacket, and Wireshark analysis.</td><td><a href="kerberos/README.md">kerberos/</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Credentials and Tokens</h4></td><td>Windows authentication, LSASS, SAM, MSCache, access tokens, impersonation, and credential extraction.</td><td><a href="identifiants/README.md">identifiants/</a></td></tr><tr><td><h3><i class="fa-right-left" style="color:$primary;">:right-left:</i></h3></td><td><h4>Lateral Movement</h4></td><td>Pass-the-Hash, Pass-the-Ticket, Overpass-the-Hash, token impersonation, NTLM roasting, and ticket abuse.</td><td><a href="mouvement-lateral/README.md">mouvement-lateral/</a></td></tr></tbody></table>

## Recommended Tools

* [BloodHound](enumeration/analyse-dans-bloodhound.md) and SharpHound for relationship mapping and attack path analysis.
* [PowerView](enumeration/powerview.md) for PowerShell-based domain enumeration.
* [Impacket and rpcclient](enumeration/impacket-et-rpcclient.md) for Linux-based domain enumeration and abuse.
* [Rubeus](kerberos/installation-de-rubeus.md) for Kerberos ticket operations from Windows.
* [ldapsearch](enumeration/ldapsearch.md), Pywerview, and JXplorer for LDAP object discovery.
