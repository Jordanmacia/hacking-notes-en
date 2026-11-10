---
title: "Information Disclosure via Version Control History | PortSwigger"
description: >-
  Information Disclosure via Version Control History notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Information Disclosure via Version Control History

### Information Disclosure in Version Control History

{% embed URL="https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-in-version-control-history" %}

**Description of lab**

This lab exposes sensitive information through the history of a version control repository. /
The goal is to retrieve the user's password **administrator**, then log in with this account to delete user **carlos**.

**Initial analysis**

By exploring the application, we see the presence of a directory **`.git`** accessible directly from the web server.

<figure><img src="../../.gitbook/assets/image (207).png" alt=""><figcaption></figcaption></figure>

This indicates that the complete Git repository is publicly displayed, potentially enabling the source and history of the changes to be retrieved.

{% embed URL="https://github.com/arthaud/git-dumper" %}

**Exploitation**

**Git Repository Extraction**/
The  git-dumper  tool is used to download the contents of the `.git` directory:

```bash
git-dumper https://0a7800030384626580b39ee5001e00b1.web-security-academy.net/.git .git
```

<figure><img src="../../.gitbook/assets/image (208).png" alt=""><figcaption></figcaption></figure>

**Analysis of commit history**/
Once the repository has been reconstructed locally, the history of the commit is consulted:

```bash
git log
```

The analysis reveals that a commit contains the removal of an administrator password.

<figure><img src="../../.gitbook/assets/image (209).png" alt=""><figcaption></figcaption></figure>

**Inspection of differences**/
The exact content of this commit is reviewed to identify the deleted information:

```bash
git log -p ab875bcd9cf3ea84ad6af9471521aea4c3a1852d
```

The differences displayed make it possible to find the user's password **administrator**.

* q0b3xu3ko6pqcqdjofrq

<figure><img src="../../.gitbook/assets/image (210).png" alt=""><figcaption></figcaption></figure>
