---
icon: network-wired
---

# SMBClient (outil SMB)

> `smbclient` est un outil en ligne de commande permettant d'interagir avec des serveurs SMB/CIFS. Similaire à un client FTP, il permet d'accéder à des partages réseau, de naviguer dans les répertoires, de transférer des fichiers et de lister les ressources disponibles.

### **Ressources Partagées**

Pour obtenir une liste des ressources disponibles sur un serveur SMB :

```bash
smbclient -L 127.0.0.1 -N
```

<figure><img src="../../.gitbook/assets/image (1645).png" alt=""><figcaption></figcaption></figure>

### **Se connecter à un partage SMB avec une session null**

Pour accéder à un partage SMB sans fournir de credentials :

```bash
smbclient //serveur/partage -N
```
