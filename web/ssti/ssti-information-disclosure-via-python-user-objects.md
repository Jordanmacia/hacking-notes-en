---
title: "SSTI Information Disclosure via Python User Objects | PortSwigger"
description: >-
  SSTI Information Disclosure via Python User Objects notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: brackets-curly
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
# SSTI Information Disclosure via Python User Objects

### Server-side Template Injection with Information Disclosure via User-supplied Objects

{% embed URL="https://portswigger.net/web-security/server-side-template-injection/exploiting/lab-server-side-template-injection-with-information-disclosure-via-user-supplied-objects" %}

The goal of the lab is to use an SSTI caused by the way an object has passed to the template to retrieve sensitive data, especially the secret key of the framework. /
We have an account: `content-manager: C0nt3ntM4n4g3r`.

#### Analysis and Identification of ITST

The first step is to cause an error in the template engine with the following expression:

```
{{}}
```

<figure><img src="../../.gitbook/assets/image (297).png" alt=""><figcaption></figcaption></figure>

* This confirms that we can inject server-side template code.

{% embed URL="https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Server%20Side%20Template%20Injection/Python.md#django---basic-injection" %}

Then try to display more debugging information by injecting:/
`{% debug %}`

```python
{% debug %}
```

* However, no interesting or sensitive information appears in the output.

<figure><img src="../../.gitbook/assets/image (298).png" alt=""><figcaption></figcaption></figure>

#### Recovery of Secret Key

* Since the object passed to the template gives access to the configuration, one tries to read directly the secret key of the framework via the parameters: /
`{{settings.SECRET_KEY}}`

```python
{{settings.SECRET_KEY}}
```

<figure><img src="../../.gitbook/assets/image (299).png" alt=""><figcaption></figcaption></figure>

* This expression reveals the **secret key** used by the framework.

This value is then submitted to the lab for validation.
