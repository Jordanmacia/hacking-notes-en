---
title: "DOM-Based Open Redirect | PortSwigger"
description: >-
  DOM-Based Open Redirect notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: code-branch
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
# DOM-Based Open Redirect

### DOM-based Open Redirection

{% embed URL="https://portswigger.net/web-security/dom-based/open-redirection/lab-dom-open-redirection" %}

This lab contains an open redirection vulnerability on the DOM side. The goal is to exploit this vulnerability to redirect the victim to the exploit server.

**Vulnerable Fragment (back to blog button)**/
The action code associated with the button in the comments section is:

{% code overflow="wrap" %}
```javascript
onclick='returnUrl = /url=(https?:////.+)/.exec(location); location.href = returnUrl ? returnUrl[1] : "/"'
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{1424D7A8-D049-42F4-B8B1-47FA143FBA38}.png" alt=""><figcaption></figcaption></figure>

This script extracts a `URL` parameter from the current URL using a regular expression and redirects to its value if it exists; Otherwise it returns to the root (`/`).

**Operating principle**/
Simply add `&URL=<target>` to the post URL. When the user clicks on "back to blog", the script recovers this parameter and the browser is redirected to the supplied target.

**URL examples**

{% code overflow="wrap" %}
```
https://0a9700fa04b783118073038f00bc00eb.web-security-academy.net/post?postId=1&url=https://jord4n.pro
```
{% endcode %}

* — after loading, click  back to blog  redirects to `https://jord4n.pro`.

<figure><img src="../../.gitbook/assets/{77876782-7E83-4C36-8766-5A11B5AC71AB}.png" alt=""><figcaption></figcaption></figure>

For the lab (direct to the exploit server):

{% code overflow="wrap" %}
```
https://0a9700fa04b783118073038f00bc00eb.web-security-academy.net/post?postId=1&url=https://exploit-0abf00fb04aa83b480d502ca019900d1.exploit-server.net/
```
{% endcode %}
