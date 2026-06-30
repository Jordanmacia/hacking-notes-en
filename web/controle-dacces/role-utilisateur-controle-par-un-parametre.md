---
icon: user-lock
---

# Rôle utilisateur contrôlé par un paramètre

### User role controlled by request parameter

{% embed url="https://portswigger.net/web-security/access-control/lab-user-role-controlled-by-request-parameter" %}

Ce laboratoire dispose d’un panneau d’administration accessible via **/admin**, qui détermine si un utilisateur est administrateur en se basant sur un cookie **facilement falsifiable**.\
L’objectif est d’accéder au panneau d’administration, puis de supprimer l’utilisateur **carlos**.\
On peut se connecter avec les identifiants suivants : **wiener:peter**.

<figure><img src="../../.gitbook/assets/image (262).png" alt=""><figcaption></figcaption></figure>

Après avoir modifié l’adresse e-mail, on remarque qu’un cookie indique simplement **true** ou **false** pour le rôle administrateur.

<figure><img src="../../.gitbook/assets/image (263).png" alt="" width="563"><figcaption></figcaption></figure>

En changeant sa valeur à **true**, le panneau d’administration devient accessible.

<figure><img src="../../.gitbook/assets/image (264).png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (265).png" alt="" width="537"><figcaption></figcaption></figure>
