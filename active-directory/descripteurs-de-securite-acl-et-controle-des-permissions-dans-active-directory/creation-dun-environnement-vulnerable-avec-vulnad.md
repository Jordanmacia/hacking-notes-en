---
icon: shield-halved
---

# Création d’un environnement vulnérable avec VulnAD

Dans ce lab, on utilise un script pour créer volontairement des utilisateurs, des groupes et des permissions vulnérables dans Active Directory.

L’objectif est de pouvoir s’entraîner à :

* identifier des ACL faibles ;
* comprendre les chemins de privilèges ;
* exploiter des permissions mal configurées ;
* visualiser les relations dans BloodHound.

On charge le script :

{% embed url="https://github.com/safebuffer/vulnerable-AD/blob/master/vulnad.ps1" %}

{% code overflow="wrap" %}
```powershell
. .\vulnap.ps1
```
{% endcode %}

Puis on exécute :

```powershell
Invoke-VulnAD -UsersLimit 100 -DomainName "whoami.local"
```

<figure><img src="../../.gitbook/assets/image (3247).png" alt=""><figcaption></figcaption></figure>

Cette commande crée plusieurs objets dans le domaine :

* utilisateurs ;
* groupes ;
* relations de permissions ;
* ACL vulnérables ;
* chemins de privilèges exploitables.

<figure><img src="../../.gitbook/assets/image (3248).png" alt=""><figcaption></figcaption></figure>
