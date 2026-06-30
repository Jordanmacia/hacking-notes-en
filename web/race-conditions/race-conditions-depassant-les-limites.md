---
icon: stopwatch
---

# Race conditions dépassant les limites

### Limit overrun race conditions

{% embed url="https://portswigger.net/web-security/race-conditions/lab-race-conditions-limit-overrun" %}

Le flux d’achat contient une **condition de course** qui permet d’obtenir un **prix non prévu** lors du paiement.

#### Objectif

Acheter avec succès la **Lightweight L33t Leather Jacket**.

#### Données / prérequis

* Identifiants : `wiener:peter`
* Code promo (20%) : `PROMO20`
* Crédit disponible : **50 $**

<figure><img src="../../.gitbook/assets/{944C81AC-4354-4BC2-8DE1-F965C756CC1A}.png" alt=""><figcaption></figcaption></figure>

* Prix de la veste : **1300 $**

<figure><img src="../../.gitbook/assets/{E59C4756-54D8-443B-A799-75A464062A67}.png" alt=""><figcaption></figcaption></figure>

### Observation du comportement

1. Ajouter la veste au panier.
2. Appliquer le coupon `PROMO20`.
3. Si on essaye d’appliquer le coupon une seconde fois “normalement”, l’application répond : **coupon already applied**.

<figure><img src="../../.gitbook/assets/{F3777B3E-48EE-4557-B9BC-429A5151C008}.png" alt="" width="563"><figcaption></figcaption></figure>

La requête d’application du coupon ressemble à ceci (form URL-encoded) :

```bash
csrf=7QYFGBaACc8P5YOfUHR4S85oo95uA0Vb&coupon=PROMO20
```

### Exploitation manuelle (Burp Repeater)

1. Envoyer la requête d’application du coupon vers **Repeater**.
2. Créer un **groupe** dans Repeater.

<figure><img src="../../.gitbook/assets/{7930725F-7452-4FEB-9AE5-5A3B6689234F}.png" alt="" width="563"><figcaption></figcaption></figure>

* Dupliquer l’onglet de la requête \~20 fois (**Duplicate tab**).

<figure><img src="../../.gitbook/assets/{584C98C5-87B5-4093-BA1A-FDFF28468AC2}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{5D6306B5-1BEB-4008-BB05-D50E1309FFB1}.png" alt=""><figcaption></figcaption></figure>

Envoyer les requêtes **en parallèle**.

<figure><img src="../../.gitbook/assets/{E6CDA436-5E4B-491A-ACA0-74973BB14353}.png" alt=""><figcaption></figcaption></figure>

Résultat constaté : la plupart des requêtes sont **validées**, et le total devient **\~37 $**, ce qui permet d’acheter malgré le prix initial (1300 $) et le crédit limité.

<figure><img src="../../.gitbook/assets/{BF3732E3-06D8-4A81-B5B6-2190386B9AC9}.png" alt=""><figcaption></figcaption></figure>

### Exploitation “automatique” (Custom action Burp Suite Pro)

Le lab recommande d’utiliser **Trigger race conditions** (Burp Suite Professional) via une **Custom action**.

{% embed url="https://github.com/PortSwigger/bambdas/blob/main/CustomAction/ProbeForRaceCondition.bambda" %}

#### 1) Ajouter le script (Bambda Library)

Aller dans **Extensions → Bambda library**, puis ajouter :

* **id**: `eb57d5bd-33e2-4a8c-bf51-bc81bd26613a`
* **name**: `Probe for race condition`
* **function**: `CUSTOM_ACTION`
* **location**: `REPEATER`

```javascript
id: eb57d5bd-33e2-4a8c-bf51-bc81bd26613a
name: Probe for race condition
function: CUSTOM_ACTION
location: REPEATER
source: |+
  /**
  * Repeats the request 10 times to trigger race conditions or request smuggling, using the single-packet attack for HTTP/2, and last-byte synchronisation for HTTP/1
  *
  * @author James Kettle
  **/
  int NUMBER_OF_REQUESTS = 10;
  var reqs = new ArrayList<HttpRequest>();
  for (int i = 0; i < NUMBER_OF_REQUESTS; i++) {
      reqs.add(requestResponse.request());
  }
  
  var responses = api().http().sendRequests(reqs); 
  var codes = responses.stream().map(HttpRequestResponse::response).map(HttpResponse::statusCode).toList();
  logging().logToOutput(codes);
```

<figure><img src="../../.gitbook/assets/{69D346CD-E49B-46B1-8F5F-11E850ED3E03}.png" alt=""><figcaption></figcaption></figure>

#### 2) Lancer depuis Repeater

1. Dans Repeater : **Custom action** → ajouter depuis les _samples_.

<figure><img src="../../.gitbook/assets/{668FF286-DE9E-4B8E-BAFC-3EDBE64C17AA}.png" alt="" width="548"><figcaption></figcaption></figure>

* Charger la custom action créée.

<figure><img src="../../.gitbook/assets/{C0F85A68-691D-45D2-B99A-C14886278A6A}.png" alt=""><figcaption></figcaption></figure>

Tester avec **30 requêtes**.

on voit les **codes de statut** (pour 30 envois) et on peut déclencher plus facilement la condition de course

<figure><img src="../../.gitbook/assets/{4BB4F25E-E949-44D6-9EE7-C487F778830E}.png" alt=""><figcaption></figcaption></figure>
