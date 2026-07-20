---
description: >-
  ZIP archive brute force notes for identifying encrypted files, extracting crackable
  hashes, running John or hashcat, and validating recovered passwords.
icon: folder-tree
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
    visible: true
  actions:
    visible: true
---

# Brute Force - ZIP Archive

### Zip2john

**Unpacking the `.zip` file - Password Bruteforce**/
The `.zip` file is password protected.

<figure><img src="../../.gitbook/assets/image (1148).png" alt="" width="563"><figcaption></figcaption></figure>

**Hash extraction with `zip2john`**:

So we will use zip2john to extract the hash

```bash
zip2john 16162020_backup.zip > hash
```

<figure><img src="../../.gitbook/assets/image (1149).png" alt=""><figcaption></figcaption></figure>

**Password cracking with `john`**:

<pre class="language-bash"><code class="lang-bash"><strong>john -w:/usr/share/SecLists/Passwords/Leaked-Databases/rockyou.txt hash
</strong></code></pre>

**Result**: Password found - `admin@it`.

<figure><img src="../../.gitbook/assets/image (1150).png" alt=""><figcaption></figcaption></figure>

### **fcrackzip**

#### **Crack ZIP file with fcrackzip**

Using fcrackzip to try to find the password for the ZIP file.

```bash
fcrackzip -v -u -D -p /usr/share/wordlists/rockyou.txt winrm_backup.zip
```

<figure><img src="../../.gitbook/assets/image (1625).png" alt=""><figcaption></figcaption></figure>
