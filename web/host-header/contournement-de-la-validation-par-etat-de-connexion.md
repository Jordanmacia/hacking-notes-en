---
icon: globe
---

# Contournement de la validation par état de connexion

### Host validation bypass via connection state attack

{% embed url="https://portswigger.net/web-security/host-header/exploiting/lab-host-header-host-validation-bypass-via-connection-state-attack" %}

**Description de la vulnérabilité**

Ce laboratoire présente une vulnérabilité de type **SSRF basée sur le routage via l’en-tête Host**, liée à une mauvaise gestion de l’état de la connexion côté serveur.

Bien que le serveur frontal semble valider correctement l’en-tête `Host`, il fait une **hypothèse dangereuse** :

> toutes les requêtes envoyées sur une même connexion TCP sont considérées comme fiables si la **première requête** est valide.

Cela permet d’injecter une requête malveillante ultérieure sur la même connexion, en contournant la validation initiale.

**Objectif du laboratoire**

* Accéder au panneau d’administration interne :\
  `http://192.168.0.1/admin`
* Supprimer l’utilisateur **carlos**

**Observation initiale**

Une requête directe vers l’IP interne est bloquée :

```http
GET / HTTP/1.1
Host: 192.168.0.1
```

Le serveur rejette cette requête, ce qui confirme qu’une validation du `Host` est bien en place **au niveau de la première requête**.

<figure><img src="../../.gitbook/assets/{66EAD875-C290-48AB-86B2-6054CF9ECE86}.png" alt=""><figcaption></figcaption></figure>

**Exploitation : attaque par état de connexion**

L’idée est d’envoyer **plusieurs requêtes sur la même connexion TCP** :

1. Une première requête légitime vers l’hôte public (acceptée).
2. Une seconde requête malveillante vers l’IP interne, envoyée **sur la même connexion**.

<figure><img src="../../.gitbook/assets/{7C1D0937-5E3E-4E83-8F29-42F59338EF12}.png" alt=""><figcaption></figcaption></figure>

Dans Burp Suite, cela se fait en :

* Groupant les requêtes
* Utilisant **Send group in single connection**

<figure><img src="../../.gitbook/assets/{E961F29C-9FAA-4C08-A8CE-75A3D270193E}.png" alt=""><figcaption></figcaption></figure>

**Accès au panneau d’administration**

Une fois la connexion établie avec une requête valide, la requête suivante vers l’admin interne est acceptée :

```http
GET /admin HTTP/1.1
Host: 192.168.0.1
```

Le panneau d’administration interne devient alors accessible.

<figure><img src="../../.gitbook/assets/{C76FC4FB-52F9-4BFD-B3F9-CE9040DB5411}.png" alt=""><figcaption></figcaption></figure>

**Suppression de l’utilisateur**

La suppression de l’utilisateur nécessite une requête POST :

```http
POST /admin/delete HTTP/1.1
Host: 192.168.0.1

csrf=ppBVKn8wVrgZifEETHsn48Hykwiq8yFO&username=carlos
```

Réponse du serveur :

<figure><img src="../../.gitbook/assets/{2A1D959A-10BF-4B0A-A3FF-6907C0A91CD6}.png" alt="" width="446"><figcaption></figcaption></figure>
