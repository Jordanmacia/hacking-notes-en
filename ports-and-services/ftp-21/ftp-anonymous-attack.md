---
icon: folder-open
---

# FTP - Attaque anonyme

1. Nous lançons la commande suivante avec Nmap pour vérifier si le FTP présente une vulnérabilité :

```bash
nmap --script ftp-anon -p21 127.0.0.1
```

2. Il détecte la vulnérabilité Anonymous.

<figure><img src="../../.gitbook/assets/Pasted image 20230808195047.png" alt=""><figcaption></figcaption></figure>

3. Nous utilisons simplement les identifiants suivants : **utilisateur** : "anonymous" | **mot de passe** "on appuie sur Entrée"

<figure><img src="../../.gitbook/assets/Pasted image 20230808194951.png" alt="" width="397"><figcaption></figcaption></figure>
