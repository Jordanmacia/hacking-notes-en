---
icon: id-card
---

# SUID (Base64) - Linux Privilege Escalation

### Exemple Base64

Search [GTFOBins](https://gtfobins.github.io/) and filter by **Base64**:

<figure><img src="../../.gitbook/assets/Pasted image 20231120233713.png" alt=""><figcaption></figcaption></figure>

If we try to view the file with **cat**, we do not have permissions, but if we **convert to Base64** the file then reconvert it, we can see the content:

<figure><img src="../../.gitbook/assets/Pasted image 20231120232307.png" alt=""><figcaption></figcaption></figure>
