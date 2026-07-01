---
description: >-
  Active Directory security notes for Observing login sessions, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Observing login sessions

#### LogonSessions Tool

To see the connection sessions present on the machine, we use the tool:

```bash
.\logonsessions.exe
```

This tool allows you to observe the different active sessions on the system.

We can see, for example:

* a standard user session;
* une session administrateur ;
* a network session;
* une session de service.

<figure><img src="../../.gitbook/assets/image (3290).png" alt=""><figcaption></figcaption></figure>

#### Show related processes

To view processes related to logon sessions:

```bash
.\logonsessions.exe -p
```

The `-p` option allows you to associate processes with login sessions.

This helps understand which processes use which security context.

<figure><img src="../../.gitbook/assets/image (3291).png" alt=""><figcaption></figcaption></figure>

#### Example observation

In the lab, when a domain administrator connects to a remote share:

```bash
cd \\WS01\c$
```

<figure><img src="../../.gitbook/assets/image (3293).png" alt=""><figcaption></figcaption></figure>

We can observe a session of the type:

```bash
Logon Type : Network
Authentication Package : Kerberos
```

This indicates that network access was achieved via Kerberos.

<figure><img src="../../.gitbook/assets/image (3294).png" alt=""><figcaption></figcaption></figure>
