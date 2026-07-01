---
description: >-
  Active Directory security notes for User enumeration with Kerberos, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# User enumeration with Kerberos

### Objective

Kerberos can be used to check if users exist in the domain.

This technique is useful because the KDC may respond differently depending on whether the user exists or not.

{% embed url="https://github.com/ropnop/kerbrute" %}

### Creating a list of users

We create a file:

{% code overflow="wrap" %}
```bash
user1
user2
test1
Administrator
Administrador
jordan
carlos
```
{% endcode %}

### Enumeration with Kerbrute

We use `kerbrute` to check valid users:

{% code overflow="wrap" %}
```bash
kerbrute userenum -d whoami.local --dc dc01.whoami.local usernames.txt
```
{% endcode %}

Result in the lab:

```
user1
user2
Administrador
```

This means that these accounts exist in the domain.

<figure><img src="../../.gitbook/assets/{215733D8-485D-40FF-84C3-034CCFA5C616}.png" alt=""><figcaption></figcaption></figure>
