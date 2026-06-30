---
icon: magnifying-glass
---

# Recherche d’accès administrateur local

### Trouver les machines où l’utilisateur est admin local

{% code overflow="wrap" %}
```powershell
Find-LocalAdminAccess -Verbose
```
{% endcode %}

Cette commande teste sur quelles machines l’utilisateur courant possède des droits administrateur locaux.

C’est une commande très utile en phase d’énumération post-compromission dans un lab.

<figure><img src="../../.gitbook/assets/image (3212).png" alt=""><figcaption></figcaption></figure>

### Énumérer les administrateurs locaux sur plusieurs machines

{% code overflow="wrap" %}
```powershell
Invoke-EnumerateLocalAdmin -Verbose
```
{% endcode %}

Cette commande permet d’identifier les administrateurs locaux sur plusieurs hôtes du domaine.

<figure><img src="../../.gitbook/assets/image (3213).png" alt=""><figcaption></figcaption></figure>

### Chercher les sessions d’utilisateurs d’un groupe

{% code overflow="wrap" %}
```powershell
Invoke-UserHunter -GroupName "RDPUsers"
```
{% endcode %}

Cette commande recherche les sessions établies par des utilisateurs appartenant au groupe `RDPUsers`.

Cette commande recherche les sessions établies par des utilisateurs appartenant au groupe `RDPUsers`.

Elle peut permettre d’identifier :

* sur quelles machines un groupe est actif ;
* où sont connectés certains utilisateurs intéressants ;
* quelles machines méritent une analyse plus poussée.
