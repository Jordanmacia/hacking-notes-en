---
icon: users
---

# Groupe utilisateur (Docker) - Élévation de privilèges Linux

> Dans Docker, l'accès aux ressources du système est géré différemment par rapport à un système d'exploitation traditionnel tel que Linux. Docker utilise des concepts tels que les images, les conteneurs et les volumes pour encapsuler et exécuter des applications de manière isolée.

Avec l'utilisateur **sans privilèges** (jordan), nous pouvons **exécuter des commandes** Docker:

<figure><img src="../../.gitbook/assets/Pasted image 20231127222341.png" alt=""><figcaption></figcaption></figure>

Avec la commande suivante, nous lançons un Docker qui **stocke la racine de l'utilisateur root** :

```bash
docker run --rm -dit -v /:/mnt/root --name privesc ubuntu
```

Nous pourrions également accorder des **permissions suid** à Bash :

<figure><img src="../../.gitbook/assets/Pasted image 20231127223425.png" alt=""><figcaption></figcaption></figure>

En allant dans le fichier **/mnt/etc/shadow**, nous trouvons les mots de passe hachés :

<figure><img src="../../.gitbook/assets/Pasted image 20231127223154.png" alt=""><figcaption></figcaption></figure>
