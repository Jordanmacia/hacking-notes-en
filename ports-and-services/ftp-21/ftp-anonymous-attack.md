---
icon: folder-open
description: FTP anonymous login enumeration with Nmap and manual credential validation.
layout:
  description:
    visible: false
---

# FTP - Anonymous Access

1. Run the following Nmap command to check whether anonymous FTP access is enabled:

```bash
nmap --script ftp-anon -p21 127.0.0.1
```

2. Anonymous access is detected.

<figure><img src="../../.gitbook/assets/Pasted image 20230808195047.png" alt=""><figcaption></figcaption></figure>

3. Log in with the following credentials: **user**: `anonymous` | **password**: press Enter.

<figure><img src="../../.gitbook/assets/Pasted image 20230808194951.png" alt="" width="397"><figcaption></figcaption></figure>
