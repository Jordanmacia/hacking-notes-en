---
icon: lightbulb
---

# Faille logique permettant de générer de l’argent infini

### Infinite money logic flaw

{% embed url="https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-infinite-money" %}

**Description du laboratoire**

Ce laboratoire contient une faille logique dans le processus d’achat. En exploitant une mauvaise interaction entre les **cartes cadeaux**, les **coupons promotionnels** et la **confirmation de commande**, il est possible de générer du crédit de manière illimitée, puis d’acheter la _Lightweight l33t leather jacket_.

Identifiants fournis :

* **Utilisateur** : wiener
* **Mot de passe** : peter

<figure><img src="../../.gitbook/assets/{B513ED00-D597-4B79-A334-DA892468C359}.png" alt=""><figcaption></figcaption></figure>

### Principe de la faille

Après l’inscription à la newsletter, un coupon promotionnel est attribué :

* **Coupon** : `SIGNUP30`

<figure><img src="../../.gitbook/assets/{D56D3280-BB4D-43F8-8847-6272878AAA4B}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{AD53D7B2-725A-4FFC-95FD-DFA14AF52FE4}.png" alt=""><figcaption></figcaption></figure>

Dans la boutique, il est possible d’acheter des **cartes cadeaux**.

Le problème vient du fait que le coupon peut être appliqué lors de l’achat de ces cartes.

<figure><img src="../../.gitbook/assets/{A5CC399E-BDD2-43A3-AC1A-7FF29C413D6D}.png" alt=""><figcaption></figcaption></figure>

#### Exemple d’exploitation initiale

* Achat d’une carte cadeau de **10 $**
* Application du coupon `SIGNUP30`
* Prix final payé : **7 $**

<figure><img src="../../.gitbook/assets/{218DFB98-4FA8-49E4-870E-3E1BD7F2B23A}.png" alt=""><figcaption></figcaption></figure>

* Réception d’un **code de carte cadeau** (exemple : `DbWseYFi2v`)

<figure><img src="../../.gitbook/assets/{05028327-3014-4261-AC5C-87AE4946C996}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{2922EBC9-E4DA-4AFA-BF5C-77AFE41E241B}.png" alt="" width="563"><figcaption></figcaption></figure>

Lorsque ce code est utilisé dans la section _Gift Cards_, le solde du compte augmente de **10 $** alors que seulement **7 $** ont été dépensés.

Le gain net est donc de **3 $**, ce qui fait passer le crédit total à **103 $**.

<figure><img src="../../.gitbook/assets/{5F7BEF80-054D-4C94-8965-2D2DDB5EB7D4}.png" alt=""><figcaption></figcaption></figure>

### Problèmes de logique identifiés

1. Le coupon peut être utilisé **plusieurs fois** pour acheter des cartes cadeaux.
2. Le crédit des cartes cadeaux est **toujours appliqué à pleine valeur**, sans tenir compte du prix réellement payé.
3.  La confirmation de commande via l’endpoint :

    ```bash
    /cart/order-confirmation?order-confirmed=true
    ```

    permet de récupérer dynamiquement le code de la carte cadeau.

Aucune limitation n’empêche l’automatisation de ce processus.

<figure><img src="../../.gitbook/assets/{9C7CB844-596C-4813-8814-5CD251A30BE7}.png" alt=""><figcaption></figcaption></figure>

### Automatisation de l’attaque (macro)

Pour exploiter la faille à grande échelle, une **macro Burp Suite** est mise en place.

<figure><img src="../../.gitbook/assets/{C0FB1618-3BD6-4892-8DD0-09C160A6911E}.png" alt=""><figcaption></figcaption></figure>

#### Requêtes interceptées dans la macro

1. Ajout d’un produit **carte cadeau** au panier
2. Application du coupon de la newsletter (`SIGNUP30`)
3. Validation de la commande (_place order_)
4. Récupération de la réponse de confirmation de commande
5. Enregistrement de la carte cadeau sur le compte utilisateur

<figure><img src="../../.gitbook/assets/{A0690E08-23D1-409E-85CF-82E673868463}.png" alt=""><figcaption></figcaption></figure>

#### Points clés de la macro

* Le **code de carte cadeau** est extrait dynamiquement depuis la réponse de `cart/order-confirmation`.

<figure><img src="../../.gitbook/assets/{509B7CC2-BE19-44A3-9990-84933C1553E9}.png" alt=""><figcaption></figcaption></figure>

* Ce code est ensuite réinjecté par requête POST vers l’endpoint de gestion des cartes cadeaux.
* Un **paramètre personnalisé** est défini dans la requête GET afin de stocker la valeur du code.

<figure><img src="../../.gitbook/assets/{147C5FCB-AA53-4DDF-8B09-ADE105FABEF6}.png" alt=""><figcaption></figcaption></figure>

Le coupon appliqué récupère sa valeur depuis une requête précédente, ce qui permet son réemploi automatique.

<figure><img src="../../.gitbook/assets/{0B3C9369-8100-4A35-AF59-3DB19D928851}.png" alt=""><figcaption></figcaption></figure>

### Exécution massive

Une fois la macro configurée :

Toutes les requêtes correspondant au **scope de l’URL** déclenchent automatiquement la macro.

* Une requête **Intruder** est envoyée vers la racine du site.
* Configuration :
  * **500 requêtes**
  * **Payload nul**

<figure><img src="../../.gitbook/assets/{FB2280E9-9ABE-4875-93B2-CBD08DCB4B7B}.png" alt=""><figcaption></figcaption></figure>

**Resource pool** limité à **1 requête concurrente**

<figure><img src="../../.gitbook/assets/{7B673C75-A05B-4061-8C29-80E55C2DBF87}.png" alt="" width="364"><figcaption></figcaption></figure>

Cette approche permet d’enchaîner les achats, confirmations et crédits de cartes cadeaux sans interruption.

#### Résultat

Le solde du compte augmente de manière illimitée.\
Une fois suffisamment de crédit accumulé, l’achat de la **Lightweight l33t leather jacket** devient possible sans contrainte financière.

<figure><img src="../../.gitbook/assets/{9EBF5FDD-31DC-41F4-9B62-DC0272D14FDD}.png" alt="" width="375"><figcaption></figcaption></figure>
