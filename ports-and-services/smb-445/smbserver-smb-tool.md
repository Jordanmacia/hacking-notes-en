---
icon: network-wired
---

# SMBServer (outil SMB)

> **SMB (Server Message Block)** est un protocole de partage de fichiers utilisé principalement dans les réseaux Windows. Il permet à un client d'accéder aux fichiers, imprimantes et autres ressources sur un serveur. `smbserver` permet de créer un serveur SMB sur une machine. Il permet de partager des répertoires et de les rendre accessibles via le réseau local. Cela peut être utile pour tester des configurations SMB ou pour effectuer des tests de sécurité dans un environnement contrôlé.

### SMB File Sharing

```bash
smbserver.py share $(pwd) -smb2support
```

* **`share`** : Nom du partage SMB.
* **`$(pwd)`** : Répertoire courant que vous souhaitez partager.
* **`-smb2support`** : Option pour activer la prise en charge de SMB2 (version améliorée du protocole SMB).

### **Accès au partage SMB**

Une fois le serveur SMB lancé, vous pouvez accéder à votre partage à partir d'un autre appareil en utilisant l'adresse suivante :

```bash
\\10.10.10.10\share\file
```
