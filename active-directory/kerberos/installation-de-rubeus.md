---
description: >-
  Active Directory security notes for Rubeus Installation, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Rubeus Installation

### Objective

**Rubeus** is a Windows tool used to interact with Kerberos.

{% embed url="https://github.com/GhostPack/Rubeus#compile-instructions" %}

It can notably be used to perform:

* AS-REP Roasting ;
* Kerberoasting ;
* manipulation de tickets ;
* extraction d’informations Kerberos ;
* demandes de tickets.

### Compilation

In your lab, Rubeus is compiled with:

```
Visual Studio 2019
```

General steps:

1. installer Visual Studio 2019 ;
2. install the necessary .NET components;
3. open the Rubeus project in Visual Studio;
4. compiler le projet ;
5. retrieve the generated executable.

{% embed url="https://visualstudio.microsoft.com/thank-you-downloading-visual-studio/" %}

Exit path in your lab:

```bash
C:\Users\user1\Desktop\Rubeus-master\Rubeus\bin\Debug\Rubeus.exe
```

<figure><img src="../../.gitbook/assets/{335B9171-D1AA-4C9A-90FE-C460EFCBCEAE}.png" alt=""><figcaption></figcaption></figure>

### Functional test

Before execution, in the lab, the antivirus can block the tool.

Test :

{% code overflow="wrap" %}
```bash
.\Rubeus.exe -h
```
{% endcode %}

If the help output is displayed, the tool is working correctly.

<figure><img src="../../.gitbook/assets/{6EE80D8A-929C-4F0F-89EE-1DD3C8402E91}.png" alt=""><figcaption></figcaption></figure>
