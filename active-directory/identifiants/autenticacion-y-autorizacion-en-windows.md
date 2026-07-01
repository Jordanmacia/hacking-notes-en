---
description: >-
  Active Directory security notes for Authentication and authorization in Windows, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: key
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

# Authentication and authorization in Windows

<details>

<summary>Ressources</summary>

{% embed url="https://learn.microsoft.com/en-us/windows/win32/secauthz/access-tokens" %}

{% embed url="https://learn.microsoft.com/en-us/windows-server/security/windows-authentication/credentials-processes-in-windows-authentication#BKMK_CrentialInputForUserLogon" %}

</details>

> **Background**: This section explains how Windows handles authentication, login sessions, access tokens, and in-memory or cached credentials. The manipulations described are carried out in an **authorized laboratory** in order to understand the risks linked to the compromise of a Windows workstation in an Active Directory domain.

#### General principle

When a user authenticates correctly on Windows, the system creates a **logon session**, that is to say a connection session.

The authentication packet then transmits information to the **LSA**, or **Local Security Authority**.

The LSA uses this information to create an **access token** associated with the new user.

Ce token contient notamment :

* the identity of the user;
* the groups to which he belongs;
* its privileges;
* its level of integrity;
* a local unique credential called **LUID**;
* the security context of the session.

The **LUID**, or **Locally Unique Identifier**, allows you to locally identify a connection session.
