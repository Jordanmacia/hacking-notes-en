---
description: >-
  Active Directory security notes for Primary and Impersonation Tokens, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: key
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

# Primary and Impersonation Tokens

#### Primary Token

Each process has a **primary token**.

This token describes the security context of the user account associated with the process.

By default, Windows uses this token when a process interacts with a secure object.

#### Impersonation Token

A thread can also use an **impersonation token**.

Impersonation allows a thread to temporarily act with the security context of another user or client.

A thread that impersonates a client can therefore have:

* a primary token;
* an impersonation token.
