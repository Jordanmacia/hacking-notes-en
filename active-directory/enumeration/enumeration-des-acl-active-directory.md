---
icon: magnifying-glass
---

# Énumération des ACL Active Directory

### Principe

Les ACL, ou **Access Control Lists**, définissent les permissions appliquées à un objet Active Directory.

Elles permettent de savoir qui peut :

* lire un objet ;
* modifier un objet ;
* changer le mot de passe ;
* ajouter un membre à un groupe ;
* prendre le contrôle d’un objet ;
* déléguer des permissions.

### Lister les ACL

```powershell
Get-ObjectAcl
```

### ACL d’un objet précis

```powershell
Get-ObjectAcl -SamAccountName user1
```

Cette commande permet d’analyser les permissions appliquées à l’utilisateur `user1`.

<figure><img src="../../.gitbook/assets/image (3210).png" alt=""><figcaption></figcaption></figure>
