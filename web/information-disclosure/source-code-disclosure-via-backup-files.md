---
title: "Source Code Disclosure via Backup Files | PortSwigger"
description: >-
  Source Code Disclosure via Backup Files notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: eye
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
# Source Code Disclosure via Backup Files

### Source Code Disclosure via Backup Files

{% embed URL="https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-via-backup-files" %}

**Description of lab**

This lab exposes the source code of the application through **backup files** stored in a hidden directory. /
The objective is to identify and submit the **password of the database**, which is hardcoded in the disclosed source code.

**Operation stages**

**Discovery of content**/
Using **Burp Suite** (function  Discover Content ), we analyze the accessible paths of the application.

<figure><img src="../../.gitbook/assets/image (199).png" alt=""><figcaption></figcaption></figure>

**Identification of a sensitive directory**/
Analysis reveals the existence of a hidden directory named **backup**.

<figure><img src="../../.gitbook/assets/image (201).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (200).png" alt=""><figcaption></figcaption></figure>

**Access to backup files**/
In this directory, a backup file with an extension `.bk` is accessible. /
It contains ** Java code** explained.

<figure><img src="../../.gitbook/assets/image (202).png" alt=""><figcaption></figcaption></figure>

**Disclosed code analysis**/
The file reveals login information to a **PostgreSQL** database, with hardcoded credentials.

<figure><img src="../../.gitbook/assets/image (203).png" alt=""><figcaption></figcaption></figure>

```java
        ConnectionBuilder connectionBuilder = ConnectionBuilder.from(
                "org.postgresql.Driver",
                "postgresql",
                "localhost",
                5432,
                "postgres",
                "postgres",
                "eq77s9j4j4sa5a3m9iymzi9e2m8e68sj"
        ).withAutoCommit();
```
