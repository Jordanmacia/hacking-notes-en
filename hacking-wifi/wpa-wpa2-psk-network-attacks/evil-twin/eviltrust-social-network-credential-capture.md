---
description: >-
  Validate social network credential-capture risks in an authorized evilTrust
  lab.
icon: mask
---

# evilTrust - Social Network Credential Capture

## Social Network Credential Capture

Use this workflow with written authorization and test accounts.

This example uses the following tool:

{% embed url="https://github.com/s4vitar/evilTrust" %}

### Start evilTrust

Run evilTrust:

{% code overflow="wrap" %}
```bash
./evilTrust.sh
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (484).png" alt=""><figcaption></figcaption></figure>

### Use terminal mode

Run evilTrust in terminal mode:

{% code overflow="wrap" %}
```bash
./evilTrust.sh -m terminal
```
{% endcode %}

### Select the wireless interface

Select the wireless interface. This example uses `wlan0mon`.

<figure><img src="../../../.gitbook/assets/image (485).png" alt="" width="563"><figcaption></figcaption></figure>

### Configure the network

Enter the network name `freeWifi` and set the network channel to `9`.

<figure><img src="../../../.gitbook/assets/image (486).png" alt=""><figcaption></figcaption></figure>

### Test the portal

When a client connects, evilTrust displays the selected social network portal.

This example displays a Google portal.

<figure><img src="../../../.gitbook/assets/image (487).png" alt=""><figcaption></figcaption></figure>

### Review submitted test data

The terminal displays the values submitted through the test portal.

<figure><img src="../../../.gitbook/assets/image (488).png" alt=""><figcaption></figcaption></figure>
