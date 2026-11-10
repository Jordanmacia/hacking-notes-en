---
title: "Basic SSRF Against the Local Server | PortSwigger"
description: >-
  Basic SSRF Against the Local Server notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: server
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
# Basic SSRF Against the Local Server

### Basic SSRF Against the Local Server

{% embed URL="https://portswigger.net/web-security/SSRF/lab-basic-SSRF-against-localhost" %}

This lab offers a stock verification feature that questions an internal service. /
The objective is to modify the URL used by this check to access the administration interface available on `HTTP://localhost/admin` and then delete the user **carlos**.

#### **Analysis and Exploitation**

The **stockApi** parameter sends a query to an internal URL:

```bash
stockApi=http://stock.weliketoshop.net:8080/product/stock/check?productId=1&storeId=1
```

By intercepting the request, it is possible to replace this URL with a local target. /
The server correctly processes the following value:

```javascript
stockApi=http://localhost/admin
```

<figure><img src="../../.gitbook/assets/image (337).png" alt=""><figcaption></figcaption></figure>

This allows to display the administration interface.

#### **Deletion of the User**

In the HTML code of the admin interface, we observe the parameter used to delete a user:

```
/admin/delete?username=carlos
```

<figure><img src="../../.gitbook/assets/image (338).png" alt=""><figcaption></figcaption></figure>
