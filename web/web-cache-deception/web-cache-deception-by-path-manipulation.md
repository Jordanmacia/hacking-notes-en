---
title: "Web Cache Deception via Path Manipulation | PortSwigger"
description: >-
  Web Cache Deception via Path Manipulation notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: shield-halved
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
# Web Cache Deception via Path Manipulation

### Exploiting Path Mapping for Web Cache Deception

{% embed URL="https://portswigger.net/web-security/web-cache-deception/lab-wcd-exploiting-path-mapping" %}

#### Objective of the Lab

Recover ** API key** from user **carlos**. /
Provided credentials: **wiener:peter**.

#### Observations

* In **My account** (my-account), the ** API key** appears **in plain** for our own user.

<figure><img src="../../.gitbook/assets/{6D0C2C89-1F6B-48CA-B915-C9EDF0F5E9DE}.png" alt=""><figcaption></figcaption></figure>

* Initially, there is no direct indication (in the answer) that there is **caching**.

<figure><img src="../../.gitbook/assets/{A44A17EA-B46B-4E3B-89DF-96104A9B1F59}.png" alt=""><figcaption></figcaption></figure>

* However, by adding segments to the URL, the application continues to display the **my-account** page, suggesting a **mapping logic of routes** potentially compatible with cache.

Examples tested:

* `/my-account/TESTTTTTT` → The application always treats this as **my-account**

<figure><img src="../../.gitbook/assets/{3B320FBE-E2BE-43DB-8AEC-6223464C1F8E}.png" alt=""><figcaption></figcaption></figure>

* `/my-account/TESTTT.js` → extension **.js** is accepted and interpreted (useful to deceive cache rules)

<figure><img src="../../.gitbook/assets/image (3133).png" alt=""><figcaption></figcaption></figure>

From the**Exploit Server**, force a victim to load a URL of the type "static" pointing to  my-account:

{% code overflow="wrap" %}
```javascript
<script>
    document.location="https://0afd005204a0683b803d1ce200320070.web-security-academy.net/my-account/jordan.js";
</script>
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{6ABD89DC-A971-48F3-8542-76823C922CFC}.png" alt=""><figcaption></figcaption></figure>

1. By visiting:
* `/my-account/jordan.js`/
one gets an answer that displays the ** carlos API key**.

#### Result

The API key for **carlos** is displayed via a camouflaged URL (with `.js` extension) which allows you to take advantage of the cache/routing behavior (`/my-account/<quelque_chose>.js`).

<figure><img src="../../.gitbook/assets/{A88CD920-5D43-48A2-834E-F59F2D901B5F}.png" alt=""><figcaption></figcaption></figure>
