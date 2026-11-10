---
title: "OAuth Login Bypass via Implicit Flow | PortSwigger"
description: >-
  OAuth Login Bypass via Implicit Flow notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# OAuth Login Bypass via Implicit Flow

### Authentication Bypass via OAuth Implicit Flow

{% embed URL="https://portswigger.net/web-security/OAuth/lab-oauth-authentication-bypass-via-OAuth-implicit-flow" %}

#### Lab Context

This lab uses a **OAuth** supplier to enable connection via a social network account. /
Due to an insufficient **validation on client application**, it is possible to connect to another user account **without knowing his password**.

Objective: to connect as **carlos** (email: `carlos@carlos-montoya.net`). /
Social media account available: `wiener:peter`.

#### Observations

* When attempting to log in, the application redirects to an OAuth page:
  * _“We are now redirecting you to login with social media...”_

<figure><img src="../../.gitbook/assets/image (185).png" alt=""><figcaption></figcaption></figure>

* After authentication on the OAuth domain and acceptance of permissions (profile + email), the application then sends a request to an internal endpoint, typically:
* `POST /authenticate`

<figure><img src="../../.gitbook/assets/image (186).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (187).png" alt=""><figcaption></figcaption></figure>

* This request contains a JSON of the type:

{% code overflow="wrap" %}
```json
{
"email":"wiener@hotdog.com",
"username":"wiener",
"token":"MkydN3cYAC6wsKXQJEd5tD3kW1nB9MoWqzdfhyL6BtE"
}
```
{% endcode %}

Key point: the application **trusts** the `email` and `username` fields transmitted by the customer, instead of **strictly** link these values to `token`.

```json
{
"email":"carlos@carlos-montoya.net",
"username":"carlos",
"token":"MkydN3cYAC6wsKXQJEd5tD3kW1nB9MoWqzdfhyL6BtE"
}
```

#### Exploitation

1. Normally connect via OAuth with the account **wiener**.
2. Intercept the request sent to `POST /authenticate`.
3. Change identity fields only, keeping the same `token`:

<figure><img src="../../.gitbook/assets/image (188).png" alt=""><figcaption></figcaption></figure>

4. Send the modified request.

#### Result

* The server responds **`302 Found`**, which indicates that the session is created and that the application considers the user authenticated.
* Then we get a session ** connected as Carlos**.

<figure><img src="../../.gitbook/assets/image (189).png" alt=""><figcaption></figcaption></figure>
