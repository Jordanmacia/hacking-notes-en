---
description: Wireless reconnaissance, capture, and observation workflows.
icon: magnifying-glass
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
  - wpa
  - wpa2
  - reconnaissance
  - capture
---

# Reconnaissance and Capture

Use these pages to map nearby networks, focus captures, export evidence, inspect hidden SSIDs, and run Bettercap-based wireless workflows.

## Contents

| Topic | Scope |
| --- | --- |
| [Airodump Environment Analysis](#airodump-environment-analysis-pt-1) | Identify access points, clients, channels, encryption, and signal data. |
| [Airodump Filter Modes](#airodump-filter-modes) | Focus captures by channel, BSSID, ESSID, or target scope. |
| [Exporting Evidence with Airodump](#exporting-evidence-with-airodump) | Save capture files and understand Airodump-ng output artifacts. |
| [Passive Exploitation Techniques](#passive-exploitation-techniques) | Review passive observation paths and risks in wireless traffic. |
| [Wireless Sniffing Techniques](#wireless-sniffing-techniques) | Review capture workflows for wireless traffic inspection. |
| [Assessing Hidden Wireless Networks](#hidden-network-attacks) | Discover hidden SSIDs and assess their real security value. |
| [Bettercap Attack Process](#bettercap-attack-process) | Use Bettercap for wireless reconnaissance and validation. |
| [Wireless Assessment with Bettercap](#attacking-from-bettercap) | Run Bettercap-based wireless tests and capture workflows. |

## Airodump Environment Analysis <a href="#airodump-environment-analysis-pt-1" id="airodump-environment-analysis-pt-1"></a>

`airodump-ng` passively displays nearby wireless access points and clients. Keep collection aligned with the approved assessment scope.

{% hint style="warning" %}
Limit captures to authorized equipment. Nearby networks may appear in the output.
{% endhint %}

### Start a passive scan <a href="#airodump-environment-analysis-pt-1-start-a-passive-scan" id="airodump-environment-analysis-pt-1-start-a-passive-scan"></a>

Run Airodump-ng against the monitor-mode interface:

```bash
airodump-ng wlan0mon
```

The scan hops across channels. The `CH` column shows each access point's channel.

### Read the access point table <a href="#airodump-environment-analysis-pt-1-read-the-access-point-table" id="airodump-environment-analysis-pt-1-read-the-access-point-table"></a>

Each row represents a discovered access point.

* `BSSID` identifies the access point radio by MAC address.
* `PWR` estimates signal strength. `-1` means the value is unavailable.
* `Beacons` counts observed beacon frames.
* `#Data` counts captured data frames.
* `CH` shows the operating channel.
* `MB` shows the advertised maximum data rate.
* `ENC`, `CIPHER`, and `AUTH` summarize the advertised security configuration.
* `ESSID` shows the network name, when broadcast.

WPA2 with `CCMP` and `PSK` is a common home and small-office configuration.

### Read the client table <a href="#airodump-environment-analysis-pt-1-read-the-client-table" id="airodump-environment-analysis-pt-1-read-the-client-table"></a>

The lower table lists observed wireless client stations. `STATION` shows the client MAC address.

`BSSID` links a client to the access point it uses. A client marked as `not associated` is visible but not currently connected to an access point.

<figure><img src="../../../.gitbook/assets/image (447).png" alt=""><figcaption></figcaption></figure>

The `Probes` field can list network names requested by a client. Treat this information as sensitive assessment data.

<figure><img src="../../../.gitbook/assets/{2811747A-E389-4ED2-A568-BA9CD5DA7387}.png" alt=""><figcaption></figcaption></figure>

### Build an assessment baseline <a href="#airodump-environment-analysis-pt-1-build-an-assessment-baseline" id="airodump-environment-analysis-pt-1-build-an-assessment-baseline"></a>

Record only authorized access points and clients. Include their channels, security settings, and observed association state.

This baseline supports later validation and reporting.

---

## Airodump Filter Modes <a href="#airodump-filter-modes" id="airodump-filter-modes"></a>

`airodump-ng` can display many access points at once. Filter the capture to focus on an in-scope asset.

{% hint style="warning" %}
Capture approved equipment. A filter does not replace assessment authorization.
{% endhint %}

### Choose a filter <a href="#airodump-filter-modes-choose-a-filter" id="airodump-filter-modes-choose-a-filter"></a>

Use a channel when you know the access point frequency. Use an ESSID to follow a network by name. Use a BSSID to identify a specific radio.

### Filter by channel <a href="#airodump-filter-modes-filter-by-channel" id="airodump-filter-modes-filter-by-channel"></a>

```bash
airodump-ng -c 1 wlan0mon
```

The `-c` value must match the channel observed during reconnaissance.

### Filter by ESSID <a href="#airodump-filter-modes-filter-by-essid" id="airodump-filter-modes-filter-by-essid"></a>

Filter by the network's advertised name:

```bash
airodump-ng --essid WIFI wlan0mon
```

### Filter by BSSID <a href="#airodump-filter-modes-filter-by-bssid" id="airodump-filter-modes-filter-by-bssid"></a>

Filter by the access point MAC address:

```bash
airodump-ng --bssid BC:0F:9A:66:1A:8E wlan0mon
```

The BSSID removes ambiguity when multiple networks share the same name.

<figure><img src="../../../.gitbook/assets/{974E63C1-098D-4D26-A6C5-9DEE787C41CF}.png" alt=""><figcaption></figcaption></figure>

---

## Exporting Evidence with Airodump <a href="#exporting-evidence-with-airodump" id="exporting-evidence-with-airodump"></a>

Save each authorized capture in a dedicated working directory. Use clear names to preserve evidence traceability.

{% hint style="warning" %}
Treat captures as sensitive data. Apply the exercise retention and access rules.
{% endhint %}

### Create a working directory <a href="#exporting-evidence-with-airodump-create-a-working-directory" id="exporting-evidence-with-airodump-create-a-working-directory"></a>

```bash
mkdir WIFI
```

### Save the capture <a href="#exporting-evidence-with-airodump-save-the-capture" id="exporting-evidence-with-airodump-save-the-capture"></a>

The `-w` option defines the exported file prefix. Combine it with the authorized BSSID and monitor-mode interface.

```bash
airodump-ng -w CAPTURE --bssid BC:0F:9A:66:1A:8E wlan0mon
```

### Review the output files <a href="#exporting-evidence-with-airodump-review-the-output-files" id="exporting-evidence-with-airodump-review-the-output-files"></a>

`airodump-ng` creates several files using the selected prefix:

* CAPTURE-01.cap
* CAPTURE-01.csv
* CAPTURE-01.kismet.csv
* CAPTURE-01.kismet.netxml
* CAPTURE-01.log.csv

The `.cap` file contains the packet capture. CSV and XML files support inventory and later analysis.

<figure><img src="../../../.gitbook/assets/{BFA71AB4-D3C8-4B05-A73B-70F36F481599}.png" alt=""><figcaption></figcaption></figure>

---

## Passive Exploitation Techniques <a href="#passive-exploitation-techniques" id="passive-exploitation-techniques"></a>

A passive technique observes network activity without forcing a client to disconnect. It can capture a WPA/WPA2 handshake when an in-scope client connects or reconnects.

### Passive capture <a href="#passive-exploitation-techniques-passive-capture" id="passive-exploitation-techniques-passive-capture"></a>

During an assessment, monitor the approved access point and channel. Wait for a natural client connection or reconnection.

### When a handshake appears <a href="#passive-exploitation-techniques-when-a-handshake-appears" id="passive-exploitation-techniques-when-a-handshake-appears"></a>

A handshake can appear when a client joins the network. It can also appear when a client briefly loses signal and reconnects.

For example, in a test network that simulates a café, wait for an approved client to reconnect. This approach can require significant time when network activity is low.

{% hint style="info" %}
Passive observation avoids disrupting clients. It does not guarantee a handshake within a fixed timeframe.
{% endhint %}

<figure><img src="../../../.gitbook/assets/image (449).png" alt=""><figcaption></figcaption></figure>

---

## Wireless Sniffing Techniques <a href="#wireless-sniffing-techniques" id="wireless-sniffing-techniques"></a>

Wireless traffic sniffing collects packets for analysis. It helps assess what information a network exposes.

{% hint style="warning" %}
Capture traffic under a documented authorization and scope.
{% endhint %}

### What traffic analysis can reveal <a href="#wireless-sniffing-techniques-what-traffic-analysis-can-reveal" id="wireless-sniffing-techniques-what-traffic-analysis-can-reveal"></a>

Unencrypted traffic can expose sensitive information. Depending on the protocol, an observer may identify:

* DNS requests and the domains a device resolves.
* Websites or services a user visits.
* Images, files, and other unencrypted content.
* HTTP form submissions and POST request data.
* Device addresses, network names, and connection times.
* Protocols, ports, packet sizes, and communication patterns.

Traffic metadata can still reveal activity patterns. This remains true when the payload is encrypted.

### Encryption limits visibility <a href="#wireless-sniffing-techniques-encryption-limits-visibility" id="wireless-sniffing-techniques-encryption-limits-visibility"></a>

HTTPS encrypts page content, credentials, images, and form data in transit. It prevents direct reading of protected request contents.

Encrypted DNS also reduces domain visibility. Examples include DNS over HTTPS and DNS over TLS.

Encryption does not hide every detail. An observer may still see the destination address, connection timing, and traffic volume.

### Defensive checks <a href="#wireless-sniffing-techniques-defensive-checks" id="wireless-sniffing-techniques-defensive-checks"></a>

Use packet analysis to confirm that sensitive services use encryption.

* Check that web applications redirect HTTP traffic to HTTPS.
* Confirm that login forms never send credentials over HTTP.
* Review DNS settings and encrypted DNS support.
* Identify unexpected cleartext protocols on the network.

Document exposed data, affected devices, and the protocol involved. This makes remediation easier to prioritize.

<figure><img src="../../../.gitbook/assets/image (24).png" alt=""><figcaption></figcaption></figure>

---

## Assessing Hidden Wireless Networks <a href="#hidden-network-attacks" id="hidden-network-attacks"></a>

Hiding an SSID does not provide meaningful access control.

Clients can expose a hidden network name during normal discovery or association.

### Assessment goal <a href="#hidden-network-attacks-assessment-goal" id="hidden-network-attacks-assessment-goal"></a>

Validate whether the hidden network remains identifiable through packet analysis.

Do not transmit probes or disrupt clients during this check.

### Review approved captures <a href="#hidden-network-attacks-review-approved-captures" id="hidden-network-attacks-review-approved-captures"></a>

Inspect management traffic from the wireless environment.

Look for probe requests, probe responses, or association frames that disclose the SSID.

Record the frame type, timestamp, BSSID, and observed network name.

### Recommended remediation <a href="#hidden-network-attacks-recommended-remediation" id="hidden-network-attacks-recommended-remediation"></a>

Use WPA3 where supported. Otherwise, use WPA2 with a strong unique passphrase.

Treat SSID hiding as a discovery preference, not a security control.

---

## Bettercap Attack Process <a href="#bettercap-attack-process" id="bettercap-attack-process"></a>

Bettercap is a compiled binary. The following workflow shows its basic WiFi attack process.

{% embed url="https://github.com/bettercap/bettercap" %}

### Start Bettercap <a href="#bettercap-attack-process-start-bettercap" id="bettercap-attack-process-start-bettercap"></a>

Start Bettercap with the monitor-mode interface:

```bash
./bettercap -iface wlan0mon
```

### Start reconnaissance <a href="#bettercap-attack-process-start-reconnaissance" id="bettercap-attack-process-start-reconnaissance"></a>

Once inside Bettercap, enable WiFi reconnaissance:

```bash
wifi.recon on
```

<figure><img src="../../../.gitbook/assets/{09A4B14D-C803-4FF4-A5F9-62A2479C23CE}.png" alt=""><figcaption></figcaption></figure>

### Sort clients <a href="#bettercap-attack-process-sort-clients" id="bettercap-attack-process-sort-clients"></a>

Sort the detected clients in descending order:

```bash
set wifi.show.sort clients desc
```

<figure><img src="../../../.gitbook/assets/{07B837DB-2EC1-4BBA-A66A-1DFC0EE29FCA}.png" alt=""><figcaption></figcaption></figure>

### Configure the ticker <a href="#bettercap-attack-process-configure-the-ticker" id="bettercap-attack-process-configure-the-ticker"></a>

Configure a ticker to refresh the information on screen:

```bash
set ticker.commands 'clear; wifi.show'
ticker on
```

This displays the detected information in a continuously refreshed view.

<figure><img src="../../../.gitbook/assets/{0DE62A07-B4F7-47B1-AE0B-93F50B8658C1}.png" alt=""><figcaption></figcaption></figure>

### Filter by channel <a href="#bettercap-attack-process-filter-by-channel" id="bettercap-attack-process-filter-by-channel"></a>

Filter reconnaissance to the channel of interest:

```bash
wifi.recon.channel 1
```

<figure><img src="../../../.gitbook/assets/{D63FAF2B-C109-4878-8646-48814D9EB114}.png" alt=""><figcaption></figcaption></figure>

### Run a deauthentication attack <a href="#bettercap-attack-process-run-a-deauthentication-attack" id="bettercap-attack-process-run-a-deauthentication-attack"></a>

To run a deauthentication attack against an access point:

```bash
wifi.deauth <AP_BSSID>
```

Replace `<AP_BSSID>` with the target access point BSSID.

The handshake is saved at:

```
/root/bettercap-wifi-handshakes.pcap
```

<figure><img src="../../../.gitbook/assets/{5FF3F4A3-081A-4BA0-8A63-0CBAD396BFBF}.png" alt=""><figcaption></figcaption></figure>

---

## Wireless Assessment with Bettercap <a href="#attacking-from-bettercap" id="attacking-from-bettercap"></a>

Bettercap supports wireless discovery and client-association testing.

### Install Bettercap <a href="#attacking-from-bettercap-install-bettercap" id="attacking-from-bettercap-install-bettercap"></a>

Build and install Bettercap from its official repository:

```bash
git clone https://github.com/bettercap/bettercap

cd bettercap

make build

ls -la bettercap

sudo make install
```

### Start wireless reconnaissance <a href="#attacking-from-bettercap-start-wireless-reconnaissance" id="attacking-from-bettercap-start-wireless-reconnaissance"></a>

Start Bettercap with the monitor-mode interface:

```bash
./bettercap -iface wlan0mon
```

Enable WiFi reconnaissance to identify access points and connected clients:

```bash
wifi.recon on
```

Review the discovered wireless devices and record the relevant identifiers.

<figure><img src="../../../.gitbook/assets/image (489).png" alt=""><figcaption></figcaption></figure>

### Validate association handling <a href="#attacking-from-bettercap-validate-association-handling" id="attacking-from-bettercap-validate-association-handling"></a>

Send association requests to the selected access points:

```bash
wifi.assoc all
```

Use this step to validate monitoring, rate limits, and alerting.

<figure><img src="../../../.gitbook/assets/image (490).png" alt=""><figcaption></figcaption></figure>

### Record the outcome <a href="#attacking-from-bettercap-record-the-outcome" id="attacking-from-bettercap-record-the-outcome"></a>

Document the tested BSSID, channel, time window, and observed response.

Remove the test setup and restore normal wireless operation after validation.
