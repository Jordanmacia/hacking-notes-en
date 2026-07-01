---
description: >-
  Active Directory security notes for Access token, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Access token

#### Definition

An **access token** is a Windows object that describes the security context of a process or thread.

When a user logs in, Windows checks their credentials.

If the authentication is successful, the system generates an access token.

Each process launched on behalf of this user receives a copy of this token.

#### Content of a token

Un token peut contenir :

* the user’s SID;
* group SIDs;
* privileges;
* the level of integrity;
* le type de token ;
* the associated session logon;
* UAC elevation related information.

#### Usefulness of the token

Windows uses the token to determine whether a process or thread can access a secure object.

Examples of secure objects:

* file ;
* dossier ;
* registry key;
* service ;
* processus ;
* network sharing;
* objet Active Directory.

When a process tries to access a resource, Windows compares:

```bash
User token
        ↓
Object permissions
        ↓
Access allowed or denied
```

{% embed url="https://learn.microsoft.com/en-us/sysinternals/downloads/process-explorer" %}
