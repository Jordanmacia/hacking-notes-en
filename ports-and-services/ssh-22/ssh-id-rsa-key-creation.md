---
icon: terminal
description: SSH public key access by generating an id_rsa key and appending the public key to authorized_keys.
layout:
  description:
    visible: false
---

# SSH - id_rsa Key Creation

Generate a new SSH key:

{% code overflow="wrap" %}
```bash
ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{AA9D8671-4A32-4556-A9F3-3289AB78EC50}.png" alt=""><figcaption></figcaption></figure>

Then modify the `authorized_keys` file to add the public key:

{% code overflow="wrap" %}
```bash
echo "YOUR KEY" | tee -a ~/.ssh/authorized_keys
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (761).png" alt=""><figcaption></figcaption></figure>

Then connect to the target machine using SSH:

```bash
ssh ilya@backfire.htb
```

<figure><img src="../../.gitbook/assets/image (762).png" alt=""><figcaption></figcaption></figure>
