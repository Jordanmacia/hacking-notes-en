---
description: Prepare, enable, verify, and restore a wireless adapter in monitor mode.
icon: wifi
---

# Configuring the Wireless Card in Monitor Mode

Use this workflow on an approved wireless adapter. Monitor mode can disrupt the adapter's normal network connection.

{% hint style="warning" %}
`airmon-ng check kill` stops services that may affect connectivity. Save active work first.
{% endhint %}

### 1. Identify the wireless interface

List the available network interfaces:

```bash
ip a
```

Identify the wireless adapter name. This example uses `wlx00c0cabd0890`.

<figure><img src="../../../.gitbook/assets/{F180DED4-9062-458B-9DFB-5D5196146768}.png" alt=""><figcaption></figcaption></figure>

### 2. Stop conflicting processes

Stop services that can interfere with monitor mode:

```bash
airmon-ng check kill
```

This can stop NetworkManager and disconnect the system from WiFi.

### 3. Enable monitor mode

Start monitor mode on the selected adapter:

```bash
airmon-ng start wlx00c0cabd0890
```

The tool may create or rename a monitor interface. Do not assume a fixed name.

<figure><img src="../../../.gitbook/assets/{55CCC10D-F432-46AB-BF0D-893F699207CC}.png" alt=""><figcaption></figcaption></figure>

### 4. Verify the interface

Confirm that the adapter reports `Mode:Monitor`:

```bash
iwconfig

ifconfig wlan0mon up
```

<figure><img src="../../../.gitbook/assets/{27671677-BF7E-4C46-AF64-BE6EC0F964B4}.png" alt=""><figcaption></figcaption></figure>

Use the monitor interface name shown in the output for subsequent lab tasks.

### 5. Restore normal operation

Stop monitor mode when the assessment ends. Replace `wlan0mon` with your interface name:

```bash
airmon-ng stop wlan0mon
```

Restart NetworkManager to restore normal network management:

```bash
sudo systemctl restart NetworkManager
```

If the connection does not return, reconnect through NetworkManager after it restarts.
