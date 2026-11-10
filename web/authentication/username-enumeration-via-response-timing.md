---
title: "Username Enumeration via Response Timing | PortSwigger"
description: >-
  Username Enumeration via Response Timing notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Username Enumeration via Response Timing

### Username Enumeration via Response Timing

{% embed URL="https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-response-timing" %}

This lab is vulnerable to user name enumeration based on response time. To resolve it, you need to identify a valid user name, perform a raw force attack on your password, and then access your account page.

```bash
Your credentials: wiener:peter
```

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-usernames" %}

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

### **Initial Analysis**

When testing a large number of passwords, the application displays an error message indicating that an excessive number of attempts has been detected.

<figure><img src="../../.gitbook/assets/{94C85D5E-85D5-4FD4-A779-8BCC8351A49E}.png" alt="" width="477"><figcaption></figcaption></figure>

To circumvent this protection, the following header is added:

```bash
X-Forwarded-For: 127.0.0.2
```

### **Response Time Measurement**

Send a request with an extremely long **password** for user `wiener`:

{% code overflow="wrap" %}
```bash
username=wiener&password=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
```
{% endcode %}

It is then observed that the answer takes about **3 seconds** to arrive.

On the other hand, if the same request is sent with an invalid user name**, the answer is **quasi instant**:

```bash
username=dwdwd&password=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
```

This difference therefore makes it possible to distinguish a valid **username** from a invalid.

#### **List with Intruder**

In Intruder, we use the **Pitchfork** technique.

* First position: list of **usernames** to be tested

<figure><img src="../../.gitbook/assets/{6B917060-177C-43FB-BC6C-A9A265F7CEFA}.png" alt=""><figcaption></figcaption></figure>

Second position: list of **different IP addresses** sent to `X-Forwarded-For`

<figure><img src="../../.gitbook/assets/{4501EB8A-7BA4-4D12-A530-6A2BCF8616AF}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{0E72DC9F-1194-4CC3-BE7B-27566B70ACC9}.png" alt=""><figcaption></figcaption></figure>

The field **response completed** is analyzed:

Responses associated with a valid user have significantly higher time (Apache indicates a much larger value).

<figure><img src="../../.gitbook/assets/{863369CA-5117-4A5C-8AE6-F62933497E92}.png" alt=""><figcaption></figcaption></figure>

This allows to identify the correct user.

#### ** Brute Password Strength**

After finding the valid user name, you start the attack on your password.

<figure><img src="../../.gitbook/assets/{C272F45E-E8D1-463F-9DD9-995AB7B1B41C}.png" alt=""><figcaption></figcaption></figure>

We note that the attempt with the password **chelsea** produces a different answer: a **302 Found**, sign that authentication is successful.

<figure><img src="../../.gitbook/assets/{122670AB-B019-411C-BF83-2B4DA65EB3EF}.png" alt=""><figcaption></figcaption></figure>

Access to the account is then confirmed.

<figure><img src="../../.gitbook/assets/{815C9DA3-77D7-4CCE-8B13-27F346874840}.png" alt=""><figcaption></figcaption></figure>
