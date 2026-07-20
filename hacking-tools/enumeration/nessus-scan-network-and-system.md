---
description: >-
  Nessus vulnerability scanning notes for network, host, service, application, and operating system assessment.
icon: shield-halved
tags:
  - nessus
  - vulnerability-scanning
  - network-scanning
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
---

# Nessus Network and System Scanning

## **Scan with Nessus:**

{% hint style="info" %}
Nessus is a powerful vulnerability scanning tool that performs in-depth scans to detect security vulnerabilities within a network or IT infrastructure.
{% endhint %}

{% embed url="https://www.tenable.com/downloads/nessus?loginAttempted=true" %}

* **Listening port**: The Nessus scan will be stored on `127.0.0.1:8834`.

<figure><img src="../../.gitbook/assets/image (2913).png" alt=""><figcaption></figcaption></figure>

* **Scan Options:**

Nessus offers a wide range of configurable scanning options, allowing you to specifically target vulnerabilities present on hosts, services, applications or even operating systems. These options can be adjusted according to the needs of the penetration test or security audit.

<figure><img src="../../.gitbook/assets/image (2914).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (2915).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (2917).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (2918).png" alt=""><figcaption></figcaption></figure>

### Export Results to Metasploit

Once the Nessus scan is completed, it is possible to export the results for analysis and exploitation in Metasploit, a popular framework for exploiting vulnerabilities.

<figure><img src="../../.gitbook/assets/image (2919).png" alt=""><figcaption></figcaption></figure>

To export the Nessus scan to Metasploit, follow these steps:

* **Export scan:** Save the Nessus scan results file (usually in `.nessus` format).
* **Import into Metasploit:** Use the following command to import the Nessus file into the Metasploit database:

```bash
db_import /home/jordan/Desktop/scan.nessus
```

**View host information:** Once the results are imported, you can obtain information about the scanned hosts with the following command:

```
host 
```

<figure><img src="../../.gitbook/assets/image (617).png" alt=""><figcaption></figcaption></figure>

**List detected services:** To view vulnerable services found on hosts, use the command:

```
services
```

<figure><img src="../../.gitbook/assets/image (618).png" alt=""><figcaption></figcaption></figure>

**View vulnerabilities:** You can list all discovered vulnerabilities using the command:

```
vulnerabilities
```

<figure><img src="../../.gitbook/assets/image (619).png" alt=""><figcaption></figcaption></figure>

**Filter vulnerabilities by specific port:** To search for vulnerabilities on a particular port (for example, port 445 for SMB), use the command:

<pre class="language-bash"><code class="lang-bash"><strong>vulns -p 445
</strong></code></pre>

<figure><img src="../../.gitbook/assets/image (620).png" alt=""><figcaption></figcaption></figure>
