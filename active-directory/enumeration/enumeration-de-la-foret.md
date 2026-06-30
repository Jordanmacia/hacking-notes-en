---
icon: magnifying-glass
---

# Énumération de la forêt

### Voir les domaines de la forêt

{% code overflow="wrap" %}
```bash
Get-NetForestDomain
```
{% endcode %}

Cette commande permet d’identifier les domaines présents dans la forêt Active Directory.

Utile pour repérer :

* des domaines enfants ;
* des relations inter-domaines ;
* des surfaces d’attaque plus larges dans un lab multi-domaines.

<figure><img src="../../.gitbook/assets/image (3211).png" alt=""><figcaption></figcaption></figure>
