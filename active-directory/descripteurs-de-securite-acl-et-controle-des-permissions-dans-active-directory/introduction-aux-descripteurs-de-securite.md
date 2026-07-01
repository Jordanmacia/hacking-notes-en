---
description: >-
  Active Directory security notes for Introduction to Security Descriptors, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Introduction to Security Descriptors

In Active Directory, each object has a **security descriptor**.

An object can be, for example:

* a user;
* a group;
* un ordinateur ;
* an organizational unit;
* une GPO ;
* an Active Directory container.

The security descriptor defines **who owns the object** and **who can perform actions on it**.

It notably contains:

* the owner of the object;
* the permissions applied to the object;
* audit rules;
* access control entries.

<figure><img src="../../.gitbook/assets/image (3243).png" alt=""><figcaption></figcaption></figure>
