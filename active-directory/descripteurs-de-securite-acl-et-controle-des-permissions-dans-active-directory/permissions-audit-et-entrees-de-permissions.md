---
description: >-
  Active Directory security notes for Permissions, Auditing, and ACEs, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Permissions, Auditing, and ACEs

In the advanced security settings of an Active Directory object, there are generally several important parts.

#### Permissions

The **Permissions** tab displays users or groups who have rights to the object.

Exemples de permissions possibles :

* read the object;
* modifier certains attributs ;
* change the owner;
* modifier les permissions ;
* add members to a group;
* delete the object.

<figure><img src="../../.gitbook/assets/image (3244).png" alt=""><figcaption></figcaption></figure>

#### Audit

The **Audit** tab allows you to define which accesses must be logged.

It is used to keep track of when a user performs certain actions on the object.

Exemples :

* tentative de lecture ;
* modification ;
* changement de permissions ;
* suppression ;
* Access denied.

<figure><img src="../../.gitbook/assets/image (3245).png" alt=""><figcaption></figcaption></figure>

#### Permission entries

**Permissions entries** correspond to the detailed lines present in an ACL.

Each entry is called an **ACE**, or **Access Control Entry**.

Une ACE indique :

* the user or group concerned;
* the type of access;
* the rights granted;
* the object concerned;
* whether the permission is inherited or not.
