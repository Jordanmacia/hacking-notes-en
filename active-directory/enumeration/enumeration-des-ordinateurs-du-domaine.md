---
description: >-
  Active Directory security notes for Domain Computer Enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Domain Computer Enumeration

### With the Active Directory module

Lister tous les ordinateurs :

{% code overflow="wrap" %}
```powershell
Get-ADComputer -Filter *
```
{% endcode %}

Filtrer les informations :

{% code overflow="wrap" %}
```powershell
Get-ADComputer -Filter *  | select DNSHostName, Name, SID
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3205).png" alt=""><figcaption></figcaption></figure>

### With PowerView

{% code overflow="wrap" %}
```powershell
Get-NetComputer
```
{% endcode %}

This command allows you to retrieve information such as:

* the name of the machine;
* the operating system;
* la version de Windows ;
* le type de compte SAM ;
* the date of the last machine password change.

<figure><img src="../../.gitbook/assets/image (3206).png" alt=""><figcaption></figcaption></figure>

### Check if the machines are turned on

{% code overflow="wrap" %}
```powershell
Get-NetComputer -Ping | select name,operatingsystem
```
{% endcode %}

This command allows you to identify the machines that can be reached on the network.

<figure><img src="../../.gitbook/assets/image (3207).png" alt=""><figcaption></figcaption></figure>
