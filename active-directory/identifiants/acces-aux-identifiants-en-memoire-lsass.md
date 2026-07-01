---
description: >-
  Active Directory security notes for Access to in-memory credentials: LSASS, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Access to in-memory credentials: LSASS

### What is LSASS?

**LSASS**, or **Local Security Authority Subsystem Service**, is a critical Windows process.

Son processus est :

```bash
lsass.exe
```

LSASS manages in particular:

* local authentication;
* user sessions;
* les tokens ;
* certaines informations d’identification ;
* the secrets necessary for authentication mechanisms.

### Why LSASS is sensitive

If an attacker gains administrator privileges on a machine, he can attempt to access LSASS memory.

In a lab, this allows you to understand what types of information can be present in memory.

Depending on the configuration, we can find:

* des hashes NTLM ;
* des tickets Kerberos ;
* des informations de sessions ;
* cached credentials;
* traces of previous connections.
