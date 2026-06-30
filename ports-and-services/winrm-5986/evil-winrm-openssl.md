---
icon: windows
description: Extracting private keys and certificates from PFX files for Evil-WinRM certificate authentication.
layout:
  description:
    visible: false
---

# Evil-WinRM - OpenSSL

### **Extracting a private key and certificate from a .PFX file**

**Private key recovery**

```bash
openssl pkcs12 -in legacyy_dev_auth.pfx -nocerts -out priv-key.pem -nodes
```

<figure><img src="../../.gitbook/assets/image (1632).png" alt=""><figcaption></figcaption></figure>

**Certificate recovery**

To extract the certificate from the **.PFX** file, use the following command:

```bash
openssl pkcs12 -in legacyy_dev_auth.pfx -nokeys -out certificate.pem
```

<figure><img src="../../.gitbook/assets/image (1633).png" alt=""><figcaption></figcaption></figure>

### **SSL connection with Evil-WinRM using private key and certificate**

<figure><img src="../../.gitbook/assets/image (1634).png" alt=""><figcaption></figcaption></figure>

Once the private key and certificate are extracted, establish a secure **Evil-WinRM** connection using the generated files:

```bash
evil-winrm -i 10.10.11.152 -c certificate.pem -k priv-key.pem -S
```

<figure><img src="../../.gitbook/assets/image (1635).png" alt=""><figcaption></figcaption></figure>
