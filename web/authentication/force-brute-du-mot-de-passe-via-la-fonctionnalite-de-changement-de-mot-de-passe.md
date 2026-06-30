---
icon: key
---

# Force brute du mot de passe via la fonctionnalité de changement de mot de passe

### Password brute-force via password change

{% embed url="https://portswigger.net/web-security/authentication/other-mechanisms/lab-password-brute-force-via-password-change" %}

Ce laboratoire présente une vulnérabilité dans la fonctionnalité de **changement de mot de passe**, permettant une attaque par **force brute**.\
Le but est d’identifier le mot de passe de **Carlos**, puis d’accéder à sa page **“My account”**.

**Identifiants fournis :**

* Utilisateur : `wiener`
* Mot de passe : `peter`

**Utilisateur cible :**

* `carlos`

{% embed url="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

Une section permet de changer le mot de passe après authentification.\
Lorsqu’un **mot de passe actuel incorrect** est fourni, l’application retourne un message d’erreur spécifique.

<figure><img src="../../.gitbook/assets/{DC9BF2F7-E41F-4D00-ADF9-7111E3DBF354}.png" alt=""><figcaption></figcaption></figure>

Exemple de requête envoyée par l’application :

{% code overflow="wrap" %}
```bash
username=wiener&current-password=test&new-password-1=test1234&new-password-2=test123
```
{% endcode %}

Si le champ `current-password` est invalide, l’erreur affichée indique que le mot de passe actuel est incorrect.

<figure><img src="../../.gitbook/assets/{498293B7-D204-419C-A18B-8BC457FB303A}.png" alt=""><figcaption></figcaption></figure>

Lorsque l’on remplace `wiener` par `carlos` dans la requête, **le message d’erreur reste identique**, tant que le mot de passe testé n’est pas le bon.vamos a hacer un attaque de tipo intruder

<figure><img src="../../.gitbook/assets/{E3795651-6554-4698-B348-00BE94804022}.png" alt=""><figcaption></figcaption></figure>

Cependant, pour **le mot de passe correct**, le message d’erreur change :\
au lieu de _“current password is incorrect”_, l’application indique que **les informations d’identification ne correspondent pas**.

Cette différence de réponse permet de **distinguer un mot de passe valide d’un invalide**.

<figure><img src="../../.gitbook/assets/{527509D2-E1A4-41E7-A224-3A9100A5010C}.png" alt=""><figcaption></figcaption></figure>
