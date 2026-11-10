---
title: "SameSite Lax Bypass via Method Override | PortSwigger"
description: >-
  SameSite Lax Bypass via Method Override notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: repeat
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
# SameSite Lax Bypass via Method Override

### SameSite Lax Bypass via Method Override

{% embed URL="https://portswigger.net/web-security/CSRF/bypassing-samesite-restrictions/lab-samesite-lax-bypass-via-method-override" %}

The lab's email address change feature is vulnerable to a CSRF attack. The site uses SameSite=Lax, but it is possible to bypass this protection by forcing the POST method query via a d-override parameter (`&_method=POST`) in the URL.

** Objective**/
Hosting a charge (exploited) on the exploit server that performs a request to change the email address to the victim's name to resolve the lab.

**Credentials (test account)**/
`wiener: peter`

<figure><img src="../../.gitbook/assets/{2A75D4A2-7EC1-4A62-9294-5A892446CA45}.png" alt=""><figcaption></figcaption></figure>

* A GET request to the email changeendpoint returns that the method is not allowed.
* Adding the `&_method=POST` parameter in the URL causes the request to be accepted (the site accepts the override to treat the request as a POST), which allows to execute the action despite SameSite=Lax.

```
&_method=POST
```

<figure><img src="../../.gitbook/assets/{9E85C77F-0B42-4F43-BE0C-FC97D0E7FE73}.png" alt=""><figcaption></figcaption></figure>

#### **Exploit Server Payload**

The following script redirects the victim to the change URL of the e-mail by including the override parameter to force a POST:

```javascript
<script>
  location="https://0af800380365a127808f0396006100a2.web-security-academy.net/my-account/change-email?email=hacked%40test.com&_method=POST";
</script>
```
