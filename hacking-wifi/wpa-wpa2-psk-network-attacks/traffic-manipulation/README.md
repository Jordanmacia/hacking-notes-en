---
description: Wireless traffic decryption and HTTP manipulation demonstrations.
icon: shuffle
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
    visible: false
  actions:
    visible: true
tags:
  - wifi
  - traffic-analysis
  - packet-decryption
  - http
  - wireless-security
---

# Traffic Manipulation

These pages group capture decryption and HTTP traffic manipulation demonstrations so they do not sit as loose one-off notes.

## Contents

| Topic | Scope |
| --- | --- |
| [Airdecap Packet Decryption](#airdecap-packet-decryption) | Decrypt approved captures and inspect recovered traffic safely. |
| [Fun Wireless Attacks](#fun-wireless-attacks) | Demonstrate unencrypted traffic manipulation in scoped test networks. |
| [Replacing Web Images with Xerosploit](#replacing-web-images-with-xerosploit) | Replace images in HTTP traffic during a scoped test. |

## Airdecap Packet Decryption <a href="#airdecap-packet-decryption" id="airdecap-packet-decryption"></a>

An encrypted WiFi capture cannot be inspected directly. For example, filtering for HTTP traffic before decrypting the capture does not return results:

{% code overflow="wrap" %}
```bash
tshark -r Capture-01.cap -Y "http"
```
{% endcode %}

no funcionaria

<figure><img src="../../../.gitbook/assets/image (25).png" alt="" width="408"><figcaption></figcaption></figure>

### Decrypt the WiFi capture <a href="#airdecap-packet-decryption-decrypt-the-wifi-capture" id="airdecap-packet-decryption-decrypt-the-wifi-capture"></a>

Airdecap-ng decrypts the WiFi layer when you provide the correct network name and passphrase. The resulting capture can then be inspected.

An incorrect passphrase does not decrypt the traffic:

{% code overflow="wrap" %}
```bash
airdecap-ng -e jordan -p PasswordIncorrect1234 capture_jordan2-01.cap
```
{% endcode %}

Use the correct passphrase to decrypt the capture:

{% code overflow="wrap" %}
```bash
airdecap-ng -e jordan -p 92212345 capture_jordan2-01.cap
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (26).png" alt=""><figcaption></figcaption></figure>

### Inspect HTTP requests <a href="#airdecap-packet-decryption-inspect-http-requests" id="airdecap-packet-decryption-inspect-http-requests"></a>

Airdecap-ng creates a decrypted capture file. Filter it for HTTP POST requests:

{% code overflow="wrap" %}
```bash
tshark -r capture_jordan-01-dec.cap -Y "http.request.method==POST" -Tjson 2>/dev/null
```
{% endcode %}

The output shows submitted form data when the application uses unencrypted HTTP.

<figure><img src="../../../.gitbook/assets/image (27).png" alt=""><figcaption></figcaption></figure>

To inspect submitted HTTP fields in more detail:

{% code overflow="wrap" %}
```bash
tshark -r capture_jordan-01-dec.cap -Y "http.request.method==POST" -Tjson -e http.file_data 2>/dev/null
```
{% endcode %}

WiFi decryption does not decrypt HTTPS. HTTPS request bodies remain protected.

<figure><img src="../../../.gitbook/assets/image (28).png" alt=""><figcaption></figcaption></figure>

---

## Fun Wireless Attacks <a href="#fun-wireless-attacks" id="fun-wireless-attacks"></a>

In a scoped test network, intercepted unencrypted web traffic can be modified before it reaches the client.

{% hint style="warning" %}
Use isolated equipment and approved test traffic only.
{% endhint %}

### What the demonstration shows <a href="#fun-wireless-attacks-what-the-demonstration-shows" id="fun-wireless-attacks-what-the-demonstration-shows"></a>

{% columns %}
{% column %}
#### Unencrypted HTTP <a href="#fun-wireless-attacks-unencrypted-http" id="fun-wireless-attacks-unencrypted-http"></a>

Traffic can be changed before the browser displays it.

Examples include replacing every web image or altering visual page behavior.
{% endcolumn %}

{% column %}
#### Encrypted HTTPS <a href="#fun-wireless-attacks-encrypted-https" id="fun-wireless-attacks-encrypted-https"></a>

Page content stays protected in transit.

This type of network-level modification does not apply.
{% endcolumn %}
{% endcolumns %}

### Why it matters <a href="#fun-wireless-attacks-why-it-matters" id="fun-wireless-attacks-why-it-matters"></a>

These demonstrations show why encrypted connections matter. HTTPS protects page contents from interception and modification.

### Related note <a href="#fun-wireless-attacks-related-note" id="fun-wireless-attacks-related-note"></a>

Continue with [replacing-web-images-with-xerosploit.md](#replacing-web-images-with-xerosploit "mention").

---

## Replacing Web Images with Xerosploit <a href="#replacing-web-images-with-xerosploit" id="replacing-web-images-with-xerosploit"></a>

Xerosploit provides a `replace` module for replacing images in unencrypted web traffic.

{% embed url="https://github.com/lionsec/xerosploit/" %}

### Install Xerosploit <a href="#replacing-web-images-with-xerosploit-install-xerosploit" id="replacing-web-images-with-xerosploit-install-xerosploit"></a>

Run the installer:

{% code overflow="wrap" %}
```bash
python3 install.py
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (29).png" alt=""><figcaption></figcaption></figure>

### Start the tool <a href="#replacing-web-images-with-xerosploit-start-the-tool" id="replacing-web-images-with-xerosploit-start-the-tool"></a>

Launch Xerosploit:

{% code overflow="wrap" %}
```bash
sudo python3 xerosploit.py
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (30).png" alt=""><figcaption></figcaption></figure>

### Available commands <a href="#replacing-web-images-with-xerosploit-available-commands" id="replacing-web-images-with-xerosploit-available-commands"></a>

* `scan` maps the network.
* `iface` sets the network interface.
* `gateway` sets the gateway.
* `start` sets a target IP address without scanning.
* `rmlog` deletes Xerosploit logs.
* `help` displays the available commands.
* `exit` closes Xerosploit.

<figure><img src="../../../.gitbook/assets/image (31).png" alt=""><figcaption></figcaption></figure>

### Set the lab device <a href="#replacing-web-images-with-xerosploit-set-the-lab-device" id="replacing-web-images-with-xerosploit-set-the-lab-device"></a>

Set the test device IP address:

<figure><img src="../../../.gitbook/assets/image (32).png" alt="" width="536"><figcaption></figcaption></figure>

{% code overflow="wrap" %}
```bash
172.20.10.2
```
{% endcode %}

### Run the replace module <a href="#replacing-web-images-with-xerosploit-run-the-replace-module" id="replacing-web-images-with-xerosploit-run-the-replace-module"></a>

Select the `replace` module:

<figure><img src="../../../.gitbook/assets/image (33).png" alt=""><figcaption></figcaption></figure>

Choose `replace`, then run the module. Load the image file to use:

<figure><img src="../../../.gitbook/assets/image (35).png" alt="" width="563"><figcaption></figcaption></figure>

Use this image path:

`/home/jordan/Downloads/pwned.jpeg`

<figure><img src="../../../.gitbook/assets/image (34).png" alt=""><figcaption></figcaption></figure>

Web pages visited by the test device now display the replacement image. This applies only to unencrypted HTTP traffic.

The tool can also show images loaded by the selected device.
