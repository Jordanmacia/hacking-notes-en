---
title: "Cheating the Cache with Delimiters in the Path | PortSwigger"
description: >-
  Cheating the Cache with Delimiters in the Path notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Cheating the Cache with Delimiters in the Path

### Exploiting Path Delimiters for Web Cache Deception

{% embed URL="https://portswigger.net/web-security/web-cache-deception/lab-wcd-exploiting-path-delimiters" %}

#### Context

**Lab:**  Operation path limits for web cache deception /
**Objective:** recover the ** API key** from user **carlos**. /
**Access provided:** possible connection with `wiener:peter`. /
**Help:** a list of possible delimiters is provided by the lab.

{% embed URL="https://portswigger.net/web-security/web-cache-deception/wcd-lab-delimiter-list" %}

<figure><img src="../../.gitbook/assets/{1E6EFECE-A0F3-4DF6-9D0E-1A6EBE6482B1}.png" alt=""><figcaption></figcaption></figure>

#### Initial Observation

* On the **My account** page, we see a sign that clearly displays our own API key**.
* In the background, normal access triggers a request:

```bash
GET /my-account HTTP/2
```

In this case, **the answer is not served from the cache** (no visible/interpreted cache behavior).

<figure><img src="../../.gitbook/assets/{E95ADD51-26B1-4D3C-A48F-3A6C758D04ED}.png" alt=""><figcaption></figcaption></figure>

#### Test of Delimiters

* By adding a ** semicolon** `;` in the path, the ** application still interprets the route** to `my-account`, but this time **with cache behavior**.

Using **Intruder**, we check several delimiters, and we find that **the semicolon works**.

<figure><img src="../../.gitbook/assets/{8DFE85D2-8813-472D-AD26-0AB0AF4E77B9}.png" alt=""><figcaption></figcaption></figure>

Example of a valid path:

* `/my-account;test.js`

<figure><img src="../../.gitbook/assets/image (80).png" alt=""><figcaption></figcaption></figure>

#### Exploitation

Purpose: Make sure that the victim visits a trapped URL to make the **/my-account** response ** cached** and then reread it with another variant to get the **carlos** data.

From the**Exploit Server**, the victim is redirected to:

```javascript
<script>
    document.location="https://0a5e005c048218fb80a3f0ec00c2000d.web-security-academy.net/my-account/my-account;test.js";
</script>
```

<figure><img src="../../.gitbook/assets/{F05779E6-A4C1-45E9-BE49-3D311E98BCA0}.png" alt=""><figcaption></figcaption></figure>

#### Recovery of API Key

* Then we change the URL and access:
* `/my-account;jordan.js`

This answer then contains **the carlos API key**.

<figure><img src="../../.gitbook/assets/{44422477-9CA3-462E-8C7E-951F71853DB6}.png" alt=""><figcaption></figcaption></figure>
