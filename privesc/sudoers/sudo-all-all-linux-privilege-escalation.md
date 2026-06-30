---
icon: terminal
---

# Sudo (ALL:ALL) - Élévation de privilèges Linux

Avec la commande suivante, nous vérifions les permissions `sudo` :

```bash
sudo -l 
```

<figure><img src="../../.gitbook/assets/image (2755).png" alt=""><figcaption></figcaption></figure>

Si nous voyons que `www-data` peut exécuter n'importe quelle commande en tant que n'importe quel utilisateur (`(ALL : ALL) ALL`), nous pouvons alors exécuter un shell root avec :

```bash
sudo /bin/bash -p
```

<figure><img src="../../.gitbook/assets/image (2756).png" alt=""><figcaption></figcaption></figure>
