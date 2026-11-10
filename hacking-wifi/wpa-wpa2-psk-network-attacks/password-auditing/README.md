---
description: WPA/WPA2 handshake extraction, conversion, and password auditing.
icon: key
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
  - password-auditing
  - handshake
---

# Password Auditing

Use these workflows to extract handshake material, convert captures, and test candidate passphrases with common wireless auditing tools.

## Contents

| Topic | Scope |
| --- | --- |
| [Extracting a Handshake Hash with Aircrack-ng](#extracting-the-handshake-hash-with-aircrack) | Convert captured handshake evidence into crackable hash material. |
| [Recover Network Passwords with John](#john-brute-force-network-password-recovery) | Test extracted hashes with John the Ripper wordlists. |
| [Recover Network Passwords with Aircrack-ng](#aircrack-brute-force-network-password-recovery) | Run dictionary checks against WPA/WPA2 captures. |
| [Wireless Capture with hcxdumptool](#attacking-with-hcxdumptool) | Capture PMKID and handshake material with hcxdumptool. |
| [Prepare Captures for Password Auditing](#using-hcxpcaptool-and-recovering-the-password) | Convert captures and test candidate passphrases with hash tools. |

## Extracting a Handshake Hash with Aircrack-ng <a href="#extracting-the-handshake-hash-with-aircrack" id="extracting-the-handshake-hash-with-aircrack"></a>

### Overview <a href="#extracting-the-handshake-hash-with-aircrack-overview" id="extracting-the-handshake-hash-with-aircrack-overview"></a>

Use this workflow for a network you own or are authorized to assess.

Aircrack-ng exports a captured WPA/WPA2 handshake to an `.hccap` file. This file contains handshake data for offline password-audit tools. It does not reveal the network passphrase.

Confirm that the capture contains a valid handshake before exporting it.

### Export the handshake capture <a href="#extracting-the-handshake-hash-with-aircrack-export-the-handshake-capture" id="extracting-the-handshake-hash-with-aircrack-export-the-handshake-capture"></a>

Convert `CAPTURE-01.cap` to an `.hccap` file:

{% code overflow="wrap" %}
```bash
aircrack-ng -J myCapture CAPTURE-01.cap
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{07C7C5AB-FD31-4E4F-AB28-D5B9E4C8CF32}.png" alt=""><figcaption></figcaption></figure>

The command creates `myCapture.hccap`.

### Create a hash entry <a href="#extracting-the-handshake-hash-with-aircrack-create-a-hash-entry" id="extracting-the-handshake-hash-with-aircrack-create-a-hash-entry"></a>

Use `hccap2john` to convert the exported file into a hash entry:

{% code overflow="wrap" %}
```bash
hccap2john myCapture.hccap > hash
```
{% endcode %}

The `hash` file contains the extracted handshake hash. Use it only with approved password-audit tooling.

### Validate the output <a href="#extracting-the-handshake-hash-with-aircrack-validate-the-output" id="extracting-the-handshake-hash-with-aircrack-validate-the-output"></a>

Review the output before using it:

* Confirm that the output contains a hash entry.
* Keep the capture and hash file within the assessment scope.
* Treat the hash as sensitive authentication material.

<figure><img src="../../../.gitbook/assets/{1F46BB2A-B9D1-43B2-8D59-CAE04AE8A306}.png" alt=""><figcaption></figcaption></figure>

---

## Recover Network Passwords with John <a href="#john-brute-force-network-password-recovery" id="john-brute-force-network-password-recovery"></a>

### Overview <a href="#john-brute-force-network-password-recovery-overview" id="john-brute-force-network-password-recovery-overview"></a>

Use this workflow for hashes and networks you own or are authorized to assess.

John the Ripper tests an authorized WPA/WPA2 handshake hash against a wordlist. It does not recover passwords unless a matching value exists.

Create the `hash` file before continuing. See [extracting-the-handshake-hash-with-aircrack.md](#extracting-the-handshake-hash-with-aircrack "mention").

### Inspect the hash <a href="#john-brute-force-network-password-recovery-inspect-the-hash" id="john-brute-force-network-password-recovery-inspect-the-hash"></a>

Copy the hash from the `hash` file when you need to inspect it:

{% code overflow="wrap" %}
```bash
cat hash | xclip -sel clip
```
{% endcode %}

Use HashID to identify the likely hash format:

{% code overflow="wrap" %}
```bash
hashid 'HASH_________'
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{DA3E7C86-2280-46AB-8BFD-6CA6771F9A99}.png" alt=""><figcaption></figcaption></figure>

### Run the password audit <a href="#john-brute-force-network-password-recovery-run-the-password-audit" id="john-brute-force-network-password-recovery-run-the-password-audit"></a>

Use the detected format when John requires one. The first command targets WPA-PSK hashes. The second lets John detect the format automatically.

{% code overflow="wrap" %}
```bash
john --format=wpapsk --wordlist=/usr/share/wordlists/rockyou.txt hash

john --wordlist=/usr/share/wordlists/rockyou.txt hash
```
{% endcode %}

Use an approved wordlist for the assessment. `rockyou.txt` is a common example.

### Review the result <a href="#john-brute-force-network-password-recovery-review-the-result" id="john-brute-force-network-password-recovery-review-the-result"></a>

If the password appears in the wordlist, John displays the recovered value:

<figure><img src="../../../.gitbook/assets/image (451).png" alt=""><figcaption></figcaption></figure>

Record the result securely. Remove temporary hashes after the assessment.

---

## Recover Network Passwords with Aircrack-ng <a href="#aircrack-brute-force-network-password-recovery" id="aircrack-brute-force-network-password-recovery"></a>

### Overview <a href="#aircrack-brute-force-network-password-recovery-overview" id="aircrack-brute-force-network-password-recovery-overview"></a>

Use this workflow for networks you own or are authorized to assess.

Aircrack-ng tests a WPA/WPA2 capture against a password wordlist. It recovers a passphrase only when the wordlist contains a match.

Confirm that the capture includes a valid handshake before running the audit.

### Run the password audit <a href="#aircrack-brute-force-network-password-recovery-run-the-password-audit" id="aircrack-brute-force-network-password-recovery-run-the-password-audit"></a>

Provide the capture file and an approved wordlist:

{% code overflow="wrap" %}
```bash
aircrack-ng -w /usr/share/wordlists/rockyou.txt CAPTURE-01.cap
```
{% endcode %}

Replace `CAPTURE-01.cap` with your capture filename. `rockyou.txt` is a common example wordlist.

### Review the result <a href="#aircrack-brute-force-network-password-recovery-review-the-result" id="aircrack-brute-force-network-password-recovery-review-the-result"></a>

Aircrack-ng displays the recovered key when it finds a matching wordlist entry:

<figure><img src="../../../.gitbook/assets/image (452).png" alt=""><figcaption></figcaption></figure>

Record the result securely. Remove temporary captures after the assessment.

---

## Wireless Capture with hcxdumptool <a href="#attacking-with-hcxdumptool" id="attacking-with-hcxdumptool"></a>

hcxdumptool captures wireless traffic for WPA/WPA2 security assessments.

The capture can contain authentication material. It does not reveal a password by itself.

### Create a capture <a href="#attacking-with-hcxdumptool-create-a-capture" id="attacking-with-hcxdumptool-create-a-capture"></a>

Start a capture on the monitor-mode interface:

```bash
sudo hcxdumptool -i wlan0mon -w Capture.pcapng
```

The command writes packet data to `Capture.pcapng`.

Use a dedicated channel whenever possible. This reduces unrelated collection.

<figure><img src="../../../.gitbook/assets/image (491).png" alt=""><figcaption></figcaption></figure>

### Validate the evidence <a href="#attacking-with-hcxdumptool-validate-the-evidence" id="attacking-with-hcxdumptool-validate-the-evidence"></a>

Confirm that the output file exists and contains authentication traffic.

Record the interface, channel, BSSID, and capture duration with the evidence.

<figure><img src="../../../.gitbook/assets/image (492).png" alt=""><figcaption></figcaption></figure>

Protect the capture as sensitive assessment data. Delete it when retention ends.

---

## Prepare Captures for Password Auditing <a href="#using-hcxpcaptool-and-recovering-the-password" id="using-hcxpcaptool-and-recovering-the-password"></a>

Convert a capture into a format supported by your auditing tool.

This workflow tests password strength. It does not bypass WPA/WPA2 encryption.

### Convert the capture <a href="#using-hcxpcaptool-and-recovering-the-password-convert-the-capture" id="using-hcxpcaptool-and-recovering-the-password-convert-the-capture"></a>

Create the hash output from the capture:

```bash
hcxpcapngtool -z myHashes Capture.pcapng
```

Review the generated output before starting an offline audit.

<figure><img src="../../../.gitbook/assets/image (493).png" alt=""><figcaption></figcaption></figure>

### Review the output <a href="#using-hcxpcaptool-and-recovering-the-password-review-the-output" id="using-hcxpcaptool-and-recovering-the-password-review-the-output"></a>

Verify that the output contains the expected authentication material.

Store the file securely. Treat it as sensitive authentication data.

<figure><img src="../../../.gitbook/assets/image (494).png" alt=""><figcaption></figcaption></figure>

### Run an approved password audit <a href="#using-hcxpcaptool-and-recovering-the-password-run-an-approved-password-audit" id="using-hcxpcaptool-and-recovering-the-password-run-an-approved-password-audit"></a>

Use a wordlist to assess whether a passphrase meets policy:

```bash
john --wordlist=password.txt myHashes

hashcat -m 16800 -a 0 myHashes passwords.txt
```

Record the result without exposing recovered credentials in reports.

<figure><img src="../../../.gitbook/assets/image (495).png" alt=""><figcaption></figcaption></figure>

If recovery succeeds, rotate the passphrase and require a longer unique replacement.
