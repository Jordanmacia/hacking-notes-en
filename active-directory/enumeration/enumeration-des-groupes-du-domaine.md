---
icon: magnifying-glass
---

# Énumération des groupes du domaine

### Lister les groupes

Avec PowerView :

{% code overflow="wrap" %}
```ps
Get-DomainGroup
```
{% endcode %}

Cette commande donne des informations comme :

* nom du groupe ;
* date de création ;
* description ;
* type de groupe ;
* attributs associés.

<figure><img src="../../.gitbook/assets/{FF6789EF-076C-4456-8D67-BE362A26F6A4}.png" alt=""><figcaption></figcaption></figure>

### Voir les membres d’un groupe

{% code overflow="wrap" %}
```powershell
Get-NetGroupMember -Identity "Administradores"
```
{% endcode %}

Filtrer uniquement les noms des membres :

```powershell
Get-NetGroupMember -Identity "Administradores" | select MemberName
```

<figure><img src="../../.gitbook/assets/{784AA820-0852-4738-BBA7-B57AF8F43CAD}.png" alt=""><figcaption></figcaption></figure>

Cela permet d’identifier rapidement les utilisateurs ou groupes membres d’un groupe sensible.
