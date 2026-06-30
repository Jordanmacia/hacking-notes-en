---
icon: lightbulb
---

# Confiance excessive côté client

### Excessive trust in client-side controls

{% embed url="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-excessive-trust-in-client-side-controls" %}

**Description du laboratoire**

Cette application ne valide pas correctement les données envoyées par le client.\
Il est possible d’exploiter une faille logique dans le processus d’achat afin de modifier le prix d’un produit.\
L’objectif est d’acheter une **“Lightweight l33t leather jacket”** à un prix non prévu par l’application.

Identifiants fournis :

* **Utilisateur** : wiener
* **Mot de passe** : peter

**Analyse du comportement**

Un panier d’achat est disponible sur le site

<figure><img src="../../.gitbook/assets/image (211).png" alt=""><figcaption></figcaption></figure>

Lors de l’ajout d’un produit au panier, une requête **POST** est envoyée avec plusieurs paramètres, dont le prix.

<figure><img src="../../.gitbook/assets/image (212).png" alt=""><figcaption></figcaption></figure>

Exemple de requête observée lors d’un ajout standard au panier :

```bash
productId=1&redir=PRODUCT&quantity=1&price=133700
```

Le paramètre **price** est entièrement contrôlé par le client et n’est pas correctement vérifié côté serveur.

**Exploitation**

En modifiant manuellement la valeur du paramètre **price** dans la requête, par exemple :

```bash
productId=1&redir=PRODUCT&quantity=1&price=0
```

<figure><img src="../../.gitbook/assets/image (213).png" alt=""><figcaption></figcaption></figure>

le serveur accepte la requête sans effectuer de validation stricte.

<figure><img src="../../.gitbook/assets/image (214).png" alt=""><figcaption></figcaption></figure>

**Résultat**

Le produit est ajouté au panier et l’achat peut être validé, malgré un prix manipulé côté client.\
Cela démontre une confiance excessive accordée aux contrôles côté navigateur, permettant de contourner la logique métier prévue.

<figure><img src="../../.gitbook/assets/image (215).png" alt=""><figcaption></figcaption></figure>
