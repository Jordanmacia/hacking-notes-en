---
icon: magnifying-glass
---

# Énumération locale de la machine

### Informations de base sur l’utilisateur et la machine

Afficher le nom de l’utilisateur courant :

```powershell
$env:Username
```

Afficher le domaine de l’utilisateur :

```powershell
$env:UserDomain
```

Afficher le nom de la machine :

```powershell
$env:ComputerName
```

Ces commandes permettent de savoir rapidement :

* avec quel utilisateur on travaille ;
* sur quelle machine on se trouve ;
* dans quel domaine ou groupe de travail on est connecté.

### Énumération des groupes locaux

Avec PowerView :

```powershell
Get-NetLocalGroup
```

Avec PowerShell natif :

```powershell
Get-LocalGroup
```

Ces commandes affichent les groupes locaux de la machine, par exemple :

* `Administrateurs`
* `Utilisateurs`
* `Utilisateurs du Bureau à distance`
* `Invités`

### Voir les membres du groupe Administrateurs

Avec PowerView :

```powershell
Get-NetLocalGroupMember -Groupname Administradores | Select-Object MemberName, IsGroup, IsDomain
```

Avec PowerShell natif :

```powershell
Get-LocalGroupMember -Group Administradores
```

Cette étape est importante pour identifier :

* les administrateurs locaux ;
* les groupes du domaine ajoutés localement ;
* les utilisateurs avec des privilèges élevés sur la machine.

### Voir les groupes auxquels appartient un utilisateur

Avec PowerView :

```powershell
Get-NetGroup -UserName "user1" | select name
```

Cela permet de savoir dans quels groupes se trouve un utilisateur précis.

Exemple d’intérêt :

* vérifier si `user1` appartient à un groupe privilégié ;
* identifier des groupes intéressants comme `Administrateurs`, `RDPUsers`, `Executives`, etc.
