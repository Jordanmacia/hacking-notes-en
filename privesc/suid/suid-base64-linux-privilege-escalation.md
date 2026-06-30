---
icon: id-card
---

# SUID (Base64) - Élévation de privilèges Linux

### Exemple Base64

Nous recherchons sur le site [gtfonbins](https://gtfobins.github.io/) et filtrons par **Base64** :

<figure><img src="../../.gitbook/assets/Pasted image 20231120233713.png" alt=""><figcaption></figcaption></figure>

Si nous essayons de voir le fichier avec **cat**, nous n'avons pas les autorisations, mais si nous **convertissons en Base64** le fichier puis le reconvertissons, nous pouvons voir le contenu :

<figure><img src="../../.gitbook/assets/Pasted image 20231120232307.png" alt=""><figcaption></figcaption></figure>
