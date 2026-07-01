---
description: >-
  Active Directory security notes for Domain User Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Domain User Enumeration

### With the Active Directory module

List all users:

{% code overflow="wrap" %}
```powershell
Get-ADUser -Filter *
```
{% endcode %}

Filter interesting information:

{% code overflow="wrap" %}
```powershell
Get-ADUser -Filter * | select Name,ObjectClass,ObjectGuid
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3203).png" alt=""><figcaption></figcaption></figure>

### With PowerView

List users:

{% code overflow="wrap" %}
```ps
Get-NetUser
```
{% endcode %}

Filtrer certains champs :

{% code overflow="wrap" %}
```powershell
Get-NetUser | select name, lastlogoff, lastlogon
```
{% endcode %}

PowerView often provides more directly exploitable information, for example:

* nombre de connexions ;
* last connection;
* last connection failure;
* account creation date;
* date of last password change;
* attributs du compte.

<figure><img src="../../.gitbook/assets/image (3204).png" alt=""><figcaption></figcaption></figure>
