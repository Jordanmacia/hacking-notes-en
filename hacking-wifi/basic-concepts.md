---
description: Basic WiFi and networking concepts for wireless security notes.
icon: book-open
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
  - networking
  - network-interfaces
  - wireless-adapters
  - ip-addressing
  - mac-addresses
---

# Basic Concepts

These concepts cover interfaces, adapters, and network addresses. Use them before analyzing an in-scope WiFi network.

### Network interfaces

Use `ifconfig` to list the available network interfaces.

```bash
ifconfig
```

`ens33` is a local network interface. It can have a private IP address.

`wlx00c0cabd0890` is the wireless adapter used during testing. This output shows monitor mode:

```bash
wlx00c0cabd0890  IEEE 802.11  Mode:Monitor  Frequency:2.484 GHz  Tx-Power=6 dBm
          Retry short limit:7   RTS thr:off   Fragment thr:off
          Power Management:off
```

<figure><img src="../.gitbook/assets/{2801BCE5-0F22-4E7B-B24D-29AF801133FA}.png" alt=""><figcaption></figcaption></figure>

### Network adapters

The wireless adapter must support monitor mode. Without it, WiFi testing will not work.

### Public and private IP addresses

A private IP identifies devices inside a local network. A public IP identifies the Internet connection.

Check the local IP addresses assigned to the device:

```bash
hostname -I
```

<figure><img src="../.gitbook/assets/{C5ECE368-0E3A-47B0-928C-7227ED26AF45}.png" alt=""><figcaption></figcaption></figure>

Check the public IP address with:

```bash
curl ifconfig.me
```

### MAC addresses

A MAC address identifies a network interface. It acts as a hardware identifier.

A MAC address can be changed through spoofing. Keep spoofing activity tied to approved devices and documented tests.

Check an interface's MAC address with `macchanger`:

```bash
macchanger -s wlx00c0cabd0890
```

<figure><img src="../.gitbook/assets/{3664A5D1-636A-4BB3-B9BA-C99FE5DEDB65}.png" alt=""><figcaption></figcaption></figure>
