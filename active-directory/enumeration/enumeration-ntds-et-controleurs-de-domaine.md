---
icon: magnifying-glass
---

# Énumération NTDS et contrôleurs de domaine

### Avec le module Active Directory

Pour obtenir les informations sur les contrôleurs de domaine :

{% code overflow="wrap" %}
```powershell
Get-ADDomainController
```
{% endcode %}

Cette commande peut retourner :

* le nom du DC ;
* son hostname ;
* son site AD ;
* son IPv4 ;
* ses rôles ;
* son domaine ;
* sa forêt.

<figure><img src="../../.gitbook/assets/image (3202).png" alt=""><figcaption></figcaption></figure>

### Avec PowerView

{% code overflow="wrap" %}
```powershell
Get-NetDomainController
```
{% endcode %}

Commande équivalente avec PowerView.

Elle permet d’identifier rapidement le ou les contrôleurs de domaine.
