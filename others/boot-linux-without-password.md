---
description: >-
  Linux boot password reset notes for editing GRUB entries, dropping into root shells,
  remounting filesystems, and recovering access during authorized labs.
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

# Boot Linux Without a Password

{% hint style="info" %}
The **`rw init=/bin/bash`** command allows you to uninstall without any pass on a Linux system in specific situations, such as the part of the pass. However, it is important to note that this method does not function on an encrypted disk, in reason of associated security mechanisms. When the disk is encrypted, this approach does not allow access to the system without authentication.
{% endhint %}

<figure><img src="../.gitbook/assets/Pasted image 20231113230147.png" alt=""><figcaption></figcaption></figure>
