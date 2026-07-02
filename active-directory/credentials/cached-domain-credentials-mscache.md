---
description: >-
  Active Directory security notes for Cached domain credentials: MSCache, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Cached domain credentials: MSCache

### Principle

Windows can store cached domain credentials.

This allows a user to log in to a machine even if the domain controller is not reachable.

This mechanism is called:

```
MSCache
```

or more precisely:

```
MSCache v2
```

### Why it matters

If a domain user has already logged in to a machine, Windows can maintain a specific hash allowing offline authentication.

In a local compromise scenario, this information may become sensitive.
