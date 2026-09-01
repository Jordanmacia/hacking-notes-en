---
description: Decrypt an authorized WiFi capture with Airdecap-ng and inspect HTTP traffic.
icon: lock-open
---

# Airdecap Packet Decryption

An encrypted WiFi capture cannot be inspected directly. For example, filtering for HTTP traffic before decrypting the capture does not return results:

{% code overflow="wrap" %}
```bash
tshark -r Capture-01.cap -Y "http"
```
{% endcode %}

no funcionaria

<figure><img src="../../../.gitbook/assets/image (25).png" alt="" width="408"><figcaption></figcaption></figure>

### Decrypt the WiFi capture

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

### Inspect HTTP requests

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
