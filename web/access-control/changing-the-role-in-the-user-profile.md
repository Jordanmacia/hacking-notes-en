---
title: "Changing the Role in the User Profile | PortSwigger"
description: >-
  Changing the Role in the User Profile notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Changing the Role in the User Profile

### User Role Can Be Modified in User Profile

{% embed URL="https://portswigger.net/web-security/access-control/lab-user-role-can-be-modified-in-user-profile" %}

This lab contains an administration panel located at **/admin**, accessible only to connected users with a **roleid = 2**. /
The mission is to modify our own role, access the admin interface and delete user **carlos**.

1. We connect with the credentials provided:/
**wiener: peter**
2. In the profile section, the email address change is sent via a JSON request, for example:

```json
{
"email":"jordan@test.com"
}
```

The answer returns this data directly to JSON, which shows that no strict filtering is applied.

<figure><img src="../../.gitbook/assets/image (3097).png" alt=""><figcaption></figcaption></figure>

By injecting an additional parameter **roleid**, we test:

```json
{
"email":"jordan@test.com",
"roleid": 2
}
```

5. The server accepts this change and returns a **302 Found**, confirming that our role has been changed to **2**.
6. Once promoted administrator, we have access to **/admin**, where just use the functionality to **delete user&#x20;** **carlos**  and thus solve the lab.

<figure><img src="../../.gitbook/assets/image (248).png" alt="" width="563"><figcaption></figcaption></figure>
