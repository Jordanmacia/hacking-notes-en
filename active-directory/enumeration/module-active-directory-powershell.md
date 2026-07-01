---
description: >-
  Active Directory security notes for Active Directory PowerShell Module, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Active Directory PowerShell Module

### Objective

The Active Directory module allows you to use commands like:

{% code overflow="wrap" %}
```powershell
Get-ADDomain
Get-ADUser
Get-ADComputer
Get-ADDomainController
```
{% endcode %}

On a domain controller, this module is generally available by default.

On a classic Windows 10 machine, it is often not installed.

<figure><img src="../../.gitbook/assets/image (3200).png" alt=""><figcaption></figcaption></figure>

### Load domain information

On the domain controller:

```bash
Get-ADDomain
```

This command returns important information such as:

* the name of the domain;
* the SID of the domain;
* the functional mode of the domain;
* the forest;
* the primary domain controller;
* l’infrastructure master ;
* les informations de configuration AD.

### Use the module on a machine without RSAT

The DLL can be retrieved from the DC:

{% code overflow="wrap" %}
```bash
C:\Windows\Microsoft.Net\assembly\GAC_64\Microsoft.ActiveDirectory.Management\v4.0_10.0.0.0__31bf3856ad364e35\Microsoft.ActiveDirectory.Management.dll
```
{% endcode %}

We then copy it to `WS02`, then import it:

{% code overflow="wrap" %}
```powershell
Import-Module .\Microsoft.ActiveDirectory.Management.dll
```
{% endcode %}

Then we can test:

{% code overflow="wrap" %}
```powershell
Get-ADDomain
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3201).png" alt=""><figcaption></figcaption></figure>

### Alternative with PowerView

Without an Active Directory module, PowerView offers equivalent commands.

Obtain domain information:

{% code overflow="wrap" %}
```powershell
Get-NetDomain
```
{% endcode %}

Get the domain policy:

{% code overflow="wrap" %}
```powershell
Get-DomainPolicy
```
{% endcode %}

Afficher la section `SystemAccess` :

{% code overflow="wrap" %}
```powershell
(Get-DomainPolicy)."SystemAccess"
```
{% endcode %}

This allows you to obtain information such as:

* password policy;
* le verrouillage de compte ;
* the maximum age of the password;
* domain security settings.
