---
description: >-
  Active Directory security notes for Creating a vulnerable environment with
  VulnAD, covering enumeration, Kerberos, credentials, ACL abuse, lateral
  movement, exploitation workflow, and validation steps
icon: shield-halved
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

# Creating a vulnerable environment with VulnAD

In this lab, we use a script to intentionally create vulnerable users, groups and permissions in Active Directory.

The objective is to be able to practice:

* identify weak ACLs;
* understand privilege paths;
* exploit poorly configured permissions;
* visualize relationships in BloodHound.

Load the script:

{% embed url="https://github.com/safebuffer/vulnerable-AD/blob/master/vulnad.ps1" %}

{% code overflow="wrap" %}
```powershell
. ./vulnap.ps1
```
{% endcode %}

Then we execute:

```powershell
Invoke-VulnAD -UsersLimit 100 -DomainName "whoami.local"
```

<figure><img src="../../.gitbook/assets/image (3247).png" alt=""><figcaption></figcaption></figure>

This command creates several objects in the domain:

* users;
* groups;
* permission relationships;
* Vulnerable ACLs;
* exploitable privilege paths.

<figure><img src="../../.gitbook/assets/image (3248).png" alt=""><figcaption></figcaption></figure>
