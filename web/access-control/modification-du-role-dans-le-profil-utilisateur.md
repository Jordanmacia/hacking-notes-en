---
icon: user-lock
---

# Modification du rôle dans le profil utilisateur

### User role can be modified in user profile

{% embed url="https://portswigger.net/web-security/access-control/lab-user-role-can-be-modified-in-user-profile" %}

Ce labo contient un panneau d’administration situé à **/admin**, accessible uniquement aux utilisateurs connectés ayant un **roleid = 2**.\
La mission consiste à modifier notre propre rôle, accéder à l’interface admin et supprimer l’utilisateur **carlos**.

1. Nous nous connectons avec les identifiants fournis :\
   **wiener : peter**
2. Dans la section de profil, la modification de l’adresse e-mail est envoyée via une requête JSON, par exemple :

```json
{
"email":"jordan@test.com"
}
```

La réponse renvoie ces données directement en JSON, ce qui montre qu’aucun filtrage strict n’est appliqué.

<figure><img src="../../.gitbook/assets/image (3097).png" alt=""><figcaption></figcaption></figure>

En injectant un paramètre supplémentaire **roleid**, nous testons :

```json
{
"email":"jordan@test.com",
"roleid": 2
}
```

5. Le serveur accepte cette modification et renvoie un **302 Found**, confirmant que notre rôle a bien été changé en **2**.
6. Une fois promus administrateur, nous avons accès à **/admin**, où il suffit d’utiliser la fonctionnalité pour **supprimer l’utilisateur&#x20;**_**carlos**_ et ainsi résoudre le labo.

<figure><img src="../../.gitbook/assets/image (248).png" alt="" width="563"><figcaption></figcaption></figure>
