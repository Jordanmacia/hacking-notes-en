---
description: >-
  Depix image recovery notes for reversing pixelated text, preparing source images,
  running Depix, and validating recovered secrets during OSINT work.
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

# Depix Images

We locate the PDF file: `Using OpenVAS.pdf`.

<figure><img src="../../.gitbook/assets/image (2256).png" alt="" width="563"><figcaption></figcaption></figure>

When opening this file, we discover the pixelated password for the administrator account

<figure><img src="../../.gitbook/assets/image (2258).png" alt=""><figcaption></figcaption></figure>

### Password decryption:

To crack the hidden password, we use Depix software:

{% embed url="https://github.com/spipm/Depix" %}

<figure><img src="../../.gitbook/assets/image (2261).png" alt=""><figcaption></figcaption></figure>

```bash
git clone https://github.com/spipm/Depix
cd Depix
```

Then execute the command:

```bash
python3 depix.py /
    -p pixel.png /
    -s images/searchimages/debruinseq_notepad_Windows10_closeAndSpaced.png /
    -o /home/jordan/Desktop/password.png
```

<figure><img src="../../.gitbook/assets/image (2260).png" alt=""><figcaption></figcaption></figure>

The decrypted password is:

<figure><img src="../../.gitbook/assets/image (2265).png" alt=""><figcaption></figcaption></figure>

`sidefromsidetheothersidesidefromsidetheotherside`

We log in as root user with this password.

<figure><img src="../../.gitbook/assets/image (2262).png" alt="" width="554"><figcaption></figcaption></figure>
