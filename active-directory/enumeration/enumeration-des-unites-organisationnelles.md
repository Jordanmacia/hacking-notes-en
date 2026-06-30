---
icon: magnifying-glass
---

# Énumération des unités organisationnelles

### Lister les OU

{% code overflow="wrap" %}
```powershell
Get-NetOu
```
{% endcode %}

Les OU, ou **Organizational Units**, servent à organiser les objets Active Directory.

Elles peuvent contenir :

* utilisateurs ;
* ordinateurs ;
* groupes ;
* autres OU.

<figure><img src="../../.gitbook/assets/image (3208).png" alt=""><figcaption></figcaption></figure>

Elles sont importantes car des GPO peuvent leur être appliquées.
