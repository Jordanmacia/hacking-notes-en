---
title: "Insecure Direct References to Objects | PortSwigger"
description: >-
  Insecure Direct References to Objects notes for PortSwigger Web Security Academy labs, including exploitation workflow, payload testing, Burp Suite validation, and remediation context.
icon: user-lock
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
# Insecure Direct References to Objects

### Insecure Direct Object References

{% embed URL="https://portswigger.net/web-security/access-control/lab-insecure-direct-object-references" %}

**Lab target:** User chat logs are stored directly on the server file system and recovered via static URLs. The goal is to find the user's password **carlos** and then log in to his account.

<figure><img src="../../.gitbook/assets/image (279).png" alt="" width="563"><figcaption></figcaption></figure>

An email feature is observed with an option to download the chat transcription via a **GET** request.

<figure><img src="../../.gitbook/assets/image (280).png" alt=""><figcaption></figcaption></figure>

The URL is as follows:

```
/download-transcript/1.txt
```

By simply changing the file identifier in the URL, it is possible to access transcripts from other users without any protection. For example:

<figure><img src="../../.gitbook/assets/image (281).png" alt=""><figcaption></figcaption></figure>

This file displays the content of a conversation containing **the carlos password**.
