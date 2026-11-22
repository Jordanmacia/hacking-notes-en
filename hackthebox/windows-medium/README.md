---
title: 'HackTheBox Windows Medium Writeups: AD and Privilege Escalation'
description: >-
  Hack The Box Windows Medium machine writeups with Windows enumeration, web
  exploitation, Active Directory attacks, privilege escalation, and
  post-exploitation.
icon: windows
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
  anchors:
    visible: true
---

# HackTheBox Windows Medium Writeups: AD and Privilege Escalation

Hack The Box Windows Medium machine writeups for multi-step exploitation, Windows service abuse, and privilege escalation. Each walkthrough covers reconnaissance, enumeration, initial access, footholds, and post-exploitation techniques.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-windows" style="color:blue;">:windows:</i></h3></td><td><h4>Hospital</h4></td><td>Hospital Hack The Box Windows Medium writeup. Covers web enumeration, file upload abuse with p0wny-shell, protected hash cracking, EPS file command injection, initial access, and Windows privilege escalation.</td><td><a href="hospital-hackthebox-writeup.md">hospital-hackthebox-writeup.md</a></td></tr><tr><td><h3><i class="fa-windows" style="color:blue;">:windows:</i></h3></td><td><h4>Sniper</h4></td><td>Sniper Hack The Box Windows Medium writeup. Covers local file inclusion (LFI), SMB-based remote file inclusion, web shell deployment, remote command execution, enumeration, and privilege escalation.</td><td><a href="sniper-hackthebox-writeup.md">sniper-hackthebox-writeup.md</a></td></tr><tr><td><h3><i class="fa-windows" style="color:blue;">:windows:</i></h3></td><td><h4>Jeeves</h4></td><td>Jeeves Hack The Box Windows Medium writeup. Covers Jenkins Groovy Script Console exploitation, KeePass credential recovery, pass-the-hash with PsExec, RottenPotato, and SeImpersonatePrivilege escalation.</td><td><a href="jeeves-hackthebox-writeup.md">jeeves-hackthebox-writeup.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Cascade</h4></td><td>Cascade HackTheBox Medium writeup covering anonymous LDAP enumeration, VNC credential recovery, WinRM access, and Active Directory Recycle Bin investigation.</td><td><a href="cascade.md">cascade.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Monteverde</h4></td><td>A Hack The Box Windows Active Directory walkthrough covering RPC enumeration, password reuse, SMB discovery, WinRM access, and Azure AD Connect credential extraction.</td><td><a href="monteverde-hackthebox-writeup-azure-ad-connect-credential-extraction.md">monteverde-hackthebox-writeup-azure-ad-connect-credential-extraction.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Intelligence</h4></td><td>A HackTheBox Intelligence walkthrough covering PDF enumeration, DNS abuse, gMSA password recovery, and Kerberos delegation.</td><td><a href="intelligence.md">intelligence.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Escape</h4></td><td>Escape HackTheBox Medium Windows machine writeup covering SMB enumeration, MSSQL credential discovery, NTLM capture, WinRM access, SQL log credential recovery, and AD CS ESC1 abuse.</td><td><a href="escape-hackthebox-writeup-mssql-coercion-and-ad-cs-esc1.md">escape-hackthebox-writeup-mssql-coercion-and-ad-cs-esc1.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Manager</h4></td><td>Manager HackTheBox Medium Windows machine writeup covering domain enumeration, MSSQL directory discovery, credential recovery, WinRM access, and AD CS ESC7 abuse.</td><td><a href="manager.md">manager.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Administrator</h4></td><td>Administrator HackTheBox Medium Windows machine writeup covering Active Directory enumeration, ACL abuse, credential recovery, targeted Kerberoasting, and DCSync.</td><td><a href="administrator-hackthebox-writeup-ad-acl-abuse-and-dcsync.md">administrator-hackthebox-writeup-ad-acl-abuse-and-dcsync.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Certified</h4></td><td>HackTheBox Medium Windows writeup covering Active Directory enumeration, ACL abuse, shadow credentials, WinRM access, and AD CS ESC9 privilege escalation.</td><td><a href="certified.md">certified.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Resolute</h4></td><td>Hack The Box Resolute writeup covering Active Directory enumeration, credential discovery, WinRM access, and DNSAdmins escalation.</td><td><a href="resolute.md">resolute.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>StreamIO</h4></td><td>StreamIO HackTheBox Medium Windows writeup covering AD enumeration, SQL injection, LFI, RCE, MSSQL pivoting, credential recovery, ACL abuse, and LAPS.</td><td><a href="streamio.md">streamio.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>TheFrizz</h4></td><td>HackTheBox Medium Windows writeup covering Gibbon LMS CVE-2023-45878, MySQL tunnelling, Kerberos access, credential recovery, and Active Directory GPO abuse.</td><td><a href="thefrizz.md">thefrizz.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Puppy</h4></td><td>HackTheBox Medium Windows machine writeup covering Active Directory enumeration, ACL abuse, KeePass credential recovery, WinRM access, and DPAPI credential discovery.</td><td><a href="puppy-hackthebox-writeup-active-directory-acl-abuse-and-dpapi.md">puppy-hackthebox-writeup-active-directory-acl-abuse-and-dpapi.md</a></td></tr><tr><td><h2><i class="fa-windows" style="color:blue;">:windows:</i></h2></td><td><h4>Voleur</h4></td><td>Voleur HackTheBox Medium Windows writeup covering SMB enumeration, Excel credential recovery, targeted Kerberoasting, DPAPI decryption, SSH key access, and Active Directory backup extraction.</td><td><a href="voleur.md">voleur.md</a></td></tr></tbody></table>
