---
description: WPS security assessment notes.
icon: unlock-keyhole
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
  - wps
  - wireless-security
---

# WPS

Review WPS exposure, attack paths, and remediation priorities for WPA/WPA2 networks.

## Contents

| Topic | Scope |
| --- | --- |
| [WPS Security Assessment](#wps-attacks) | Assess WPS exposure and remediation in approved networks. |

## WPS Security Assessment <a href="#wps-attacks" id="wps-attacks"></a>

Wi-Fi Protected Setup (WPS) simplifies client onboarding on some access points.

Its PIN method uses an eight-digit value. Weak implementations can increase network risk.

### Define the assessment scope <a href="#wps-attacks-define-the-assessment-scope" id="wps-attacks-define-the-assessment-scope"></a>

Document each access point, its BSSID, channel, and firmware version.

Record the assessment date and time window.

### Verify WPS configuration <a href="#wps-attacks-verify-wps-configuration" id="wps-attacks-verify-wps-configuration"></a>

Use the router administration interface or an approved scanner.

Record whether WPS is enabled and which onboarding method is available.

<figure><img src="../../../.gitbook/assets/image (496).png" alt=""><figcaption></figcaption></figure>

Review any configured lockout, retry limit, and delay settings.

These controls reduce exposure to repeated PIN attempts.

<figure><img src="../../../.gitbook/assets/image (497).png" alt=""><figcaption></figcaption></figure>

### Report the finding <a href="#wps-attacks-report-the-finding" id="wps-attacks-report-the-finding"></a>

Document the WPS state and the available safeguards.

Do not include usable PINs or network passwords in the report.

<figure><img src="../../../.gitbook/assets/image (498).png" alt=""><figcaption></figcaption></figure>

### Remediate WPS exposure <a href="#wps-attacks-remediate-wps-exposure" id="wps-attacks-remediate-wps-exposure"></a>

Disable WPS on production networks unless a documented business need requires it.

Apply current firmware and replace default administrative credentials.

Use WPA3 where possible. Enforce a long, unique Wi-Fi passphrase otherwise.
