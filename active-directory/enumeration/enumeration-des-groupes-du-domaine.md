---
description: >-
  Active Directory security notes for Domain Group Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Domain Group Enumeration

### List groups

With PowerView:

{% code overflow="wrap" %}
```ps
Get-DomainGroup
```
{% endcode %}

This command gives information like:

* group name;
* date of creation;
* description ;
* type of group;
* associated attributes.

<figure><img src="../../.gitbook/assets/{FF6789EF-076C-4456-8D67-BE362A26F6A4}.png" alt=""><figcaption></figcaption></figure>

### View group members

{% code overflow="wrap" %}
```powershell
Get-NetGroupMember -Identity "Administradores"
```
{% endcode %}

Filtrer uniquement les noms des membres :

```powershell
Get-NetGroupMember -Identity "Administradores" | select MemberName
```

<figure><img src="../../.gitbook/assets/{784AA820-0852-4738-BBA7-B57AF8F43CAD}.png" alt=""><figcaption></figcaption></figure>

This allows you to quickly identify users or groups that are members of a sensitive group.
