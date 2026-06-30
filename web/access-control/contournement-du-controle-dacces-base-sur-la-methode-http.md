---
icon: user-lock
---

# Contournement du contrôle d’accès basé sur la méthode HTTP

### Method-based access control can be circumvented

{% embed url="https://portswigger.net/web-security/access-control/lab-method-based-access-control-can-be-circumvented" %}

Dans ce laboratoire, les contrôles d’accès reposent en partie sur la méthode HTTP utilisée. Après s’être connecté avec les identifiants _administrator:admin_, on peut observer librement le panneau d’administration.

L’objectif est de se connecter avec les identifiants _wiener:peter_ et d’exploiter la mauvaise implémentation du contrôle pour s’attribuer le rôle d’administrateur.

<figure><img src="../../.gitbook/assets/{8AB498A1-1904-4707-905C-D860EE732248}.png" alt=""><figcaption></figcaption></figure>

Après connexion en tant qu’administrateur, on découvre l’interface permettant d’augmenter ou de diminuer les privilèges d’un utilisateur.\
En interceptant la requête envoyée lors d’une modification :

```http
POST /admin-roles
username=carlos&action=upgrade
```

on constate que cette action nécessite les droits admin lorsqu’elle est envoyée en **POST**.

Cependant, lorsque l’on tente de reproduire cette requête avec la session de _wiener_, l’application renvoie un message d’accès refusé.

<figure><img src="../../.gitbook/assets/{95C407C9-E23B-4E6C-932B-7CC6C121A993}.png" alt=""><figcaption></figcaption></figure>

En revanche, si l’on remplace la méthode POST par **GET**, le contrôle échoue :

```http
GET /admin-roles?username=wiener&action=upgrade
```

Cette requête passe avec succès et retourne un **200 OK**, ce qui permet d’élever les privilèges de _wiener_ au rang d’administrateur.

<figure><img src="../../.gitbook/assets/{3FA4D10C-6735-4843-B5E8-83635038B93A}.png" alt=""><figcaption></figcaption></figure>
