---
description: Configure DHCP service settings for an authorized Evil Twin lab environment.
icon: mask
---

# EvilTwin - Configuring DHCPD

## Configuring DHCPD

When someone connects to the access point, they need an IP address.

Go to the `/etc` directory.

{% code overflow="wrap" %}
```bash
nano /etc/dhcpd.conf
```
{% endcode %}

Add the following content:

{% code overflow="wrap" %}
```conf
authoritative;
default-lease-time 600;
max-lease-time 7200;
subnet 192.168.1.128 netmask 255.255.255.128 {
    option subnet-mask 255.255.255.128;
    option broadcast-address 192.168.1.255;
    option routers 192.168.1.129;
    option domain-name-servers 8.8.8.8;
    range 192.168.1.130 192.168.1.140;
}
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (456).png" alt=""><figcaption></figcaption></figure>
