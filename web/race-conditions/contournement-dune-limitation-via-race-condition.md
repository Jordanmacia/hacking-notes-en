---
icon: stopwatch
---

# Contournement d’une limitation via Race condition

### Multi-endpoint race conditions

{% embed url="https://portswigger.net/web-security/race-conditions/lab-race-conditions-multi-endpoint" %}

### **Contexte du lab**

Le processus d’achat du site comporte une **condition de course entre plusieurs endpoints**. En exploitant le timing entre les requêtes, on peut faire valider un achat **à un prix non prévu** (ou avec un état de panier incohérent).\
Objectif : acheter la **Lightweight L33t Leather Jacket** alors que, normalement, le serveur bloque avec :\
\&#xNAN;**“Not enough store credit for this purchase”**.

Identifiants : `wiener:peter`

<figure><img src="../../.gitbook/assets/{B47E8373-ECD4-494A-9AA6-A888E3EAE15C}.png" alt=""><figcaption></figcaption></figure>

### 1) Obtenir du crédit via une gift card

On a la possibilité d’acheter une **gift card de 10$**.

1. Acheter la gift card.
2. Valider la carte : le site fournit un code, par exemple : `vataqFjyFB`

<figure><img src="../../.gitbook/assets/{DC3F7EEC-C060-4C59-B367-846FF624912C}.png" alt="" width="563"><figcaption></figcaption></figure>

Entrer le code dans le champ prévu → le **store credit** augmente.

<figure><img src="../../.gitbook/assets/{85D2CA60-EC8B-4680-A26A-18DA2DFD382E}.png" alt="" width="563"><figcaption></figcaption></figure>

### 2) Comprendre la protection côté serveur

Quand on essaie d’acheter la veste sans assez de crédit, le serveur renvoie :

`Not enough store credit for this purchase`

<figure><img src="../../.gitbook/assets/{536DBA98-EF59-40EB-8C88-08342EB010F1}.png" alt=""><figcaption></figcaption></figure>

Donc il existe une validation serveur qui vérifie si le crédit est suffisant **au moment du checkout**.

### 3) Idée de l’attaque : course entre “add to cart” et “checkout”

<figure><img src="../../.gitbook/assets/{77810539-D005-46B4-ABA2-6A463283C64B}.png" alt=""><figcaption></figcaption></figure>

On va exploiter une **désynchronisation** :

<figure><img src="../../.gitbook/assets/{C706307E-2C01-4C09-BE66-4FE23681F417}.png" alt=""><figcaption></figcaption></figure>

La requête **checkout** est **plus rapide** (ex : \~40 ms)

<figure><img src="../../.gitbook/assets/{DE68FA63-B5A9-4959-8773-F5CA3165D355}.png" alt=""><figcaption></figcaption></figure>

La requête **add-to-cart** de la veste est **plus lente** (ex : \~342 ms)

<figure><img src="../../.gitbook/assets/{84074567-80C4-4163-B929-80C6A7EF0C27}.png" alt=""><figcaption></figcaption></figure>

Si on envoie les requêtes de façon à ce que **le checkout soit traité avant la mise à jour réelle du panier**, le serveur peut :

* vérifier un état “favorable” (panier ≠ veste, ou prix/total pas encore recalculé),
* puis finaliser l’achat alors que l’état réel du panier change juste après.

### 4) Mise en place dans Burp (logique générale)

#### A. Préparer les requêtes

Créer un groupe contenant :

1. **Add to cart** (pour la veste)
2. **Checkout** (validation/achat)

L’objectif est de les envoyer **en parallèle** mais **dans la même connexion TCP** (pour maximiser la collision de timing et la cohérence de session).

#### B. Exécution

* Envoyer **add-to-cart** et **checkout** “en même temps”.
* Comme _add-to-cart_ est plus lent, le _checkout_ peut passer la validation **avant** que l’ajout de la veste ne soit entièrement pris en compte côté serveur.

<figure><img src="../../.gitbook/assets/{3090F464-6468-43BC-B33C-C1850727B4F4}.png" alt=""><figcaption></figcaption></figure>

### 5) Détail important : ajouter une requête “GET /” en plus

Pour que l’exploit fonctionne de manière fiable, il faut ajouter **une requête supplémentaire** dans le groupe :

* **GET /** (requête vers la racine)

<figure><img src="../../.gitbook/assets/{42A8C415-8358-4337-B8CB-07D1D059DA16}.png" alt=""><figcaption></figcaption></figure>
