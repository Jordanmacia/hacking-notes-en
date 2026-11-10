---
title: "Password Filtering via Parameter Controlled Id | PortSwigger"
description: >-
  Password Filtering via Parameter Controlled Id notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Password Filtering via Parameter Controlled Id

### User ID Controlled by Request Parameter with Password Disclosure

{% embed URL="https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-password-disclosure" %}

This lab has a user profile page in which the current password appears in a pre-filled field, but masked by a  password  input. /
The user ID is controlled via a parameter in the URL, allowing arbitrary access to the profile of other accounts.

The goal is to retrieve the administrator password, then use it to delete the  carlos  user.

#### **Procedure Completed**

* Changing the URL parameter can show another user's profile:

```bash
/my-account?id=administrator
```

* The page loads the admin account data well, but the password appears in masked form ( type="password" ).
* Changing the field type in the HTML code on the client side to:

<figure><img src="../../.gitbook/assets/image (277).png" alt="" width="563"><figcaption></figcaption></figure>

Thus, it is possible to retrieve the administrator's password and connect with it to remove the  carlos  user from the admin interface.

* the password becomes visible in plain language.

<figure><img src="../../.gitbook/assets/image (278).png" alt="" width="563"><figcaption></figcaption></figure>
