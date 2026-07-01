---
description: >-
  Active Directory security notes for Pywerview, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Pywerview

### Objective

**Pywerview** is a Python alternative to PowerView.

It allows you to perform Active Directory enumeration from Linux.

### Get domain controllers

{% code overflow="wrap" %}
```bash
pywerview get-netdomaincontroller -u user1 --dc-ip 172.16.0.100 -p 'password'
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3217).png" alt=""><figcaption></figcaption></figure>

### Get users

{% code overflow="wrap" %}
```bash
pywerview get-netuser -u user1 --dc-ip 172.16.0.100 -p 'password'
```
{% endcode %}

### Get groups

{% code overflow="wrap" %}
```bash
pywerview get-netgroup -u user1 --dc-ip 172.16.0.100 -p 'password'
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3219).png" alt="" width="563"><figcaption></figcaption></figure>
