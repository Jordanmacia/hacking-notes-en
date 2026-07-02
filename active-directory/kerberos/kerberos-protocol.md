---
description: >-
  Active Directory security notes for Kerberos Protocol, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Kerberos Protocol

#### Definition

**Kerberos** is the default authentication protocol in a Windows Active Directory environment.

It is based on a **ticket** system allowing users to prove their identity without sending their password in clear text or repeatedly over the network.

The objective is to enable secure authentication between:

* a user;
* a domain controller;
* a network service or resource.
