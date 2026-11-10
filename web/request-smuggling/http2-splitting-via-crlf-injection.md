---
title: "HTTP/2 Request Splitting via CRLF Injection | PortSwigger"
description: >-
  HTTP/2 Request Splitting via CRLF Injection notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: arrow-right-arrow-left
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
# HTTP/2 Request Splitting via CRLF Injection

### HTTP/2 Request Splitting via CRLF Injection

{% embed URL="https://portswigger.net/web-security/request-smuggling/advanced/lab-request-smuggling-h2-request-splitting-via-crlf-injection" %}

The front-end downgrades HTTP/2 requests to HTTP/1 and does not properly clean the headers. /
This flaw allows a  request splitting  attack, used here to poison the response line and access the administration panel to remove user **carlos**. /
An administrator connects every **10 seconds** and the back-end connection is reset every **10 requests**, making it easy to get back on a clean connection.

* Even if the query is poorly formed, the server does not return any error message.
* Example of attempt in HTTP/2:

```http
POST / HTTP/2
Host: 0a28000a0454ccd8800dee4e00990069.web-security-academy.net
Tranfer-Encoding: chunked

3
abc
X


```

No errors are generated.

* Added a custom header to **Request Headers** (Burp):

```http
Name:
test
Value:
test
Transfer-Encoding: chunked
```

<figure><img src="../../.gitbook/assets/{0A5FD0EE-1A91-458D-9F1E-BBD73ABC0F88}.png" alt=""><figcaption></figcaption></figure>

* With a GET request containing a body, the server specifies that GET cannot carry a body, which confirms that some validations exist but remain insufficient for injected headers.

<figure><img src="../../.gitbook/assets/{A0203264-F761-42F9-8C20-92EC37260A94}.png" alt=""><figcaption></figcaption></figure>

#### CRLF Injection via HTTP/2 Headers

By placing the headers controlled via HTTP/2, the CRLF injection is accepted. /
You can then insert an additional query after the legitimate request during the downgrade to HTTP/1.

Example smuggled payload:

```http
GET / HTTP/2
Host: 0a28000a0454ccd8800dee4e00990069.web-security-academy.net


```

<figure><img src="../../.gitbook/assets/{4A6F694D-B7C1-4688-B640-C53605E37F17}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{45299CA4-8B92-438C-A16A-81248ADC504E}.png" alt=""><figcaption></figcaption></figure>

#### Exploitation

1. Inject a smuggled query targeting:/
**GET / HTTP Admin/1.1**

<figure><img src="../../.gitbook/assets/{48C15764-C6B1-414B-9F0F-41B2496BB7FB}.png" alt=""><figcaption></figcaption></figure>

* Send multiple requests so that the administrator triggers the trapped response.

```http
test

GET /admin HTTP/1.1
Host: 0a28000a0454ccd8800dee4e00990069.web-security-academy.net
```

* Intercept the back-end request /admin containing the ** admin session cookie**.

<figure><img src="../../.gitbook/assets/{5B9706DF-9860-4B02-859D-1CBB6797028D}.png" alt=""><figcaption></figcaption></figure>

1. Reuse this stolen session to access the admin panel.
2. From the panel, delete user **carlos**.

<figure><img src="../../.gitbook/assets/{CAD15DFB-815C-443B-B0AB-28ABAA1E0FFC}.png" alt=""><figcaption></figcaption></figure>
