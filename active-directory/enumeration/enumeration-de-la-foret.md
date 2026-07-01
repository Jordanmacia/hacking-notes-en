---
description: >-
  Active Directory security notes for Forest Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: magnifying-glass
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

# Forest Enumeration

### See forest areas

{% code overflow="wrap" %}
```bash
Get-NetForestDomain
```
{% endcode %}

This command allows you to identify the domains present in the Active Directory forest.

Useful to identify:

* des domaines enfants ;
* des relations inter-domaines ;
* broader attack surfaces in a multi-domain lab.

<figure><img src="../../.gitbook/assets/image (3211).png" alt=""><figcaption></figcaption></figure>
