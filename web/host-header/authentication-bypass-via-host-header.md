---
title: "Authentication Bypass via Host Header | PortSwigger"
description: >-
  Authentication Bypass via Host Header notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: globe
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
# Authentication Bypass via Host Header

### Host Header Authentication Bypass

{% embed URL="https://portswigger.net/web-security/host-header/exploiting/lab-host-header-authentication-bypass" %}

**Description of lab**

This lab is based on a bad server-side hypothesis: the user privilege level is determined based on the HTTP header value **Host**. /
By handling this header it is possible to access features reserved for the administrator.

** Target:**/
Go to the admin panel and delete user **carlos**.

** Initial behaviour observed**

When one tries to access the admin page with a standard request, access is denied.

Classical request:

```http
GET /admin HTTP/2
Host: 0aa100b30336117186f29ede001a0029.web-security-academy.net
```

Response: unauthorized access

<figure><img src="../../.gitbook/assets/{4B62D5F6-47B4-43E0-BF43-128A8E37AB47}.png" alt=""><figcaption></figcaption></figure>

**Vulnerability analysis**

The application seems to grant high privileges when the request comes from a host considered to be "internal" or trustworthy, e.g. **localhost**. /
No additional verification is performed to confirm the actual origin of the request.

```http
Host: 0aa100b30336117186f29ede001a0029.web-security-academy.net
```

<figure><img src="../../.gitbook/assets/{D870FDF8-AE94-45F6-AF36-3914D2F04AB3}.png" alt=""><figcaption></figcaption></figure>

**Exploitation**

Simply manually change the **Host** header value in the HTTP query.

Amended request:

```http
Host: localhost
```

Result: Authorized access to the administration panel

<figure><img src="../../.gitbook/assets/{D9A1CBB4-5DE0-4245-B55A-E1D004716379}.png" alt=""><figcaption></figcaption></figure>

**Final Action**

Once administrator access is obtained, it is possible to delete the target user:

```bash
/admin/delete?username=carlos
```

<figure><img src="../../.gitbook/assets/{213232A9-74E3-4DCB-A156-C15A888B25F2}.png" alt=""><figcaption></figcaption></figure>
