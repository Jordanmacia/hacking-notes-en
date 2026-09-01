---
description: Configure the network interface and iptables rules for EvilTwin.
icon: mask
---

# EvilTwin - iptables Rules and Network Interfaces

## iptables Rules and Network Interfaces

Start Airbase to create the access point.

### Create the `at0` Interface

Create the network interface for the access point:

{% code overflow="wrap" %}
```bash
sudo ip tuntap add dev at0 mode tap
sudo ip link set at0 up
sudo ip addr add 192.168.1.129/25 dev at0
```
{% endcode %}

### Add the Network Route

Add the route for the new subnet:

{% code overflow="wrap" %}
```bash
route add -net 192.168.1.128 netmask 255.255.255.128 gw 192.168.1.129 
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (477).png" alt=""><figcaption></figcaption></figure>

The configuration should look like this:

<figure><img src="../../../.gitbook/assets/image (481).png" alt=""><figcaption></figcaption></figure>

### Enable IP Forwarding

Set `ip_forward` to `1`:

{% code overflow="wrap" %}
```bash
echo 1 > /proc/sys/net/ipv4/ip_forward
```
{% endcode %}

### Clear iptables Rules

Clear the existing rules:

{% code overflow="wrap" %}
```bash
sudo iptables --flush
sudo iptables --table nat --flush
sudo iptables --delete-chain
sudo iptables --table nat --delete-chain
```
{% endcode %}

### Verify the Rules

Verify the active rules:

{% code overflow="wrap" %}
```bash
iptables -S
iptables -L
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (482).png" alt=""><figcaption></figcaption></figure>

### Configure Forwarding and NAT

Configure the external interface to forward traffic to `at0`. Also redirect HTTP traffic:

{% code overflow="wrap" %}
```bash
iptables --table nat --append POSTROUTING --out-interface eth0 -j MASQUERADE
iptables --append FORWARD --in-interface at0 -j ACCEPT
iptables -t nat -A PREROUTING -p tcp --dport 80 -j DNAT --to-destination $(hostname -I | awk '{print $1}'):80
iptables -t nat -A POSTROUTING -j MASQUERADE
```
{% endcode %}
