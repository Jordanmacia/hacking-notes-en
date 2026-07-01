---
description: >-
  Active Directory security notes for Extraction of the SAM database, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Extraction of the SAM database

### What is SAM?

The **SAM**, or **Security Account Manager**, is a local Windows database containing the machine's local accounts.

It contains information related to:

* to local users;
* to local groups;
* aux hashes des comptes locaux.

### Access required

To access SAM, elevated privileges are required.

In the lab, we use:

```bash
privilege::debug

token::elevate
```

The objective is to move into a more privileged context in order to access local secrets.

<figure><img src="../../.gitbook/assets/{4114D558-5DFC-47E4-B42F-C62F694DB477}.png" alt=""><figcaption></figcaption></figure>

### SAM Dump

In the lab:

```bash
lsadump::sam
```

This command allows you to extract information from the local SAM database.

<figure><img src="../../.gitbook/assets/{9D4AA135-7EFE-4A48-9F49-26BD3789698E}.png" alt=""><figcaption></figcaption></figure>
