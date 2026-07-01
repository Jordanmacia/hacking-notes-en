---
description: >-
  Active Directory security notes for Organizational Unit Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Organizational Unit Enumeration

### List the OUs

{% code overflow="wrap" %}
```powershell
Get-NetOu
```
{% endcode %}

OUs, or **Organizational Units**, are used to organize Active Directory objects.

Elles peuvent contenir :

* users;
* ordinateurs ;
* groups;
* other OUs.

<figure><img src="../../.gitbook/assets/image (3208).png" alt=""><figcaption></figcaption></figure>

They are important because GPOs can be applied to them.
