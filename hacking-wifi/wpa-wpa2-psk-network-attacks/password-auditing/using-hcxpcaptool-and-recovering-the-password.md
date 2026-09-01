---
description: Convert wireless captures for offline password-strength testing.
icon: screwdriver-wrench
---

# Prepare Captures for Password Auditing

Convert a capture into a format supported by your auditing tool.

This workflow tests password strength. It does not bypass WPA/WPA2 encryption.

### Convert the capture

Create the hash output from the capture:

```bash
hcxpcapngtool -z myHashes Capture.pcapng
```

Review the generated output before starting an offline audit.

<figure><img src="../../../.gitbook/assets/image (493).png" alt=""><figcaption></figcaption></figure>

### Review the output

Verify that the output contains the expected authentication material.

Store the file securely. Treat it as sensitive authentication data.

<figure><img src="../../../.gitbook/assets/image (494).png" alt=""><figcaption></figcaption></figure>

### Run an approved password audit

Use a wordlist to assess whether a passphrase meets policy:

```bash
john --wordlist=password.txt myHashes

hashcat -m 16800 -a 0 myHashes passwords.txt
```

Record the result without exposing recovered credentials in reports.

<figure><img src="../../../.gitbook/assets/image (495).png" alt=""><figcaption></figcaption></figure>

If recovery succeeds, rotate the passphrase and require a longer unique replacement.
