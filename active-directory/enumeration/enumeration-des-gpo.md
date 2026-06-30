---
icon: magnifying-glass
---

# Énumération des GPO

### Lister les GPO

{% code overflow="wrap" %}
```ps
Get-NetGPO
```
{% endcode %}

Afficher seulement les noms :

{% code overflow="wrap" %}
```bash
Get-NetGPO | select displayname
```
{% endcode %}

Les GPO, ou **Group Policy Objects**, permettent d’appliquer des politiques de sécurité ou de configuration.

Elles peuvent contenir des informations importantes comme :

* scripts de connexion ;
* configurations locales ;
* règles de pare-feu ;
* paramètres de sécurité ;
* restrictions utilisateur ;
* groupes locaux configurés par GPO.

### GPO liées à un ordinateur

Cette commande permet d’identifier les GPO appliquées à une machine spécifique.

{% code overflow="wrap" %}
```powershell
Get-NetGPO -ComputerIdentify WS02
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3209).png" alt=""><figcaption></figcaption></figure>
