---
description: Assess WPS exposure and document the required remediation.
icon: unlock-keyhole
---

# WPS Security Assessment

Wi-Fi Protected Setup (WPS) simplifies client onboarding on some access points.

Its PIN method uses an eight-digit value. Weak implementations can increase network risk.

### Define the assessment scope

Document each access point, its BSSID, channel, and firmware version.

Record the assessment date and time window.

### Verify WPS configuration

Use the router administration interface or an approved scanner.

Record whether WPS is enabled and which onboarding method is available.

<figure><img src="../../../.gitbook/assets/image (496).png" alt=""><figcaption></figcaption></figure>

Review any configured lockout, retry limit, and delay settings.

These controls reduce exposure to repeated PIN attempts.

<figure><img src="../../../.gitbook/assets/image (497).png" alt=""><figcaption></figcaption></figure>

### Report the finding

Document the WPS state and the available safeguards.

Do not include usable PINs or network passwords in the report.

<figure><img src="../../../.gitbook/assets/image (498).png" alt=""><figcaption></figcaption></figure>

### Remediate WPS exposure

Disable WPS on production networks unless a documented business need requires it.

Apply current firmware and replace default administrative credentials.

Use WPA3 where possible. Enforce a long, unique Wi-Fi passphrase otherwise.
