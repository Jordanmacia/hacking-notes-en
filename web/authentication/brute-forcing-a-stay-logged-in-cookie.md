---
title: "Brute Forcing a Persistent Session Cookie | PortSwigger"
description: >-
  Brute Forcing a Persistent Session Cookie notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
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
# Brute Forcing a Persistent Session Cookie

### Brute-forcing a Stay-logged-in Cookie

{% embed URL="https://portswigger.net/web-security/authentication/other-mechanisms/lab-brute-forcing-a-stay-logged-in-cookie" %}

This lab allows users to stay connected even after they have closed their browsers. The cookie used for this feature is vulnerable to brute force. /
To solve the lab, you need to brute-force Carlos' cookie to access its  My account  page.

**Provided credentials:** `wiener:peter`/
** Name of victim:** `carlos`

{% embed URL="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

### **Analysis of the Mechanism

When you check the automatic reconnection option, the following query is sent:

```bash
username=wiener&password=peter&stay-logged-in=on
```

<figure><img src="../../.gitbook/assets/{8D6D842C-F790-48A4-AC29-DCAC18AD2362}.png" alt=""><figcaption></figcaption></figure>

The server then returns a cookie named **stay-logged-in**, whose content is encoded in Base64:

```bash
d2llbmVyOjUxZGMzMGRkYzQ3M2Q0M2E2MDExZTllYmJhNmNhNzcw
```

<figure><img src="../../.gitbook/assets/{469300F7-6C16-42BF-BFBF-D1F5254966AE}.png" alt=""><figcaption></figcaption></figure>

After decoding, we obtain:

```bash
wiener:51dc30ddc473d43a6011e9ebba6ca770
```

<figure><img src="../../.gitbook/assets/{A01AF79D-B838-4252-9A86-46AF6B0F52A7}.png" alt=""><figcaption></figcaption></figure>

The cookie structure is therefore:

{% embed URL="https://crackstation.net/" %}

By checking the hash via CrackStation, we discover that it corresponds to the value **peter** in MD5.

<figure><img src="../../.gitbook/assets/{D57F01BA-3A29-45F7-941E-1FB71CEC1E8A}.png" alt=""><figcaption></figcaption></figure>

### **Brute-Force Setup**

1. Send the cookie query to **Burp Intruder** and select the cookie value as the injection area.

<figure><img src="../../.gitbook/assets/{76698D2C-E70F-4B1E-9243-AD759C812CBE}.png" alt=""><figcaption></figcaption></figure>

In  Payload Processing:

* add a transformation generating a hash **MD5**;

<figure><img src="../../.gitbook/assets/{37EC0F27-0B9F-452D-A041-F54DCC9686B5}.png" alt=""><figcaption></figcaption></figure>

* add a prefix: `carlos:`

<figure><img src="../../.gitbook/assets/{31EB1BB3-3F24-4857-8A42-9EB6DD7560B6}.png" alt=""><figcaption></figcaption></figure>

* encode all in **Base64**.

<figure><img src="../../.gitbook/assets/{66EDA515-67B1-4141-9D92-0F5468F7B5AB}.png" alt=""><figcaption></figcaption></figure>

1. Load the password list in  Payload Settings.

<figure><img src="../../.gitbook/assets/{384D96E6-8DA0-471A-B2E9-6322A26999EB}.png" alt=""><figcaption></figcaption></figure>

During the attack, an answer **200** indicates the right cookie for Carlos.

<figure><img src="../../.gitbook/assets/{2EF935E2-69B3-4161-9DAA-A69B9D416457}.png" alt=""><figcaption></figcaption></figure>

The cookie obtained is:

```bash
Y2FybG9zOjdkOGJjNWYxYThkMzc4N2QwNmVmMTFjOTdkNDY1NWRm
```

Decoding

{% code overflow="wrap" %}
```bash
echo -n "Y2FybG9zOjdkOGJjNWYxYThkMzc4N2QwNmVmMTFjOTdkNDY1NWRm" | base64 -d ;echo
```
{% endcode %}

* carlos:7d8bc5f1a8d3787d06ef11c97d4655df

By checking this hash on CrackStation, we find that the associated password is **taylor**.

<figure><img src="../../.gitbook/assets/{C16A22DF-86A3-40CA-8F61-B58E8B3F5D69}.png" alt=""><figcaption></figcaption></figure>
