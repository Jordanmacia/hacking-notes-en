---
description: >-
  Active Directory security notes for Converting SIDs to Readable Names, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: shield-halved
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

# Converting SIDs to Readable Names

A **SID**, or **Security Identifier**, is a unique identifier used by Windows to represent a user, group, or security principal.

Example:

```bash
S-1-5-21-3587670147-487768648-1292400310-512
```

To convert this SID to a readable name:

{% code overflow="wrap" %}
```bash
Convert-SidToName S-1-5-21-3587670147-487768648-1292400310-512
```
{% endcode %}

* WHOAMI\Admins. del dominio

Result

{% code overflow="wrap" %}
```bash
Convert-SidToName S-1-5-18
```
{% endcode %}

Autres exemples :

{% code overflow="wrap" %}
```bash
Convert-SidToName S-1-5-21-3587670147-487768648-1292400310-519
```
{% endcode %}

Result :

* WHOAMI\Administradores de empresas
