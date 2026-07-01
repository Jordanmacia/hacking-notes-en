---
description: >-
  Active Directory security notes for Collection with SharpHound, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Collection with SharpHound

#Collection with SharpHound

### Objective

**SharpHound** is the collector used by BloodHound.

It retrieves the Active Directory information necessary to create the graphs.

{% embed url="https://github.com/SpecterOps/BloodHound-Legacy/blob/master/Collectors/SharpHound.exe" %}

### Running on a Windows machine

On `WS01`, place `SharpHound.exe`, then execute:

{% code overflow="wrap" %}
```powershell
.\SharpHound.exe -c All
```
{% endcode %}

The `-c All` option collects all available categories.

Examples of data collected:

users ;\
groups ;\
ordinateurs ;\
sessions ;\
ACL ;\
administrateurs locaux ;\
GPO ;\
domain relationships.

<figure><img src="../../.gitbook/assets/image (3231).png" alt=""><figcaption></figcaption></figure>

### SharpHound result

SharpHound usually generates:

* a `.zip` file containing the data;
* sometimes a log file.

We then transfer the `.zip` file to the Linux machine, then import it into BloodHound by drag and drop.

<figure><img src="../../.gitbook/assets/image (3232).png" alt=""><figcaption></figcaption></figure>
