---
icon: globe
description: TLS certificate inspection with openssl, sslyze, sslscan, and Nmap ssl-heartbleed checks.
layout:
  description:
    visible: false
---

# Web Certificate Scanning Tools

### Openssl (inspect certificate):

```bash
openssl s_client -connect website.com:443
```

This command inspects a web server SSL certificate. It connects to the server on port 443 and displays details such as certificate validity, expiration date, and encryption type.

### Sslyze (SSL Security Scan):

<pre class="language-bash"><code class="lang-bash"><strong>sslyze website.com
</strong></code></pre>

<figure><img src="../../.gitbook/assets/Pasted image 20230809203926.png" alt="" width="563"><figcaption></figcaption></figure>

### Sslscan (SSL Security Scan):

```bash
sslscan website.com
```

<figure><img src="../../.gitbook/assets/Pasted image 20230809204125.png" alt=""><figcaption></figcaption></figure>

### Nmap (Vulnerable to Heartbleed):

1. Use the `ssl-heartbleed` Nmap script:

```bash
nmap --script ssl-heartbleed -p8443 127.0.0.1
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20230809204358.png" alt=""><figcaption></figcaption></figure></div>
