---
description: >-
  Safely inspect, change, verify, and restore an adapter MAC address in an
  scoped wireless assessment.
icon: fingerprint
---

# MAC Address Spoofing and Tips

Changing an adapter's MAC address can support privacy testing and scoped wireless assessments. Keep testing limited to equipment you own or are authorized to assess.

{% hint style="warning" %}
Do not use a MAC address to impersonate another device or bypass access controls.
{% endhint %}

### Before you start

Record the adapter's permanent MAC address. You need it to restore normal operation later.

Replace `wlan0mon` with your active wireless interface throughout this guide.

### 1. Inspect the current address

View the current and permanent MAC addresses:

```bash
macchanger -s wlan0mon
```

<figure><img src="../../../.gitbook/assets/{EBE2303B-FEA8-454A-BA9C-12F25254BEC7}.png" alt=""><figcaption></figcaption></figure>

The permanent address belongs to the adapter hardware. The current address can change temporarily.

<figure><img src="../../../.gitbook/assets/image (445).png" alt="" width="405"><figcaption></figcaption></figure>

### 2. Change the address

Bring the interface down before changing its MAC address:

```bash
ip link set dev wlan0mon down
```

Assign a random MAC address:

```bash
macchanger -r wlan0mon
```

Bring the interface back up:

```bash
ip link set dev wlan0mon up
```

### 3. Verify the change

Confirm the new address:

```bash
macchanger -s wlan0mon
```

<figure><img src="../../../.gitbook/assets/image (446).png" alt=""><figcaption></figcaption></figure>

### 4. Restore the permanent address

Restore the hardware MAC address after the lab:

```bash
ip link set dev wlan0mon down
macchanger -p wlan0mon
ip link set dev wlan0mon up
```

### Operational notes

* The changed address usually resets after restarting the adapter or system.
* Changing the MAC address can interrupt existing WiFi or DHCP connections.
* Use locally administered or randomly generated addresses for scoped tests.
