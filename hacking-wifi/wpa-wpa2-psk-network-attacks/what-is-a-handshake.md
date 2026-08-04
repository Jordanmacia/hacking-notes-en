---
description: >-
  Understand the WPA/WPA2 exchange and capture it during an authorized
  assessment.
icon: handshake
---

# What Is a Handshake?

A WPA/WPA2 handshake is the authentication exchange between a client and an access point. It occurs when the client connects or reconnects to the network.

The capture contains cryptographic values. It does not contain the password in plain text.

### Passive capture

During an authorized assessment, wait for a natural reconnection. Keep the capture limited to the in-scope access point and channel.

### Active capture

An authorized lab can use an active technique to trigger a client reconnection. A targeted deauthentication test is one option when the access point and client are explicitly in scope.

### Later validation

Preserve the capture file and record its source, date, and scope. Then validate that the exchange is complete before continuing the authorized analysis.

{% hint style="info" %}
A handshake capture proves an authentication event. It does not prove password strength by itself.
{% endhint %}

<figure><img src="../../.gitbook/assets/image (448).png" alt=""><figcaption></figcaption></figure>
