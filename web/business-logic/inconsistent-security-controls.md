---
title: "Inconsistent Security Controls | PortSwigger"
description: >-
  Inconsistent Security Controls notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: lightbulb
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
# Inconsistent Security Controls

### Inconsistent Security Controls

{% embed URL="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-inconsistent-security-controls" %}

**Lab objective**

This lab has a logical flaw associated with inconsistent safety checks. /
Arbitrary users can access administrative features normally reserved for company employees. /
The goal is to access the administration panel and delete the user **carlos**.

**Observation initiale**

When attempting to access the administration interface directly, the following message will appear:

> _Admin interface only available if logged in as a DontWannaCry user_

Access to `/admin` is therefore restricted to users belonging to the **DontWannaCry** domain.

<figure><img src="../../.gitbook/assets/image (221).png" alt=""><figcaption></figcaption></figure>

**Registration attempt**

A new user is registered using:

* **User name**: `DontWannaCry` (already existing)
* **Email address**: an address controlled by the attacker/
`attacker@exploit-0a2500bc04ce231c81841ade012e0049.exploit-server.net`

<figure><img src="../../.gitbook/assets/image (224).png" alt=""><figcaption></figcaption></figure>

After submitting the form, the application indicates:

> _Please check your emails for your account registration link_

<figure><img src="../../.gitbook/assets/image (225).png" alt=""><figcaption></figcaption></figure>

**Account Validation**

A confirmation email is received with a link containing a token.

{% embed URL="https://0ac400f2044923b281a81b2300060028.web-security-academy.net/register?temp-registration-token=cnyBSoUY8zSqGW5HAwJ1SDZ7s7JvLRYP" %}

<figure><img src="../../.gitbook/assets/image (226).png" alt=""><figcaption></figcaption></figure>

The credentials used are:

* **User**: `DontWannaCry`
* **Password**: `jordan`

The connection works properly.

<figure><img src="../../.gitbook/assets/image (227).png" alt=""><figcaption></figcaption></figure>

**Email Address Modification**

Once logged in, you change the account email address without any additional validation, using:

```bash
jordan@dontwannacry.com
```

There is no control over the legitimacy of this change.

<figure><img src="../../.gitbook/assets/image (228).png" alt=""><figcaption></figcaption></figure>

**Access to the administration interface**

After changing the email, the user is now considered to belong to the domain **DontWannaCry**. /
Access to the `/admin` interface is then allowed.

<figure><img src="../../.gitbook/assets/image (229).png" alt=""><figcaption></figcaption></figure>
