---
icon: users
---

# Groupe utilisateur (adm) - Élévation de privilèges Linux

> Le groupe "adm" a généralement des autorisations pour accéder aux journaux système dans le répertoire /var/log et à d'autres ressources liées à l'administration du système.

Avec **find**, nous recherchons tous les journaux du serveur :

```bash
find /var/log -group adm 2>/dev/null
```

<figure><img src="../../.gitbook/assets/Pasted image 20231127224142.png" alt=""><figcaption></figcaption></figure>

Nous constatons que nous avons accès aux journaux, par exemple, d'**apache2** :

<figure><img src="../../.gitbook/assets/Pasted image 20231127224031.png" alt=""><figcaption></figcaption></figure>

Souvent, ces documents peuvent contenir des **informations confidentielles** :

<figure><img src="../../.gitbook/assets/Pasted image 20231127224359.png" alt=""><figcaption></figcaption></figure>
