---
title: "User ID Controlled by Unpredictable GUID Parameter | PortSwigger"
description: >-
  User ID Controlled by Unpredictable GUID Parameter notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: user-lock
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
# User ID Controlled by Unpredictable GUID Parameter

#### User ID Controlled by Parameter

{% embed URL="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-unpredictable-user-ids" %}

This lab presents a **horizontal privilege escalation** issue on the user account page. /
The particularity is that **users are identified by GUIDs**, i.e. long and random credentials, for example:

```bash
9e2f3fc0-7035-48ed-ad6d-f643690c7b9d
```

After connecting to the account **wiener:peter**, you can see your own GUID in the  My account  section.

<figure><img src="../../.gitbook/assets/image (268).png" alt=""><figcaption></figcaption></figure>

#### **Recovery of GUIDs Through Publications**

By browsing the site, we find in the **visible publications** the GUIDs of other users:

* The administrator's GUID appears on one of his posts.

<figure><img src="../../.gitbook/assets/image (269).png" alt=""><figcaption></figcaption></figure>

Similarly, we can recover the GUID from **carlos**.

<figure><img src="../../.gitbook/assets/image (270).png" alt=""><figcaption></figcaption></figure>

```bash
?userId=5abc76d3-7763-4be9-83d1-c6181bcdf0b5
```

#### **Operation: Access to Carlos Account**

The account page is accessible via a controllable parameter:

```bash
my-account?id=5abc76d3-7763-4be9-83d1-c6181bcdf0b5
```

By simply replacing our GUID with **carlos**, we get his account:

<figure><img src="../../.gitbook/assets/image (271).png" alt=""><figcaption></figcaption></figure>
