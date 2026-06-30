---
icon: magnifying-glass
---

# Énumération des utilisateurs du domaine

### Avec le module Active Directory

Lister tous les utilisateurs :

{% code overflow="wrap" %}
```powershell
Get-ADUser -Filter *
```
{% endcode %}

Filtrer les informations intéressantes :

{% code overflow="wrap" %}
```powershell
Get-ADUser -Filter * | select Name,ObjectClass,ObjectGuid
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3203).png" alt=""><figcaption></figcaption></figure>

### Avec PowerView

Lister les utilisateurs :

{% code overflow="wrap" %}
```ps
Get-NetUser
```
{% endcode %}

Filtrer certains champs :

{% code overflow="wrap" %}
```powershell
Get-NetUser | select name, lastlogoff, lastlogon
```
{% endcode %}

PowerView donne souvent davantage d’informations directement exploitables, par exemple :

* nombre de connexions ;
* dernière connexion ;
* dernier échec de connexion ;
* date de création du compte ;
* date du dernier changement de mot de passe ;
* attributs du compte.

<figure><img src="../../.gitbook/assets/image (3204).png" alt=""><figcaption></figcaption></figure>
