---
description: Replace images in unencrypted web traffic during a controlled Xerosploit lab.
icon: image
---

# Replacing Web Images with Xerosploit

Xerosploit provides a `replace` module for replacing images in unencrypted web traffic.

{% embed url="https://github.com/lionsec/xerosploit/" %}

### Install Xerosploit

Run the installer:

{% code overflow="wrap" %}
```bash
python3 install.py
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (29).png" alt=""><figcaption></figcaption></figure>

### Start the tool

Launch Xerosploit:

{% code overflow="wrap" %}
```bash
sudo python3 xerosploit.py
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (30).png" alt=""><figcaption></figcaption></figure>

### Available commands

* `scan` maps the network.
* `iface` sets the network interface.
* `gateway` sets the gateway.
* `start` sets a target IP address without scanning.
* `rmlog` deletes Xerosploit logs.
* `help` displays the available commands.
* `exit` closes Xerosploit.

<figure><img src="../../../.gitbook/assets/image (31).png" alt=""><figcaption></figcaption></figure>

### Set the lab device

Set the test device IP address:

<figure><img src="../../../.gitbook/assets/image (32).png" alt="" width="536"><figcaption></figcaption></figure>

{% code overflow="wrap" %}
```bash
172.20.10.2
```
{% endcode %}

### Run the replace module

Select the `replace` module:

<figure><img src="../../../.gitbook/assets/image (33).png" alt=""><figcaption></figcaption></figure>

Choose `replace`, then run the module. Load the image file to use:

<figure><img src="../../../.gitbook/assets/image (35).png" alt="" width="563"><figcaption></figcaption></figure>

Use this image path:

`/home/jordan/Downloads/pwned.jpeg`

<figure><img src="../../../.gitbook/assets/image (34).png" alt=""><figcaption></figcaption></figure>

Web pages visited by the test device now display the replacement image. This applies only to unencrypted HTTP traffic.

The tool can also show images loaded by the selected device.
