---
description: >-
  Steghide steganography notes for extracting hidden files from images or audio, testing
  passphrases, and validating embedded data during CTFs.
icon: image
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

# Steganography - Steghide

{% hint style="info" %}
Steganography is the technique of hiding sensitive information in seemingly innocuous cover media, which will not arouse suspicion even if it is in plain sight: only a legitimate recipient will know that there is information there for them.
{% endhint %}

### **Steganography analysis with Steghide**

We save the image and analyze it:

1. Checking if the image contains hidden data:

<figure><img src="../../.gitbook/assets/{BF3E2B46-EBEB-41D5-AB60-F14D12C229A1}.png" alt=""><figcaption></figcaption></figure>

Checking if the image contains hidden data:

```bash
steghide info image.jpg
```

<figure><img src="../../.gitbook/assets/{B61AC2D5-D35E-4808-9E7E-C44BA34BA105}.png" alt="" width="563"><figcaption></figcaption></figure>

Extraction of hidden data:

```bash
steghide extract -sf image.jpg
```

<figure><img src="../../.gitbook/assets/{1ED250B8-3960-43F4-A11F-9FCC21581E8B}.png" alt="" width="563"><figcaption></figcaption></figure>
