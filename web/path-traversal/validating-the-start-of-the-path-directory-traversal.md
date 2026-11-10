---
title: "Validating the Start of the Path Directory Traversal | PortSwigger"
description: >-
  Validating the Start of the Path Directory Traversal notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: folder-tree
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
# Validating the Start of the Path Directory Traversal

### File Path Traversal, Validation of Start of Path

{% embed URL="https://portswigger.net/web-security/file-path-traversal/lab-validate-start-of-path" %}

The application transmits the entire file path via a query parameter and only checks that this path **starts** with the expected folder. This validation is insufficient: by adding  after  the allowed prefix, it is possible to access arbitrary files.

#### **Analysis**

The  filename  parameter directly includes an absolute path, for example:

```bash
/var/www/images
```

<figure><img src="../../.gitbook/assets/image (254).png" alt=""><figcaption></figcaption></figure>

If one tries a classic crossing:

```bash
../../../../../etc/passwd
```

application blocks it.

But if we provide **the expected path**, followed by `../` sequences to get out, validation fails to detect escape:

As the path starts well with `/var/www/images/`, the check is satisfied, but the final resolution actually points to `/etc/passwd`.

```bash
/var/www/images/../../../../../etc/passwd
```

<figure><img src="../../.gitbook/assets/image (255).png" alt=""><figcaption></figcaption></figure>
