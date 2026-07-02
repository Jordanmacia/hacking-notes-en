---
description: >-
  Active Directory security notes for Creating a Service Account for the Lab, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Creating a Service Account for the Lab

### Creation of the SPN

In your lab, we create a service user:

```bash
MailSrv
```

Then we associate an SPN with it:

{% code overflow="wrap" %}
```bash
setspn -S MailSrv/MS01.corp.local MailSrv
```
{% endcode %}

### Check SPN

With PowerView:

```bash
Get-NetUser -Identity MailSrv | select serviceprincipalname
```

Result :

> MailSrv/MS01.corp.local

### List all users with SPN

{% code overflow="wrap" %}
```bash
Get-NetUser -SPN
```
{% endcode %}

This command returns users with an SPN, therefore potentially kerberoastable.

<figure><img src="../../.gitbook/assets/{5C21CEC0-80B0-412A-8A08-04681A90176B}.png" alt=""><figcaption></figcaption></figure>
