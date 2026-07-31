---
icon: list-check
---

# Prerequisites Before Starting

Before working through these WiFi hacking notes, the main requirement is a compatible wireless adapter. In my case, I will be using the **Alfa Network AWUS036ACHM 802.11ac Long-Range WiFi USB Adapter**.

The most important feature is support for **monitor mode**, because this allows the adapter to listen to raw wireless traffic instead of behaving only like a normal client connected to an access point.

## Requirements

| Requirement | Notes |
| --- | --- |
| Wireless adapter | Alfa Network AWUS036ACHM 802.11ac Long-Range WiFi USB Adapter. |
| Monitor mode support | Required for packet capture and wireless analysis. |
| Packet injection support | Useful for several wireless lab techniques. |
| Operating system | Parrot OS will be used in these notes. |
| Lab network | Use your own router, test access point, or an explicitly authorized wireless lab. |
| Wordlists and tools | Aircrack-ng, Bettercap, hcxdumptool, John, and related tooling can be added as needed. |

## Lab Notes

Use a dedicated lab network whenever possible. Avoid testing against third-party access points or clients, even if they are visible from your adapter, because WiFi traffic is shared over the air and can affect nearby users.
