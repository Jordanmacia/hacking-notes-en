---
icon: magnifying-glass
---

# Énumération des partages réseau

### Trouver les partages du domaine

{% code overflow="wrap" %}
```powershell
Find-DomainShare
```
{% endcode %}

Cette commande recherche les ressources partagées accessibles sur le domaine.

Exemples de partages intéressants :

* `SYSVOL`
* `NETLOGON`
* partages utilisateurs ;
* partages administratifs ;
* dossiers contenant des scripts ou configurations.

<figure><img src="../../.gitbook/assets/{B156C546-AB8D-4ACE-8925-43B6698CB6C5}.png" alt=""><figcaption></figcaption></figure>
