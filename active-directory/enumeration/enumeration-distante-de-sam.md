---
icon: magnifying-glass
---

# Énumération distante de SAM

### Principe

SAM signifie **Security Account Manager**.

Il contient des informations sur :

* les comptes locaux ;
* les groupes locaux ;
* les appartenances aux groupes locaux.

Sur les anciennes versions de Windows, avant Windows 10 et Windows Server 2016, il était souvent possible d’énumérer certaines informations SAM à distance sans privilèges élevés.

### Énumérer les groupes locaux d’une machine distante

Avec PowerView :

```powershell
Get-NetLocalGroup -ComputerName WS02
```

Cette commande tente de récupérer les groupes locaux présents sur `WS02`.

### Alternative sans PowerView

Avec PowerShell remoting :

```powershell
Invoke-Command -ScriptBlock { Get-LocalGroupMember -Group Administradores } -ComputerName WS02
```

Cette commande exécute `Get-LocalGroupMember` directement sur `WS02`.

Elle nécessite généralement que :

* PowerShell Remoting soit activé ;
* l’utilisateur ait les droits nécessaires ;
* les règles réseau et pare-feu l’autorisent.

### Voir les utilisateurs connectés à une machine distante

Avec PowerView :

```powershell
Get-NetLoggedon
```

Cette commande permet d’identifier les utilisateurs actuellement authentifiés sur une machine.

Elle est utile pour savoir :

* où un utilisateur est connecté ;
* si un administrateur est actif sur une machine ;
* quelles machines peuvent être intéressantes pour une analyse plus poussée.

### Voir les sessions ouvertes vers sa machine

Avec PowerView :

```powershell
Get-NetSession
```

Cette commande affiche les sessions SMB établies vers la machine.

Par exemple, si un utilisateur tente d’accéder à :

```bash
\\WS01\c$
```

<figure><img src="../../.gitbook/assets/image (3196).png" alt=""><figcaption></figcaption></figure>

Alors la connexion peut apparaître dans les sessions visibles.
