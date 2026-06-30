---
icon: globe
---

# Contournement d’authentification via l’en-tête Host

### Host header authentication bypass

{% embed url="https://portswigger.net/web-security/host-header/exploiting/lab-host-header-authentication-bypass" %}

**Description du laboratoire**

Ce laboratoire repose sur une mauvaise hypothèse côté serveur : le niveau de privilège de l’utilisateur est déterminé en fonction de la valeur de l’en-tête HTTP **Host**.\
En manipulant cet en-tête, il est possible d’accéder à des fonctionnalités réservées à l’administrateur.

**Objectif :**\
Accéder au panneau d’administration et supprimer l’utilisateur **carlos**.

**Comportement initial observé**

Lorsque l’on tente d’accéder à la page d’administration avec une requête standard, l’accès est refusé.

Requête classique :

```http
GET /admin HTTP/2
Host: 0aa100b30336117186f29ede001a0029.web-security-academy.net
```

Réponse : accès non autorisé

<figure><img src="../../.gitbook/assets/{4B62D5F6-47B4-43E0-BF43-128A8E37AB47}.png" alt=""><figcaption></figcaption></figure>

**Analyse de la vulnérabilité**

L’application semble accorder des privilèges élevés lorsque la requête provient d’un hôte considéré comme « interne » ou de confiance, par exemple **localhost**.\
Aucune vérification supplémentaire n’est effectuée pour confirmer l’origine réelle de la requête.

```http
Host: 0aa100b30336117186f29ede001a0029.web-security-academy.net
```

<figure><img src="../../.gitbook/assets/{D870FDF8-AE94-45F6-AF36-3914D2F04AB3}.png" alt=""><figcaption></figcaption></figure>

**Exploitation**

Il suffit de modifier manuellement la valeur de l’en-tête **Host** dans la requête HTTP.

Requête modifiée :

```http
Host: localhost
```

Résultat : accès autorisé au panneau d’administration

<figure><img src="../../.gitbook/assets/{D9A1CBB4-5DE0-4245-B55A-E1D004716379}.png" alt=""><figcaption></figcaption></figure>

**Action finale**

Une fois l’accès administrateur obtenu, il est possible de supprimer l’utilisateur cible :

```bash
/admin/delete?username=carlos
```

<figure><img src="../../.gitbook/assets/{213232A9-74E3-4DCB-A156-C15A888B25F2}.png" alt=""><figcaption></figcaption></figure>
