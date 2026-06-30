---
icon: magnifying-glass
---

# Module PowerShell pour Active Directory

### Objectif

Le module Active Directory permet d’utiliser des commandes comme :

{% code overflow="wrap" %}
```powershell
Get-ADDomain
Get-ADUser
Get-ADComputer
Get-ADDomainController
```
{% endcode %}

Sur un contrôleur de domaine, ce module est généralement disponible par défaut.

Sur une machine Windows 10 classique, il n’est souvent pas installé.

<figure><img src="../../.gitbook/assets/image (3200).png" alt=""><figcaption></figcaption></figure>

### Charger les informations du domaine

Sur le contrôleur de domaine :

```bash
Get-ADDomain
```

Cette commande retourne des informations importantes comme :

* le nom du domaine ;
* le SID du domaine ;
* le mode fonctionnel du domaine ;
* la forêt ;
* le contrôleur de domaine principal ;
* l’infrastructure master ;
* les informations de configuration AD.

### Utiliser le module sur une machine sans RSAT

Le DLL peut être récupéré depuis le DC :

{% code overflow="wrap" %}
```bash
C:\Windows\Microsoft.Net\assembly\GAC_64\Microsoft.ActiveDirectory.Management\v4.0_10.0.0.0__31bf3856ad364e35\Microsoft.ActiveDirectory.Management.dll
```
{% endcode %}

On le copie ensuite sur `WS02`, puis on l’importe :

{% code overflow="wrap" %}
```powershell
Import-Module .\Microsoft.ActiveDirectory.Management.dll
```
{% endcode %}

Ensuite, on peut tester :

{% code overflow="wrap" %}
```powershell
Get-ADDomain
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3201).png" alt=""><figcaption></figcaption></figure>

### Alternative avec PowerView

Sans module Active Directory, PowerView propose des commandes équivalentes.

Obtenir les informations du domaine :

{% code overflow="wrap" %}
```powershell
Get-NetDomain
```
{% endcode %}

Obtenir la politique du domaine :

{% code overflow="wrap" %}
```powershell
Get-DomainPolicy
```
{% endcode %}

Afficher la section `SystemAccess` :

{% code overflow="wrap" %}
```powershell
(Get-DomainPolicy)."SystemAccess"
```
{% endcode %}

Cela permet d’obtenir des informations comme :

* la politique de mot de passe ;
* le verrouillage de compte ;
* l’âge maximum du mot de passe ;
* les paramètres de sécurité du domaine.
