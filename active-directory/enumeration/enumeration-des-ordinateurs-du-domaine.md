---
icon: magnifying-glass
---

# Énumération des ordinateurs du domaine

### Avec le module Active Directory

Lister tous les ordinateurs :

{% code overflow="wrap" %}
```powershell
Get-ADComputer -Filter *
```
{% endcode %}

Filtrer les informations :

{% code overflow="wrap" %}
```powershell
Get-ADComputer -Filter *  | select DNSHostName, Name, SID
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3205).png" alt=""><figcaption></figcaption></figure>

### Avec PowerView

{% code overflow="wrap" %}
```powershell
Get-NetComputer
```
{% endcode %}

Cette commande permet de récupérer des informations comme :

* le nom de la machine ;
* le système d’exploitation ;
* la version de Windows ;
* le type de compte SAM ;
* la date du dernier changement de mot de passe machine.

<figure><img src="../../.gitbook/assets/image (3206).png" alt=""><figcaption></figcaption></figure>

### Vérifier si les machines sont allumées

{% code overflow="wrap" %}
```powershell
Get-NetComputer -Ping | select name,operatingsystem
```
{% endcode %}

Cette commande permet d’identifier les machines joignables sur le réseau.

<figure><img src="../../.gitbook/assets/image (3207).png" alt=""><figcaption></figcaption></figure>
