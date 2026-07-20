---
description: >-
  Active Directory security notes for Enumerate users vulnerable to AS-REP
  Roasting, covering enumeration, Kerberos, credentials, ACL abuse, lateral
  movement, exploitation workflow, and validation steps
icon: ticket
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

# Enumerate users vulnerable to AS-REP Roasting

### With PowerView

To find users who do not require Kerberos preauthentication:

{% code overflow="wrap" %}
```powershell
Get-DomainUser -PreauthNotRequired
```
{% endcode %}

These users have the `userAccountControl` attribute configured with the option:

```
DONT_REQ_PREAUTH
```

<figure><img src="../../.gitbook/assets/{178E5BDD-629C-4361-BCD7-3A770B201F39}.png" alt=""><figcaption></figcaption></figure>

### Example in the lab

In your lab, a vulnerable user is:

```bash
Bobette.Lauryn@whoami.local
```

To make cracking faster in the lab, its password is changed to:

```bash
Password$
```
