---
description: Download the Rogue AP template and start Apache and MySQL.
icon: mask
---

# EvilTwin - Template Download and Usage

## Download the template

Download the ZIP archive to Apache's `/var/www/html` directory.

{% code overflow="wrap" %}
```bash
wget https://cdn.rootsh3ll.com/u/20180724181033/Rogue_AP.zip
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (457).png" alt=""><figcaption></figcaption></figure>

## Extract the archive and start services

When Apache shows the following interface, extract the archive.

Start the Apache and MySQL services.

{% code overflow="wrap" %}
```bash
systemctl start apache2
systemctl start mysql
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (469).png" alt=""><figcaption></figcaption></figure>
