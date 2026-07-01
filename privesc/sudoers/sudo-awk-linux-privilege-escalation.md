---
icon: terminal
---

# Sudo (awk) - Linux Privilege Escalation

Run **sudo -l** to inspect the sudo policy:

```bash
sudo -l
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/Pasted image 20231119223515.png" alt=""><figcaption></figcaption></figure></div>

If we run with **sudo awk** and accept it, it means that it will not request a password and executes the command as root:

<figure><img src="../../.gitbook/assets/Pasted image 20231119223759.png" alt=""><figcaption></figcaption></figure>

Search [GTFOBins](https://gtfobins.github.io/) and filter by **awk**:

<figure><img src="../../.gitbook/assets/Pasted image 20231119224104.png" alt=""><figcaption></figcaption></figure>

Finally, if we execute the following command, we will get a **sh as root**:

<figure><img src="../../.gitbook/assets/Pasted image 20231119224238.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/Pasted image 20231119224002.png" alt=""><figcaption></figcaption></figure>
