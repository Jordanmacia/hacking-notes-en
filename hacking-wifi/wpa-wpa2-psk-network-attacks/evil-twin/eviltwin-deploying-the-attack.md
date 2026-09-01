---
description: Start DHCPD and required services for the EvilTwin environment.
icon: mask
---

# EvilTwin - Deploying the Attack

## Deploying the attack

Start DHCPD and the required services to deploy the configured environment.

### Start DHCPD and services

Run the following commands:

{% code overflow="wrap" %}
```bash
dhcpd -cf /etc/dhcpd.conf -pf /var/run/dhcpd.pid at0

systemctl start apache2
systemctl start mysql
```
{% endcode %}

This starts DHCPD on the `at0` interface.

It also starts the Apache and MySQL services.

<figure><img src="../../../.gitbook/assets/image (483).png" alt=""><figcaption></figcaption></figure>

### Verify HTTP redirection

Clients connecting to the access point are redirected through the configured interface on port `80`.
