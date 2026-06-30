---
icon: key
---

# Forçage de liaison entre profils OAuth

### jForced OAuth profile linking

{% embed url="https://portswigger.net/web-security/oauth/lab-oauth-forced-oauth-profile-linking" %}

**Description du laboratoire**

Ce laboratoire propose une fonctionnalité permettant de lier un profil de réseau social à un compte utilisateur afin de se connecter via OAuth au lieu d’utiliser l’authentification classique.\
En raison d’une implémentation non sécurisée du flux OAuth côté client, un attaquant peut détourner ce mécanisme pour associer son propre profil social au compte d’un autre utilisateur.

Objectif :\
Réaliser une attaque CSRF pour lier votre profil de réseau social au compte administrateur du site, puis accéder au panneau d’administration et supprimer l’utilisateur **carlos**.

Contraintes :

* L’administrateur ouvre systématiquement tout contenu envoyé depuis le serveur d’exploitation.
* L’administrateur dispose toujours d’une session active sur le site du blog.

**Comptes disponibles**

* Compte du site : `wiener / peter`
* Profil réseau social : `peter.wiener / hotdog`

<figure><img src="../../.gitbook/assets/{9B021944-FC9E-4C73-9DB7-08132E7AB7A7}.png" alt=""><figcaption></figcaption></figure>

**Analyse du mécanisme OAuth**

* Le site permet une connexion classique via identifiant et mot de passe.

<figure><img src="../../.gitbook/assets/{BDD5638A-9B29-4D3C-9D5D-18C54D3C0CCD}.png" alt=""><figcaption></figcaption></figure>

Une connexion via OAuth (réseau social) est également disponible.

<figure><img src="../../.gitbook/assets/{89AC4528-028A-406A-BC4C-451101EF9EE2}.png" alt=""><figcaption></figcaption></figure>

* Un utilisateur déjà existant peut lier un profil de réseau social à son compte.

Lors de la liaison, une requête OAuth est envoyée vers le point d’authentification :

{% code overflow="wrap" %}
```http
GET /auth?client_id=s4z8vs36ubaet908r8qfn&redirect_uri=https://0ac30047040d749984bf3b740088002a.web-security-academy.net/oauth-linking&response_type=code&scope=openid%20profile%20email HTTP/2
```
{% endcode %}

Après authentification, l’utilisateur est redirigé vers une URL contenant un code OAuth :

```http
GET /oauth-linking?code=pYNeIWIFHaUh_fmTub7fAYLzcyNAEvDoKMh9iljTU1Q HTTP/2
```

Ce code :

* Est à usage unique
* Permet de lier le profil OAuth au compte actuellement authentifié

<figure><img src="../../.gitbook/assets/{A9D8B5BA-F9CD-40E4-BD38-AFF0BBAC7822}.png" alt=""><figcaption></figcaption></figure>

**Exploitation de la vulnérabilité**

1. Démarrer la procédure de liaison entre votre compte et votre profil de réseau social.
2. Intercepter et copier l’URL `/oauth-linking?code=...`.

<figure><img src="../../.gitbook/assets/{ECCD32A8-D5CE-4500-839C-4FB22D160CDE}.png" alt=""><figcaption></figcaption></figure>

Abandonner la requête afin que le code ne soit pas consommé.

Depuis le serveur d’exploitation, envoyer cette URL à l’administrateur via une attaque CSRF, par exemple à l’aide d’une iframe

{% code overflow="wrap" %}
```javascript
<iframe src="https://0ac30047040d749984bf3b740088002a.web-security-academy.net/oauth-linking?code=pYNeIWIFHaUh_fmTub7fAYLzcyNAEvDoKMh9iljTU1Q"></iframe>
```
{% endcode %}

L’administrateur charge la page :

<figure><img src="../../.gitbook/assets/{330F7921-1FBF-42B5-B2E6-1092A03CEAF4}.png" alt=""><figcaption></figcaption></figure>

Le code OAuth est consommé

<figure><img src="../../.gitbook/assets/{90C1F5AB-FC90-4ABF-A46B-A30DD3BA4409}.png" alt=""><figcaption></figcaption></figure>

Le profil OAuth de l’attaquant est lié au compte administrateur

<figure><img src="../../.gitbook/assets/{1FF37DFD-0799-4E65-B448-ABD61F14B3AF}.png" alt=""><figcaption></figcaption></figure>
