---
icon: globe
---

# SSRF basé sur le routage

### Routing-based SSRF

{% embed url="https://portswigger.net/web-security/host-header/exploiting/lab-host-header-routing-based-ssrf" %}

**Description du laboratoire**

Ce laboratoire présente une vulnérabilité de type **SSRF basée sur le routage**, exploitable via la **cabecera Host**.\
L’application se fie à la valeur du champ `Host` pour déterminer la destination des requêtes, ce qui permet d’accéder à des ressources internes non exposées publiquement.

Objectif :

* Accéder au panneau d’administration interne hébergé sur une adresse IP du réseau `192.168.0.0/24`
* Supprimer l’utilisateur **carlos**

**Observation initiale**

Le point d’accès `/admin` n’est pas accessible depuis l’extérieur.\
Cependant, l’application relaie les requêtes en fonction de la valeur du champ `Host`, ce qui permet de rediriger la requête vers des adresses internes.

**Étape 1 – Scan du réseau interne**

On envoie la requête suivante vers **Intruder** afin de tester les adresses IP internes :

```http
GET /admin HTTP/2
Host: 192.168.0.X
```

⚠️ Important :

* Désactiver l’option **Update Host header** dans Burp, sinon l’attaque échoue.

<figure><img src="../../.gitbook/assets/{2B09BA49-05DD-4E1C-A851-5A650EFDF3C3}.png" alt=""><figcaption></figcaption></figure>

Résultat :

* L’adresse `192.168.0.221` renvoie une réponse **HTTP 200**, indiquant la présence du panneau d’administration interne.

<figure><img src="../../.gitbook/assets/{350C3618-8038-4523-9B3E-5E9CD07C20CE}.png" alt=""><figcaption></figcaption></figure>

**Étape 2 – Accès au panneau d’administration**

Une fois l’IP valide identifiée, on cible directement le panneau admin :

```http
GET /admin/delete?username=carlos HTTP/2
Host: 192.168.0.221
```

L’interface d’administration interne devient accessible.

<figure><img src="../../.gitbook/assets/{DF27F02D-DD3C-43FF-BEAC-DF0A39126856}.png" alt=""><figcaption></figcaption></figure>

**Étape 3 – Suppression de l’utilisateur carlos**

La suppression nécessite une requête **POST** avec un jeton CSRF valide :

```http
POST /admin/delete HTTP/2
Host: 192.168.0.221

csrf=iWyb78rJxAsoblmARVtqSef6YOsKG0Ph&username=carlos
```

Résultat :

* Le serveur répond avec **302 Found**, confirmant que l’utilisateur **carlos** a bien été supprimé.

<figure><img src="../../.gitbook/assets/{70F278BE-BBF2-4ABA-BF76-EB73C0EFB5B2}.png" alt=""><figcaption></figcaption></figure>
