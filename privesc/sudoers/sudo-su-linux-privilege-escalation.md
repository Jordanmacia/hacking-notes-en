---
icon: terminal
---

# Sudo (su) - Élévation de privilèges Linux

**Groupe Sudo :** En vérifiant les groupes d'utilisateurs, nous constatons que l'utilisateur "pi" appartient au groupe sudo. Étant donné que nous connaissons déjà son mot de passe, nous pouvons obtenir les privilèges root.

```bash
id
```

<figure><img src="../../.gitbook/assets/image (991).png" alt=""><figcaption></figcaption></figure>

Ensuite, nous exécutons `sudo su` et saisissons le mot de passe de l'utilisateur "pi" :

```bash
sudo su
```
