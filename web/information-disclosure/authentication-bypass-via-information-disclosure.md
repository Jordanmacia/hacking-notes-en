---
title: "Authentication Bypass via Information Disclosure | PortSwigger"
description: >-
  Authentication Bypass via Information Disclosure notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Authentication Bypass via Information Disclosure

### Authentication Bypass via Information Disclosure

{% embed URL="https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-authentication-bypass" %}

The application administration interface includes an authentication bypass mechanism. This is based on a custom HTTP header used by the front-end, but unknown a priori. /
To solve the lab, you need to identify the name of this header, use it to bypass authentication, access the administration interface and delete user **carlos**.

**Initial access to the administration interface**

An attempt to access the admin page directly via the `/admin` route returns the following message:

> _Admin interface only available to local users_

This indicates that access is restricted to requests from the local host.

<figure><img src="../../.gitbook/assets/image (204).png" alt=""><figcaption></figcaption></figure>

**Disclosure of information via TRACE method**

By sending an HTTP query with the `TRACE` method to `/admin`, the server returns more headers than needed.

```bash
TRACE /admin
```

<figure><img src="../../.gitbook/assets/image (205).png" alt=""><figcaption></figcaption></figure>

Among this information, a custom header is revealed:

```bash
X-Custom-Ip-Authorization
```

This header is used by the front-end to determine if the query comes from a local user.

**Contouring authentication**

Adding the following header to a query to `/admin`:

```bash
X-Custom-Ip-Authorization: 127.0.0.1
```

<figure><img src="../../.gitbook/assets/image (206).png" alt=""><figcaption></figcaption></figure>

the server considers the request local. /
The administration interface then becomes accessible without additional authentication.

**Final Exploitation**

Once connected to the administration panel, it is possible to remove the target user by accessing the following URL:

```bash
/admin/delete?username=carlos
```
