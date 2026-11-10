---
title: "WebSocket Handshake Manipulation | PortSwigger"
description: >-
  WebSocket Handshake Manipulation notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: plug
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
# WebSocket Handshake Manipulation

### Manipulating the WebSocket Handshake to Exploit Vulnerabilities

{% embed URL="https://portswigger.net/web-security/websockets/lab-manipulating-handshake-to-exploit-vulnerabilities" %}

This online shop has real-time chat functionality based on **WebSockets**. /
An XSS filter is present: it is aggressive but has exploitable faults.

A chat field allows you to send messages that are displayed in real time on the support agent side.

<figure><img src="../../.gitbook/assets/{BD656235-BB53-498B-9FDC-C64F9A2A7784}.png" alt=""><figcaption></figcaption></figure>

#### Initial XSS Filter Test

When sending the following payload into the chat:

```javascript
<img src=0 onerror=alert(0)>
```

The server responds with the message:

* **Attack detected: Event handler**
* WebSocket connection is immediately **closed**.

<figure><img src="../../.gitbook/assets/{880823DF-F5A4-4802-9978-933D5A8B289D}.png" alt=""><figcaption></figcaption></figure>

After simply reloading the page, the following message appears:

* **This address is blacklisted**

The IP address is therefore temporarily blocked.

<figure><img src="../../.gitbook/assets/{2816FFE2-3D7D-4A5E-B5D4-067DBDF33F7A}.png" alt=""><figcaption></figcaption></figure>

#### Contouring Blacklisting

Adding the following HTTP header when establishing the WebSocket handshake:

```http
X-Forwarded-For: 0.0.0.0
```

<figure><img src="../../.gitbook/assets/{945882E2-E46A-4509-9A6D-D108717481CB}.png" alt=""><figcaption></figcaption></figure>

The server again accepts the connection. /
To avoid having to add manually each time, this header is configured **permanently in the proxy**.

<figure><img src="../../.gitbook/assets/{F1745B76-CF31-4A2D-A7F3-676136BE4FD5}.png" alt=""><figcaption></figcaption></figure>

#### XSS Filter Contouring

Once the connection is restored, the payload is slightly modified to bypass the filter:

```javascript
<img src=0 OnErrOR=alert`0`>
```

<figure><img src="../../.gitbook/assets/{0C6DB5F8-6777-4263-AAFA-086A9424FF9B}.png" alt=""><figcaption></figcaption></figure>

This change of breakage and syntax allows to bypass the detection.

<figure><img src="../../.gitbook/assets/{46B6F48D-4B77-4AAC-A4B4-F12D6FD070A6}.png" alt=""><figcaption></figcaption></figure>
