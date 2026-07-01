---
description: >-
  Active Directory security notes for AS-REP Roasting, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# AS-REP Roasting

### Principle

**AS-REP Roasting** is a technique targeting Active Directory accounts configured with the option:

```bash
Do not require Kerberos preauthentication
```

The response contains data encrypted with a key derived from the user's password.

This data can then be attacked offline with a tool like John the Ripper or Hashcat.

### Simplified diagram

{% code overflow="wrap" %}
```bash
Attacker
   │
   ├── AS-REQ to the KDC
   │
   └── AS-REP encrypted with a key derived from the user's password
                    │
                    └── Offline cracking
```
{% endcode %}

### Why it’s dangerous

This attack is dangerous because:

* it does not necessarily require valid credentials;
* it can be carried out remotely against the KDC;
* cracking is performed offline;
* it strongly depends on the strength of the user's password.
